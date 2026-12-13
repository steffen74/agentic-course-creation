# Decisions

One entry per decision, newest first. People decide; the agent proposes and records.

<!--
## YYYY-MM-DD: <decision in one line>

- **Context:** what made the decision necessary
- **Decision:** what was decided
- **Reason:** why
- **Alternatives:** what else was considered, and why not
- **Canvas:** block(s) affected
-->

## 2026-12-13: Release 0.5.0 without a new dry run

- **Context:** The changes since 0.4.0 (PRs #4, #5, #7 and the `/to-slides` commits: video gaps reach the reviews, quiz answer marks, input timing, slides that show instead of list, quiz answers at random positions, the walkthrough takes the quizzes) came from the live run of the opencampus.sh course “Introduction to Data Science and Machine Learning” (sessions 5–7). The latest dry run in `SIGNALS.md` is from 2026-11-23.
- **Decision:** Release as 0.5.0 without a new dry run (maintainer, 2026-12-13).
- **Reason:** Each change was used in that course's real units before or while it was written into the skills (week 7 on 2026-12-13: quiz with reordered letters, walkthrough with the quiz step, review, deck); the structural checks pass.
- **Alternatives:** a recorded dry run on the example course first.
- **Canvas:** block 6 (checks)

## 2026-11-30: Release 0.4.0 without a new dry run

- **Context:** The changes since 0.3.0 (PRs #1–#3: timing, video transcripts, deck timing script, Forms link check, video notes, new terms, fresh contexts) came from the live run of the opencampus.sh course “Introduction to Data Science and Machine Learning” (sessions 3–5). The latest dry run in `SIGNALS.md` is from 2026-11-23, older than these changes.
- **Decision:** Release as 0.4.0 without a new dry run.
- **Reason:** Each change was applied and used in that course's real units (week 4 and 5 reviews, decks, quizzes) before it was written into the skills; the structural checks pass.
- **Alternatives:** a dry run first (delays the fixes for other courses; the live course is the stronger test).
- **Canvas:** block 6 (checks)

## 2026-11-23: Self-study format, course folder and language in setup-course; release 0.3.0

- **Context:** The test run on the self-study course of the Agentic Business Model Canvas (signals of 2026-11-23); the maintainer agreed to fix them before merging the recap and releasing.
- **Decision:** `/setup-course` asks for folder, format, visibility and language; self-study pages carry exercise, reference solution and self-check; quizzes and slides can be `none`; expected answers come from a real run. Release as 0.3.0 together with the recap.
- **Reason:** Without these, the course had to adapt paths, templates and the visibility rule by hand.
- **Alternatives:** a separate skill for self-study courses (duplicates most of the flow).
- **Canvas:** block 5 (tools), block 6 (checks)

## 2026-11-23: Weakest user, builder patterns, and the first test run after the recap

- **Context:** Recap with the Agentic Skillset Builder (C1–C3).
- **Decision:** Co-instructors without agent experience are users (weakest persona). The skills take the builder's four patterns: the instructor's words first (`grill-course`, `draft-unit`), input pasted in chat copied into files (`to-quiz`, `course-retro`), decisions in batches of at most five (`map-resources`, `to-course-plan`, `walk-through`, `review-unit`), a commit offer at the end of every writing skill; `setup-course` creates `CLAUDE.md`; `course-retro` writes skill proposals to `SKILL-PROPOSALS.md`. The self-study course of the Agentic Business Model Canvas is the test run of this skillset after the recap.
- **Reason:** Whoever takes over the Changemaker course is likely such a person; the patterns come from a dry run where a weak persona nodded along; the course is a real use without participant data.
- **Alternatives:** experienced instructors only; a dry run with a fictitious course.
- **Canvas:** 2, 10

## 2026-11-23: Recap with the Agentic Skillset Builder

- **Context:** The builder now holds the conventions and core shared by all skillsets; Agentic Course Creation was built before it.
- **Decision:** Adopt the core (`render_canvas.py` replaced by the core version, `show-canvas` and the decision and signal templates kept as adapted copies, `check_skillset.py` and `release-skillset` added), generate the printed canvas from the template, reconstruct `design/` from the existing docs. Work on branch `recap-skillset-builder`.
- **Reason:** Shared files stop drifting; the next use of this skillset (the course for the Agentic Business Model Canvas) should run on the builder's current state.
- **Alternatives:** leave the skillset as it is; rebuild it with the builder from scratch.
- **Canvas:** 7, 11

## 2026-11 (v0.2.0): Courses are planned in units, not weeks (reconstructed)

- **Decision:** `draft-week`/`review-week` became `draft-unit`/`review-unit`; `/setup-course` asks what a unit is called and how many there are.
- **Reason:** weekly courses, block courses and self-paced modules alike.
- **Canvas:** 7

## 2026-11 (v0.2.0): Handbook, quiz tool and slide format are set once per course (reconstructed)

- **Decision:** `/setup-course` settles them; `/to-quiz` uses a connector when there is one, otherwise export files; `/to-slides` builds from the approved session plan, outline first.
- **Canvas:** 5, 9
