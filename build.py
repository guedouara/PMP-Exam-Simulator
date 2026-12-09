#!/usr/bin/env python3
"""Build the single-file app: python3 build.py -> index.html

src/questions.json keeps the original official explanation in "e".
At build time each explanation is split (src/explain.py) into paragraphs "p"
and paragraph kinds "k" (w = why right, A-E = about that wrong option,
o = other options in general, r = reference); "e" is not embedded.
"""
import json, pathlib, sys

here = pathlib.Path(__file__).parent
src = here / "src"
sys.path.insert(0, str(src))
from explain import segment  # noqa: E402

html = (src / "app.html").read_text(encoding="utf-8")
qs = json.loads((src / "questions.json").read_text(encoding="utf-8"))
out = []
for q in qs:
    p, k = segment(q)
    r = {key: v for key, v in q.items() if key != "e"}
    r["p"], r["k"] = p, k
    out.append(r)
data = "const QUESTIONS=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
cards = (src / "flashcards.js").read_text(encoding="utf-8")
matching = (src / "matching.js").read_text(encoding="utf-8")
html = html.replace("/*__QUESTIONS__*/", data).replace("/*__FLASHCARDS__*/", cards).replace("/*__MATCHING__*/", matching)
(here / "index.html").write_text(html, encoding="utf-8")
print(f"index.html written: {len(qs)} questions, {len(html)//1024} KB")
