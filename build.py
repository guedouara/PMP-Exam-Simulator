#!/usr/bin/env python3
"""Build the single-file app: python3 build.py -> index.html"""
import json, pathlib
here = pathlib.Path(__file__).parent
src = here / "src"
html = (src / "app.html").read_text(encoding="utf-8")
qs = json.loads((src / "questions.json").read_text(encoding="utf-8"))
data = "const QUESTIONS=" + json.dumps(qs, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
cards = (src / "flashcards.js").read_text(encoding="utf-8")
matching = (src / "matching.js").read_text(encoding="utf-8")
html = html.replace("/*__QUESTIONS__*/", data).replace("/*__FLASHCARDS__*/", cards).replace("/*__MATCHING__*/", matching)
(here / "index.html").write_text(html, encoding="utf-8")
print(f"index.html written: {len(qs)} questions, {len(html)//1024} KB")
