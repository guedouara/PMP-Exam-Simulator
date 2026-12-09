# Roadmap: suggested features

Status: ✅ done · ⏳ next · 💡 idea

## Most useful for passing
| # | Feature | Status | Notes |
|---|---|---|---|
| 1 | **Drag-and-drop / matching questions** | ✅ | Matching tab: 9 questions from your PDF (items rebuilt from the official explanation) + 10 extra concept sets (marked "Not from your files"). |
| 2 | **Weak-topic practice** | ✅ | 16 topics tagged by keywords (`src/topics.py`). Accuracy per topic on the Dashboard, a topic filter in Practice, and a "Practise my weakest topics" button. |
| 3 | **Smart review of mistakes** | ✅ | Wrong answers come back after 1, 3 and 7 days. A wrong answer restarts the cycle; three correct reviews remove it from the queue. |
| 4 | **"Why the other options are wrong"** | ✅ | Explanations are split into "Why X is right", "Why the others are wrong", the full official text and references (`src/explain.py`). 428 official explanations discuss wrong options; for the other questions the app says the official explanation only covers the right answer (nothing invented). |
| 5 | **Readiness score** | ✅ | Dashboard card based on the last 3 full exams: average per domain, pace, and a 5-point checklist (Ready / Almost / Not yet). |

## Studying and memory
| # | Feature | Status | Notes |
|---|---|---|---|
| 6 | **More flashcards** | 💡 | One card per question's key lesson; agile/Scrum terms; ITTO basics; a formula sheet; PMBOK 8 principles and domains. |
| 7 | **Formula drills** | 💡 | Random earned value (CPI, SPI, EAC, ETC, VAC, TCPI) and PERT problems with unlimited practice. |
| 8 | **Personal notes on questions** | 💡 | Write a note on any question and list all notes on one page. |

## Practical
| # | Feature | Status | Notes |
|---|---|---|---|
| 9 | **Study plan with your exam date** | ✅ | Countdown, automatic daily goal, streak, 14-day activity strip and advice for each phase. |
| 10 | **Arabic help** | 💡 | Button for a short Arabic explanation of the key point (the exam itself is in English). |
| 11 | **Sync between devices** | ✅ | Inside Claude, progress is saved privately in your Claude account and loads on other devices. Backup file, copy and paste import also work. |

## Aligning with the 2026 exam
| Feature | Status | Notes |
|---|---|---|
| 2026 exam format (240 min, 33/41/26) | ✅ | Default in Exam mode; the previous format is still available. |
| Case-study questions (several questions about one scenario) | 💡 | New question type in the 2026 exam. |
| More Business Environment questions | 💡 | The bank has 127 (9%) while the exam is 26%; add questions on strategy, governance, compliance, benefits, organizational change, AI and sustainability. |
| PMBOK 8 flashcard deck | 💡 | 6 principles, 7 performance domains, focus areas. |
| Matching / hotspot inside exam simulations | 💡 | Today the exam uses multiple-choice and multiple-response only. |

## Round 2 (improvements)
| Feature | Status | Notes |
|---|---|---|
| Time per question report | ✅ | After each exam: time strip, accuracy by speed, time per section, 10 slowest questions. |
| More honest rating | ✅ | Pace vs the ~80 s target, average of the last 3 full exams, "(estimate)" labels. |
| Settings: text size and theme | ✅ | 4 text sizes; Automatic / Light / Dark. |
| Phone layout | ✅ | Larger buttons, scrolling menu, sticky Check/Next bar, swipe between questions. |
| Re-label domains with the 2026 outline | 💡 | Domain labels were assigned by me, not the PDF. |
| Better topic tags | 💡 | Keyword tags over-count Stakeholders. |
| Case-study questions | 💡 | New 2026 question type. |
