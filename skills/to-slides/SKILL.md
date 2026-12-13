---
name: to-slides
description: Build the slides for one unit from its approved session plan - one section per input block, one slide per group task - in the course's slide format. Type the unit after the command.
disable-model-invocation: true
---

# To slides

Build the slides for one unit. Read `COURSE-CANVAS.md`, `RESOURCES.md`, `DECISIONS.md`, the `## Agentic course creation` section of `AGENTS.md`, and the unit’s approved session plan and participant page; load `assumed-knowledge`. Slides are built from the plan, never the other way round: if the session plan is not approved yet, stop and suggest `/draft-unit`.

## 1. Settle the format once

If `AGENTS.md` says `Slides: none` (for example a self-study course), stop: say so and suggest `/walk-through`.

The format is normally settled in `/setup-course`. If `AGENTS.md` has no `Slides:` line, ask, leading with a recommendation from what exists (earlier decks, the tools in block 5):

- **Format and tool**: for example a claude.ai Slides artifact, `.pptx`, Google Slides, Markdown slides (Marp, reveal.js).
- **Where decks live** and who sees them: shown in class only, or published to participants afterwards. Published decks are participant material.
- **Template**: an existing deck or design system whose look to follow.

- **Where outlines live**: recommend a private folder next to the session plans (for example `slides/<unit>-outline.md`), since outlines hold sample answers.

Write the answer as `- Slides: <format>, <deck location>, <outline location>, <published to participants: yes|no>, template <link>` in `AGENTS.md` and log it in `DECISIONS.md`.

## 2. Outline from the plan

Video notes come first: for the videos due before this session (the previous unit's homework, which the quiz and the session build on) and for the videos due before the next one (this unit's homework), a note per video written from its transcript should exist (for example `checks/videos/week-NN.md`: what it teaches, what it assumes, gaps for the tasks). If notes are missing or a transcript is not readable (sign-in, paywall), say so explicitly, name the videos, and ask the instructor for access or the transcripts. Continue without them only if the instructor agrees, and then state the risk in the result: questions, slides or tasks may rest on content the video does not cover, or miss what it does. Write missing notes in a sub-agent with a fresh context when your environment supports it (one per week of videos): it reads the transcripts and returns the notes file, so the transcripts do not fill this session.

Write the outline to its file before any slide: a timing table (plan minutes, slides and minutes per slide for each block), then one entry per block of the session plan, in its order:

- **Opening**: a cover, an agenda slide with the plan’s blocks in the words learners use, without minutes, and a hidden timing slide with the clock time at which each block starts, for the instructor.

- **Input block**: a section sized to its minutes (as a rule, one content slide per two to three minutes). List the claims each slide makes and where they come from: the session plan, its sample answers, the canvas, the participant page. Numbers come from the plan’s sample answers or are computed again; never invented. When the plan gives only a keyword (“scale types”), do not fill it from your own knowledge: mark the slide *content missing in the plan* and make it a decision.
- **Group work**: one task slide with the task in the same wording as the participant page, the time box, the expected result, where to work (repository, data, starting notebook) and where to post or hand in. Load `learner-instructions`. If the participant page does not contain the task (in-session tasks often live only in the session plan), take the plan’s wording and flag it: the slide is then the only place learners see the task, and it is participant material whether or not the deck is published. Flag every task with more than one reasonable reading (for example “average” over days or over rows) as a decision.
- **What each task needs**: for every group-work slide, list what the task needs (concepts, tools, clicks, accounts) and where learners met each: material assigned *before* this session, or a slide earlier in it. Homework assigned after the session does not count. When something is new in this session and applied right away, one concept slide is not enough: plan a live demo or worked example of the task’s exact steps, with a fallback slide, price it into the block’s minutes, and flag it as a decision.
- **Plenary**: one slide with the question or the criteria for feedback. Content produced in the room (groups’ answers, charts) gets an empty frame to fill live.
- **Timing**: check the plan’s minutes before building. A quiz with discussion takes about 4 minutes per item, closing questions included; a live demo takes twice its rehearsed time (at least 5 minutes if not rehearsed). Setup steps in a group task (accounts, repositories, cloning, sign-in, installs) get their own minutes. The blocks add up to the session length, and one block is marked as the one to cut, with the homework before it; it is never the activity the block exists for. A plan that fails this is a decision for the instructor, not something to fix in the slides.
- **Video check**: the quiz link from `RESOURCES.md` (and a QR code where the format allows), not the questions; answers and explanations in the speaker notes only. If the unit has no quiz yet, suggest `/to-quiz` first.
- **Break, outlook**: one slide each; the outlook repeats the homework in the participant page’s wording.

