# Signals

Everything that shows how the work is going: dry runs and checks before something counts, and what happened after. Newest first. The retro skill turns signals into fixes, checks and rules.

<!--
## YYYY-MM-DD · <scope> · <source: dry run | check | session | feedback | other>

- **What happened:** facts, with numbers where possible
- **Who:** role or persona (no personal names)
- **Severity:** blocker | friction | note
- **Status:** open | fixed in <commit/file> | turned into check <name>
-->

## 2026-12-13 · to-quiz, walk-through, review-unit, to-slides · real course (week 7 of the opencampus.sh course)

- **What happened:** In one unit the quiz had the correct answer at A three times out of five and one question repeated its answer in the wording; the instructor reordered options by hand. The walkthrough (two personas, run as sub-agents) took the quiz for the first time and found the same clustering and two questions answerable by elimination; it also executed the network the page describes and found the skill-level mismatch (a debug check expecting a standardised target). The review settled four decisions as multiple-choice questions, the deck was built with one visual per slide and previewed locally.
- **Who:** instructor (maintainer), walkthrough personas
- **Severity:** friction
- **Status:** fixed in v0.5.0 (`to-quiz` letter spread and `export_quiz.py` warning, `walk-through` quiz step, `course-checks` row)

## 2026-11-23 · draft-unit, walk-through · walk-throughs of the self-study course (Agentic Business Model Canvas)

- **What happened:** Walk-throughs of all six units found scripted learner replies that no longer matched the skills the learners run (a rejected recommendation the skill no longer makes, dates in the past, a rule worded differently), and workload overruns of 20–35 minutes in three units. Fixed by a second reference run and taking every scripted reply from it.
- **Who:** walk-through personas (weakest learner, experienced learner)
- **Severity:** friction
- **Status:** turned into the `draft-unit` rule “expected answers from a real run” and the walkthrough check on scripted replies

## 2026-11 · to-slides, to-quiz, review-unit, walk-through · real course (reconstructed from CHANGELOG)

- **What happened:** first test runs on a real course led to: `walk-through` reads the tools learners invoke and checks data against task claims; `to-slides` keeps slides to what the room needs; `to-quiz` gets a house style; `review-unit` asks decisions as multiple-choice questions with their own context (questions without background left the instructor guessing).
- **Who:** instructor (maintainer)
- **Severity:** friction
- **Status:** fixed in v0.1.0–v0.2.0

## 2026-11-23 · setup-course · test run (self-study course of the Agentic Business Model Canvas)

- **What happened:** (1) `/setup-course` assumes the course repository root; the course lives in `course/` of a skillset repository, so planning went to `course/planning/` and the `AGENTS.md` paths were adapted by hand. (2) No mechanism for a course language other than English: templates were translated by hand (German). (3) A self-study course has no sessions, quiz tool or slides; `/to-quiz` and `/to-slides` do not apply, self-check questions live on the pages, and the template columns for slides and quizzes are unused. (4) "Instructor content must stay private" does not fit a public self-study course where solutions are part of the course; recorded as a decision. (5) The skillset repo's `check_skillset.py` flagged the course's commands as unknown skills (fixed in builder core 0.1.4).
- **Who:** maintainer
- **Severity:** friction
- **Status:** (1)–(4) fixed in `setup-course`, `draft-unit`, `to-quiz`, `to-slides`, `course-checks`, `map-resources`, `review-unit`; (5) fixed in builder core 0.1.4.
