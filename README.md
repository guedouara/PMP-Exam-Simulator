# PMP Exam Simulator

A single-file, offline web app to prepare for the **PMP® (Project Management Professional)** exam: practice questions with explanations, full timed exam simulations, matching (drag-and-drop style) questions, flashcards, weak-topic tracking and spaced review of mistakes.

**Open `index.html` in any browser** (computer or phone). There is nothing to install and it works offline. Your progress is saved in the browser (localStorage); use *Export / Import* on the Dashboard to move it to another device.

---

## Contents
1. [Features](#features)
2. [What comes from your files and what does not](#what-comes-from-your-files-and-what-does-not)
3. [The PMP exam in 2026: research summary](#the-pmp-exam-in-2026-research-summary)
4. [How to use this app to prepare](#how-to-use-this-app-to-prepare)
5. [Project structure and build](#project-structure-and-build)
6. [Roadmap](#roadmap)
7. [Sources](#sources)

---

## Features

| Area | What it does |
|---|---|
| **Practice** | 1,369 questions with instant feedback. Filter by domain, by **topic** (16 topics), or by new questions, mistakes due, weakest topics, flagged, multiple-response or in order. |
| **Exam simulation** | **2026 format**: 180 questions, **240 min**, People 33% / Process 41% / Business Environment 26%, 3 sections with optional 10-min breaks (the timer pauses, and finished sections are locked). Also includes the previous format (230 min, 42/50/8) and a 60-question mini exam. You get an estimated rating per domain and a full answer review. |
| **Matching** *(new)* | Drag-and-drop style questions: 9 from your PDF + 10 extra concept sets. |
| **Weak topics** *(new)* | Every question is tagged with up to 2 of 16 topics (Risk, Stakeholders, Agile & Scrum, Conflict…). The Dashboard shows accuracy per topic and a **"Practise my weakest topics"** button. |
| **Review queue** *(new)* | Every wrong answer comes back **after 1 day, then 3 days, then 7 days**. It leaves the queue after you answer it right at all three reviews. One wrong answer restarts the cycle. |
| **Flashcards** | 109 cards in 10 decks with Leitner spaced repetition. |
| **Tips** | Study plan, the "PMI mindset" rules, answering technique, exam-day advice. |
| **Explanations** *(new)* | Each answer shows "Why X is right", "Why the others are wrong" (when the official explanation covers them), the full official text and references. |
| **Time report** *(new)* | After each exam: seconds per question, pace vs the ~80 s target, accuracy by speed, time per section, the 10 slowest questions. Past exams keep their report. |
| **Readiness** *(new)* | Dashboard estimate from your last 3 full exams: average, each domain, pace and practice coverage, with a checklist. |
| **Study plan** *(new)* | Set your exam date: countdown, automatic daily goal, streak and advice for each phase. |
| **Settings** *(new)* | Text size, light/dark theme, sync, backup (file, copy, paste) and reset. |
| **Sync** *(new)* | Inside Claude, progress is saved privately to your Claude account so it follows you between phone and computer. The offline `index.html` saves on the device only. |
| **Practice tools** *(new)* | Hide / show the explanation, one **🔊 Listen** button reads the question, the options, the correct answer and the explanation aloud (English voice; also in exam review); **← Previous** at the top and bottom and **Back to the questions** at the end of a session. |
| **Phone** *(new)* | Large buttons, sticky Check/Next bar, swipe left/right between questions. |

## What comes from your files and what does not

You asked that everything not taken from your PDF files be clearly marked. In the app:

- <span>🟢</span> **"From your files"** (green badge): content from your CertyIQ PDFs.
  - The 1,369 multiple-choice / multiple-response questions with their **official answers and full explanations**, from *pmp-questions-answers-explanation.pdf*.
  - 9 drag-and-drop questions (Q169, 349, 599, 605, 663, 1300, 1314, 1344, 1365). Their item lists are **images** in the PDF, so the wording of the items was **rebuilt from the official explanation**.
- <span>🟠</span> **"Not from your files"** (orange badge): content written for this app.
  - The one-line **"Key point"** summaries under each answer. They are shown only where they agree with the official answer.
  - The 10 extra matching sets, all **flashcards**, and the **Tips** page.
  - The domain (People / Process / Business) and topic labels are also assigned by this app, not by the PDF.

**Left out (24 questions):** 19 drag-and-drop / hotspot questions whose correct pairings are not given in the text of the PDF (their content is only in images), and 5 questions that need a chart, table or image options, or whose options are broken (Q24, Q386, Q461, Q1252, Q1320 in the answer PDF's numbering).

---

## The PMP exam in 2026: research summary

> Researched in December 2026. PMI changes details from time to time; **always confirm on [pmi.org](https://www.pmi.org/certifications/project-management-pmp)** before you apply or pay.

### 1. The big change: new exam from 9 July 2026
PMI launched a **reimagined PMP exam on 9 July 2026**. Exams taken up to 8 July 2026 used the previous outline. The new exam is aligned with the **PMBOK® Guide – 8th Edition** (published November 2025).

| | Previous exam (until 8 Jul 2026) | **Current exam (from 9 Jul 2026)** |
|---|---|---|
| Questions | 180 (175 scored + 5 pretest) | **180** (reported as 170 scored + 10 unscored pretest) |
| Time | 230 minutes | **240 minutes** |
| Breaks | 2 × 10 min | **2 × 10 min**, optional; the timer pauses |
| People | 42% | **33%** |
| Process | 50% | **41%** |
| Business Environment | 8% | **26%** |
| Tasks in the outline | 35 | **26** (reported: 8 People, 10 Process, 8 Business Environment) |

**What this means for you:** Business Environment is now about a quarter of the exam. Study strategy, governance, compliance, benefits realization, organizational change and value delivery seriously. AI and sustainability appear **as part of real-world project scenarios**, not as standalone topics.

### 2. Domains (what they cover)
- **People (33%)**: leading and empowering teams, servant leadership, conflict, stakeholder engagement, collaboration, virtual teams, coaching and mentoring.
- **Process (41%)**: planning and managing delivery with predictive, agile and hybrid approaches. Covers scope, schedule, cost, quality, risk, resources, procurement, change, communications and closing.
- **Business Environment (26%)**: linking the project to strategy, governance and compliance, benefits and value, organizational change, and the external environment (regulation, market, AI, sustainability).

About **half or more** of the questions use agile or hybrid approaches (sources estimate ~60%). The rest are predictive.

### 3. Question types
Multiple choice, multiple response ("choose two/three"; no partial credit), matching, hotspot (click on an image), drag-and-drop, graphic-based, and **case-study / scenario** questions, where several questions share one scenario.

### 4. PMBOK® Guide – 8th Edition (the reference)
- **6 principles:** holistic thinking, value focus, quality, accountability, sustainability, empowered teams.
- **7 performance domains:** governance, scope, schedule, finance, stakeholders, resources, risk.
- Process guidance returns as non-prescriptive **"focus areas"**. Coverage of AI, PMOs and procurement is expanded.
- Also study the **Agile Practice Guide** and the official **PMP Examination Content Outline (ECO)**.

### 5. Eligibility
- **35 contact hours** of project management education or training (or a CAPM®).
- **Project experience** (leading projects), depending on education:
  - Secondary diploma: **60 months**.
  - Four-year degree: **36 months**.
  - Degree from a GAC-accredited program: **24 months**.
  - Reported in some sources: associate's degree, 48 months.
- Applications are reviewed by PMI. Some are randomly **audited**, so keep proof of education and experience.
- You have a **1-year eligibility period** with up to **3 attempts**.

### 6. Fees (USD, approximate; verify before paying)
| | PMI member | Non-member |
|---|---|---|
| Exam | ~US$425–445 | ~US$675 |
| Re-exam | ~US$275 | ~US$375 |
| PMI membership | ~US$139–164/year + joining fee | — |

Joining PMI before paying usually makes the total cheaper, and members get the PMBOK Guide as a digital download.

### 7. Scoring
- PMI **does not publish a passing score or pass rate**. Scoring is reported to use psychometric methods, where questions are weighted by difficulty.
- You receive **pass/fail** plus a rating per domain: **Above Target, Target, Below Target, Needs Improvement**.
- Community estimates (not official): "Target" begins somewhere in the low 60s % and "Above Target" around 80%. In practice tests, aim for **75–80%+ consistently**.

### 8. After you pass
- The certification is valid for **3 years**.
- Renew with **60 PDUs** (Professional Development Units) per cycle and a renewal fee (~US$60 members / ~US$150 non-members).

### 9. Exam-day logistics
- You can take it **online (proctored)** or at a **Pearson VUE test centre**.
- Online: test your computer beforehand and keep a clean desk and room.
- Test centre: arrive early with valid ID; the name must match your PMI application.

---

## How to use this app to prepare

1. **Weeks 1–2: foundations.**
   - Finish your 35 hours.
   - Read the PMBOK Guide 8 (principles and domains) and the Agile Practice Guide.
   - Do one flashcard deck a day.
2. **Weeks 3–5: practice.**
   - Do 50–80 questions a day in **Practice**.
   - Read every full explanation.
   - Do the **"Mistakes due for review"** queue every day.
   - Once a week, press **"Practise my weakest topics"**.
3. **Week 6: simulations.**
   - Take one **2026-format exam** (180 questions / 240 min) every 2–3 days, under real conditions.
   - Do the **Matching** tab too, because the real exam has these question types.
4. **Final week:**
   - Review your mistakes queue, flagged questions and due flashcards.
   - Rest the day before.
5. **Book the exam** when you score **75%+ on 2–3 full simulations in a row**, and no domain is "Below Target".

**PMI mindset in one line:** assess before acting; be proactive; act as a servant leader; talk to people directly before escalating; follow change control (or the product owner and backlog in agile); deliver value incrementally; always be ethical and compliant.

---

## Project structure and build

```
index.html          ← the built app (open this)
build.py            ← builds index.html from src/
src/app.html        ← app code (HTML/CSS/JS)
src/questions.json  ← 1,369 questions: q, o (options), a (answer indexes), d (domain), tp (topics), e (official explanation), t (key point)
src/matching.js     ← matching exercises (src: "pdf" or "added")
src/flashcards.js   ← flashcards
src/topics.py       ← keyword topic tagger (adds "tp" to questions.json)
src/explain.py      ← splits each official explanation into right / wrong options / references (used by build.py)
ROADMAP.md          ← suggested features and status
```

```bash
python3 src/topics.py   # (re)tag topics
python3 build.py        # build index.html
```

## Roadmap
See [ROADMAP.md](ROADMAP.md). Features 1–3 (matching questions, weak-topic practice, spaced review of mistakes) are done.

## Sources
Research for the exam summary:
- PMI – PMP certification: https://www.pmi.org/certifications/project-management-pmp
- PMI – What's new in the updated PMP exam: https://www.pmi.org/certifications/project-management-pmp/new-exam
- PMI blog – PMP exam change: https://www.pmi.org/blog/pmp-exam-change
- PMI – PMBOK Guide 8th edition: https://www.pmi.org/standards/pmbok
- Course Report – What's changing on the PMP exam in July 2026: https://www.coursereport.com/blog/whats-changing-on-the-pmp-exam-in-july-2026
- Pocket Prep – The new PMP question types: https://www.pocketprep.com/posts/the-new-pmp-question-types-what-the-2026-exam-actually-looks-like/
- Invensis Learning – PMP exam changes 2026: https://www.invensislearning.com/info/pmp-exam-changes/
- Simpliaxis – PMP Exam Content Outline 2026: https://www.simpliaxis.com/resources/pmp-exam-content-outline-guide
- Agile Fever – PMP exam fee: https://agilefever.com/pmp-exam-fee/
- Agile Fever – PMP passing score: https://agilefever.com/pmp-passing-score/
- StormWind Studios – PMP certification cost 2026: https://stormwindstudios.com/blog/pmp-certification-cost-in-2026-every-fee-broken-down
- Practice Test Geeks – PMP eligibility: https://practicetestgeeks.com/pmp/exam-eligibility
- 4PMTI – PMP passing score explained: https://www.4pmti.com/?p=1004370

Question bank: CertyIQ PMP practice material (your files). PMP, PMBOK and PMI are registered marks of the Project Management Institute, Inc.
