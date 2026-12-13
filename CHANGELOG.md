# Changelog

## Unreleased

## 0.5.0 (2026-12-13)

- Quiz answers at random positions (`/to-quiz`): options are shuffled while drafting and the correct letters spread across the quiz; `export_quiz.py` prints the letter counts and warns when they cluster; a reorder in the tool goes back into the source. `/walk-through` takes the unit's quizzes as each persona, from what the persona knows at that point, without the answer key, then compares: unanswerable questions, terms not yet explained, wording that gives the answer away, clustered letters. `course-checks` lists both. Feedback from a real course: three of five correct answers were A, and one question repeated its answer in the wording.

- Slides that show instead of list (`/to-slides`): short one-line titles that state the point, one visual per content slide (a process, a chart, a grid, a timeline, icons), about 30 words besides the title with the rest in the speaker notes, click steps for processes, and a preview of every built slide before the checks. Feedback from a real course: decks were text-heavy, and slides redrawn this way read far better.
- Quiz answer marks: `check_forms_link.py` reads every option and fails when one carries an answer mark (a tick, “(correct)”); `--list` prints questions and options for a comparison with the source. `/to-quiz` and `course-checks` rerun it after every edit by hand and on the morning of the session. Feedback from a real course: a tick added while replacing a question by hand showed every respondent the answer.
- Input timing: an input on new concepts that invites questions takes about 1.5 times its slide time, or gets a question slot of its own (`course-checks`). Feedback from a real course: two inputs overran by half for questions worth answering.

- Video gaps reach the reviews: new video notes are logged in `SIGNALS.md` (`/walk-through`), and `/review-unit` reads every open signal for the unit and the video notes, turning each listed gap into a finding or naming where it was fixed.

## 0.4.0 (2026-11-30)

- Timing from course retros: a quiz with discussion takes about 4 minutes per item, a live demo twice its rehearsed time (at least 5 minutes if never rehearsed), setup steps in group tasks get their own minutes, the block to cut is never the activity its block exists for and comes after the homework; actual start times are noted for the retro (`/to-slides`, `/draft-unit`, `course-checks`).
- Video transcripts, not titles: `/walk-through` builds the learner's knowledge from video notes written from transcripts and asks the instructor for access to unreadable ones; `/draft-unit` chooses videos from their transcripts; `/to-quiz` uses the notes. New typical gaps in `assumed-knowledge`: videos that only review a concept from a course learners never took, or show the tool in another interface.
- `/to-slides` checks that every in-session task uses only what learners met before it, and that the slides name what each task needs.
- `/ask-course` and `/walk-through`: within seven days of a session, quiz and slides come before the walkthrough, which cannot walk in-session tasks without them.

- Fresh contexts: `/ask-course` recommends starting each skill in a new session (the course files hold the state; interactive skills stay in the session the instructor talks to). Reading-heavy parts run in sub-agents and return summaries: video notes in `/review-unit`, `/to-quiz` and `/to-slides`, recording transcripts in `/course-retro`. Feedback from a real course: a weeks-long session lost detail in summaries.

- New terms are explained where learners first meet them: a new typical gap in `assumed-knowledge`, a question in `/walk-through`, a build rule in `/to-slides` and a check in `course-checks`. Feedback from a real course: “experiment card 1” appeared on a page and four slides, explained only in optional self-study.

- `/review-unit`, `/to-quiz` and `/to-slides` check first that video notes from transcripts exist for the videos due before this session and before the next one; missing notes or unreadable transcripts are named, the instructor is asked for access, and work without them states the risk. `course-checks` lists it. Feedback from a real course.

- `/to-quiz` checks the quiz link as a learner without an account sees it: new `scripts/check_forms_link.py` reports for Microsoft Forms whether anyone can respond (the default is only the organization), and compares title and question count with the source; `course-checks` lists it. Feedback from a real course.

- `/course-retro` reconstructs block times from a recording transcript when no time log exists, and ranks proposals by how many learners they affect; issues of a single learner or team are logged as not followed up. `course-checks` and `/to-slides`: a question slide takes 4–5 minutes, each breakout round about 3 minutes extra. Feedback from a real course: four breakout rounds and question slides pushed the last group-work round out of a session.

- `/to-slides`: the first slide of each block names its minutes in its kicker, and once the deck exists those minutes are the timing source (instructors edit them on the slides). New script `scripts/deck_timing.py` adds them up for a deck stored as files, fails when they exceed the session length and rewrites the hidden timing slide with `--write-timing`; `course-checks` lists it. Presenter cues such as click counts go into the speaker notes. Feedback from a real course: minutes drifted between deck, timing slide and session plan while the instructor edited the deck.

