"""Keyword-based topic tagging for questions. Run: python3 src/topics.py (rewrites src/questions.json with a 'tp' field)."""
import json, re, pathlib
TOPICS = {
 "Risk": r"\brisk|contingen|threat|opportunit|mitigat|workaround|reserve",
 "Stakeholders": r"stakeholder|sponsor|customer|client|executive|steering|end user|community",
 "Communication": r"communicat|report|status|email|meeting|inform|update[sd]? the (team|stakeholder)|information radiator|dashboard",
 "Agile & Scrum": r"agile|scrum|sprint|iteration|backlog|product owner|kanban|velocity|user stor|standup|retrospective|definition of done|mvp|minimum viable|burndown|burnup|spike|story point",
 "Hybrid & Approach": r"hybrid|predictive|waterfall|life ?cycle|approach|methodolog|transition(ing)? to agile|tailor",
 "Team & Leadership": r"team member|servant|coach|mentor|motivat|morale|empower|leadership|self-organiz|team building|recogni|ground rules|team charter|psychological|trust|perform(ance|ing) (issue|problem)|underperform|train(ing)?\b",
 "Conflict": r"conflict|disagree|argu|dispute|complain|tension|frustrat",
 "Scope & Change": r"scope|change request|change control|ccb|requirement|gold plat|feature|baseline|wbs|work breakdown",
 "Schedule & Cost": r"schedule|delay|behind|deadline|critical path|budget|cost|earned value|\bcpi\b|\bspi\b|estimate|crash|fast.?track|float|milestone|overrun|funding",
 "Quality": r"quality|defect|test|inspection|audit|rework|acceptance criteria|root cause",
 "Procurement & Vendors": r"vendor|supplier|contract|procure|subcontract|seller|outsourc|third.party|bid",
 "Resources": r"resource|staff|hire|hiring|onboard|leav(e|ing) the (company|project)|availability|skill|capacit|allocat",
 "Virtual & Global Teams": r"virtual|remote|distributed|time zone|global|geographic|culture|cultural|different countr|colocat",
 "Compliance & Governance": r"complian|regulat|legal|law|government|governance|pmo|policy|policies|audit|safety|security|privacy|ethic",
 "Business Value & Benefits": r"business case|benefit|value|roi|return on investment|strateg|market|competit|business objective|organizational change|transformation",
 "Closing & Knowledge": r"clos(e|ing|ure)|lessons learned|knowledge|transition to operations|handover|hand over|archiv",
}
CRE = {k: re.compile(v, re.I) for k, v in TOPICS.items()}
def tag(q):
    stem = q["q"]; ans = " ".join(q["o"][i] for i in q["a"])
    sc = {}
    for k, r in CRE.items():
        s = 2 * len(r.findall(stem)) + len(r.findall(ans))
        if s: sc[k] = s
    top = sorted(sc, key=lambda k: -sc[k])[:2]
    return top or ["Team & Leadership"]
if __name__ == "__main__":
    p = pathlib.Path(__file__).parent / "questions.json"
    qs = json.loads(p.read_text(encoding="utf-8"))
    from collections import Counter
    c = Counter()
    for q in qs:
        q["tp"] = tag(q); c[q["tp"][0]] += 1
    p.write_text(json.dumps(qs, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for k, v in c.most_common(): print(f"{v:5d} {k}")