Mark every slide that would reveal a sample answer before learners have worked on it. Those go after the task slide, as hidden or backup slides, or are left out of the published deck.

End the outline with the decisions it needs (overloaded blocks, missing content, ambiguous tasks, whether the deck is published), each with options and a recommendation, and the result of the slide checks from `course-checks` that can already run on an outline. Show it and wait for the instructor. This is the stop point; edits to content go into the session plan first, then into the outline.

## 3. Build

Build the deck in the settled format and template:

- Name blocks by what learners do (“Quiz”, “Show your results”), not by teaching terms (“video check”, “gallery walk”).
- A short title on every slide that states its point: one line, about six words or fewer (“Beat the usual”, “Two verdicts per card”), not a topic (“Results”) and not a summary of everything on the slide.
- Show, don't list: every content slide carries one visual that holds the idea, such as a process as boxes and arrows, a small chart, a comparison grid, a timeline, or icons with short labels, drawn with the deck's own shapes and styles. Numbers in a visual that are not results are labelled as an illustration.
- Little text: headings and short phrases, about 30 words besides the title. Full sentences, examples, caveats and what the instructor says go into the speaker notes, taken from the session plan.
- A process or a diagram with several parts builds up with click steps, one part per click, with the click order in the speaker notes.
- Only what the room needs at that moment of the session. Links to other units, outlooks, background and where to find things later go into the speaker notes; the homework and outlook slides are the exception, since that is their job.
- Every link, repository name, command and deadline exactly as in its source of truth in `RESOURCES.md`.
- Slides and notes refer to a video or reading by when learners meet it: material assigned after the session is “homework after this session”, never “the video covers …”.
- Live demos get a fallback slide (a screenshot or the expected output) in case the demo fails.
- A term learners meet for the first time (from a tool, a skill or the course) is explained in one plain sentence on the slide where it first appears, never only in the speaker notes or on a later slide.
- Minutes on the slides: the first slide of each block names its minutes in its kicker (`Group work · 20 minutes`); the slides after it belong to that block. Instructors edit minutes on the slides, so once the deck exists these are the timing source. Price a slide that asks the room questions at 4–5 minutes, and add about 3 minutes per breakout round; a presenter cue like a click count goes into the speaker notes, never onto the slide.

## 4. Check and hand over

Preview every slide you built or changed with all click steps shown: nothing outside the margins, nothing overlapping, no title on two lines. Then run the slide checks from `course-checks` (consistency with plan and participant page, timing, no early sample answers, links). For a deck stored as files, run [`scripts/deck_timing.py`](scripts/deck_timing.py) on a fresh copy after every change to the deck, also after the instructor edited it: it adds up the minutes on the slides, fails when they exceed the session length and, with `--write-timing`, rewrites the hidden timing slide from them. Then bring the session plan and the outline in line with the slides. Fix what fails, then show the deck with a list of the slides you were unsure about.

Decks are mirrors: they repeat facts from the session plan and the participant page, including their gaps. Add each deck to the mirrors of those facts in `RESOURCES.md`, so a fix to a page also reaches the decks that repeat it.

If decks are published to participants, publish the approved deck to the handbook: export it as PDF (when the slide tool can only be exported by hand, ask the instructor to export it and say exactly where to save it), name it after the unit (for example `week-02-slides.pdf`), put it in the handbook’s assets path from `AGENTS.md`, remove speaker notes and hidden answer slides from the export, and link it from the unit’s participant page under its materials. A later change to the deck means a new export; the PDF in the handbook is a mirror of the deck.

Offer a commit (when the course repository uses git).

Done when the instructor has approved the deck, `RESOURCES.md` lists it for the unit with status *draft*, and its location is linked from the session plan, and, if published, the PDF is linked from the unit’s participant page. If the deck is published to participants, suggest `/walk-through <unit>` next; otherwise `/review-unit <unit>`.