## 0.3.0 – 2026-11-23

- `/setup-course` asks for the course folder (a course can live in `course/` of another repository), the format (sessions or self-study), the visibility rule that fits it, and the course language (templates are translated, structure kept). The `AGENTS.md` section gets `Format:` and `Language:` lines and paths with the folder.
- Self-study courses: `/draft-unit` writes pages with exercise, reference solution and self-check instead of a session plan; `/to-quiz` and `/to-slides` stop when the course has none. In a public self-study course, solutions are part of the course and the visibility checks look for learner data instead.
- `/draft-unit` takes scripted replies and expected answers from a real run of the tool learners use; new walk-through check that they match the current tool.
- Patterns from the Agentic Skillset Builder: `/grill-course` and `/draft-unit` ask for the instructor's words first and keep rounds short; `/to-quiz` and `/course-retro` copy input pasted in chat into the files; `/map-resources`, `/to-course-plan`, `/walk-through` and `/review-unit` present decisions in batches of at most five; every writing skill offers a commit; `/setup-course` creates `CLAUDE.md`; `/course-retro` writes skill proposals to `SKILL-PROPOSALS.md`.
- Adopted the core of the Agentic Skillset Builder (`.skillset-core.json`): `render_canvas.py` with `--print`/`--pdf` (HTML output unchanged), `scripts/check_skillset.py`, maintainer skill `release-skillset`. The printed canvas is now generated from `COURSE-CANVAS.md` (its prompts moved into `print:` lines), so the template is the single source of the canvas.
- `/show-canvas` also counts decisions logged with `**Canvas block:**` (the decision log format of Agentic Data Science).

## 0.2.0 – 2026-11-05

- New skill `/show-canvas`: renders `COURSE-CANVAS.md` as an HTML page laid out like the printed canvas (`scripts/render_canvas.py`, standard library only). Empty blocks are marked as not decided or not drafted; with `DECISIONS.md`, each block shows its decisions and those newer than the canvas version. `live` re-renders on every change. Also reads the `CANVAS.md` of Agentic Data Science.
- `/to-quiz`: a house style per course (title, text under the title, closing questions every quiz ends with, theme), asked once and kept in the Quizzes line. `export_quiz.py` takes `--description` and `--closing` (choice questions without a correct answer, or open text). Feedback from a real course.
- `/to-slides`: slides show only what the room needs at that moment; links to other units, outlooks, background and where to find things later go into the speaker notes (except on homework and outlook slides). Feedback from a real course.
- `/review-unit` asks its decisions as multiple-choice questions, each with its own context (the finding and where it is, why it matters, constraints, options with consequences, the recommendation first), and asks the verdict last. Feedback from a real course: questions without background left the instructor guessing.

- New skill `/to-quiz`: questions on the previous unit go into one private quiz source; the quiz is created through a connector when one is connected (Formbricks has an official MCP server with OAuth sign-in), otherwise exported with `scripts/export_quiz.py` for Formbricks (survey JSON for the Management API) or Microsoft Forms (Quick Import `.docx` plus answer key). Slides show the quiz link, not the questions.
- `/setup-course` settles the handbook, quiz tool and slide format at the start of the course. `/to-slides` publishes approved decks as PDF to the handbook and links them from the unit page. New checks for quizzes and slide PDFs; `RESOURCES.md` has a quiz column.

- New skill `/to-slides`: builds a unit’s slides from its approved session plan (outline first, then the deck in the format recorded in `AGENTS.md`). Slides are part of the unit cycle: `/draft-unit` suggests them, `/walk-through` treats published decks and task slides as participant material, `/review-unit` and `course-checks` check them, and `RESOURCES.md` has a slides column.
- `/to-slides` revised after its first test run on a real course: opening slides, video-check and live-filled slides, a timing table, where outlines live, keyword-only content and ambiguous tasks become decisions, in-session tasks without a participant page are flagged, and decks are recorded as mirrors so fixes reach them. `/course-retro` fixes every mirror.

- Courses are planned in **units** instead of weeks, so the skills fit weekly courses, block courses and self-paced modules alike. `draft-week` and `review-week` are renamed to `draft-unit` and `review-unit`. `/setup-course` asks what a unit is called and how many there are, and records this in `AGENTS.md`.

## 0.1.0 – 2026-11-03

- First draft: canvas (guide, SVG, PDF, template), process, principles, nine user-invoked skills and three reference skills.
- `walk-through` revised after its first test run on a real course: read the tools learners invoke, check data against task claims, sequential fallback without sub-agents, cross-persona summary and a list of steps walked without finding.
