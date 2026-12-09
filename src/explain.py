"""Split an official explanation into structured parts.

segment(q) -> (paragraphs, kinds) where kinds[i] is:
  'w'      why the correct answer is right (or general reasoning)
  'A'..'E' paragraph about that (wrong) option
  'o'      about the other options in general
  'r'      reference / link
The original text in questions.json ("e") is never modified; build.py calls this.
"""
import re

REF_HEAD = re.compile(r"^(authoritative|supporting|further|relevant|useful|helpful|additional|external|related|recommended|here are some|for (more|further)|references?|sources?|links?|citations?|resources?)\b[^.!?]{0,80}(:|$)", re.I)
FILLER = re.compile(r"^(here'?s (why|a (detailed|breakdown|more detailed)[^:]*|the (justification|reasoning|breakdown)[^:]*)|explanation|justification[^:]{0,40}|detailed justification|reasoning|in summary)\s*:?\s*$", re.I)
OTHERS_HEAD = re.compile(r"^(why (the )?other|why not the other|here'?s why the other|the other options|other options|why (options?|choices?) [A-E](, [A-E])*( and [A-E])? (are|is) (incorrect|wrong|less))|incorrect options|analysis of (the )?(other|incorrect)", re.I)
OPT = re.compile(r"^\W{0,3}(?:(?:option|choice|answer)\s*\(?([A-E])\)?(?=[\s,.:;)\-–(]|$)|\(?([A-E])(?![\.]\s?g\b)\)?\s*(?:[\.\):\-–]|\s(?:is|was|would|could|suggests|focuses|involves|proposes)\b))", re.I)
OPT_WORD = re.compile(r"^\W{0,3}(?:why not|incorrect:?|not)\s*(?:option\s*)?\(?([A-E])\)?\b", re.I)
MULTI = re.compile(r"^\W{0,3}(?:options|choices)\s+[A-E](?:\s*,\s*[A-E])*(?:,?\s*(?:and|&)\s*[A-E])", re.I)
URL = re.compile(r"https?://")


def _paragraphs(text):
    raw = [p.strip() for p in text.split("\n\n") if p.strip()]
    out = []
    for p in raw:
        p = re.sub(r"\s+", " ", p)
        # join paragraphs broken in the middle of a sentence (PDF page breaks)
        if out and not re.search(r"[.!?:\"”)\]]$", out[-1]) and re.match(r"^[a-z(]", p) and not URL.search(out[-1]):
            out[-1] += " " + p
            continue
        # split inline option lists: "... A. foo: ... B. bar: ..."
        parts = re.split(r"(?<=[.!?])\s+(?=(?:Option\s+[A-E]\b|[A-E][\.\)]\s+[A-Z]))", p)
        out.extend(x.strip() for x in parts if x.strip())
    return out


def segment(q):
    correct = {"ABCDE"[i] for i in q["a"]}
    paras, kinds = [], []
    mode = "w"
    in_refs = False
    for p in _paragraphs(q["e"]):
        if FILLER.match(p):
            continue
        if REF_HEAD.match(p) and len(p) < 160:
            in_refs = True
            continue
        if in_refs and (URL.search(p) or len(p) < 220):
            paras.append(p); kinds.append("r"); continue
        if URL.search(p) and len(p) < 260:
            paras.append(p); kinds.append("r"); continue
        in_refs = False
        if OTHERS_HEAD.match(p) and len(p) < 120:
            mode = "o"
            continue
        m = OPT.match(p) or OPT_WORD.match(p)
        if m:
            L = next(g for g in m.groups() if g).upper()
            if ord(L) - 65 < len(q["o"]):
                kinds.append("w" if L in correct else L); paras.append(p); continue
        if MULTI.match(p):
            letters = set(re.findall(r"\b([A-E])\b", p[:40]))
            kinds.append("w" if letters and letters <= correct else "o"); paras.append(p); continue
        paras.append(p); kinds.append(mode)
    if not paras:
        paras, kinds = [q["e"].strip()], ["w"]
    if "w" not in kinds:  # make sure something explains the right answer
        for i, k in enumerate(kinds):
            if k == "o":
                kinds[i] = "w"; break
    return paras, "".join(kinds)


if __name__ == "__main__":
    import json, pathlib, collections
    qs = json.loads((pathlib.Path(__file__).parent / "questions.json").read_text(encoding="utf-8"))
    st = collections.Counter()
    for q in qs:
        p, k = segment(q)
        wrong = {L for L in "ABCDE"[:len(q["o"])] if ord(L) - 65 not in q["a"]}
        cov = len(wrong & set(k))
        st["all wrong options covered" if cov == len(wrong) else "some" if cov else ("general only" if "o" in k else "none")] += 1
        st["has refs"] += "r" in k
    print(st)
