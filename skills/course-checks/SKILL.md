---
name: course-checks
description: Rules and a catalogue of checks that course material must pass before learners see it - alignment, boundary, workload, consistency, visibility, links and setup. Use when planning checks, reviewing a unit, or turning a classroom problem into a check.
---

# Course checks

Course material fails quietly: a missing step, a renamed repository or a sample answer in a public file causes no error until a learner meets it. A **check** is an invariant that must hold before material counts as released, with an expected value from an independent source.

## Rules

- **Independent source.** The expected value comes from somewhere other than the material under check: the canvas, the plan, the source-of-truth file in `RESOURCES.md`, the platform itself (does the link resolve, does the repository exist), or a learner walkthrough.
- **Cheapest type that works.** Prefer *automated* (a script or command), then *walkthrough* (`/walk-through`), then *manual* (a named person ticks it). Record the type in `checks/README.md`.
- **Never loosen a check to pass.** If a check is wrong, change it with a decision in `DECISIONS.md`.
- **Every classroom problem becomes a check**, or a recorded decision that it is not worth one.

## Catalogue

| Check | Expected value from | Typical type |
|---|---|---|
| Every learning goal is assessed at least once | Block 3, `PLAN.md` matrix | automated or manual |
| Every deliverable serves a goal | `PLAN.md` matrix | manual |
| Every step lies inside the boundary at that point | Block 6, `PLAN.md` boundary growth | walkthrough |
| Every object a step refers to (repository, file, room, account) has a creation step or a link | Earlier steps, `RESOURCES.md` | walkthrough |
| Workload per unit adds up and is within plan | Listed lengths, block 5 budget | automated |
| Shared facts match their source of truth | `RESOURCES.md` source-of-truth table | automated (search) |
| No instructor content in public locations (in a public self-study course whose `DECISIONS.md` makes solutions part of the course: no learner data instead) | `RESOURCES.md` visibility column, `DECISIONS.md` | automated (search for markers such as “sample answer”, “instructor notes”) |
| Scripted replies and expected answers in tasks match the current tool (an agent, a skill, a program) | a fresh run of the tool | walkthrough |
| Links resolve | The web | automated |
| Setup works from scratch on each supported system | A clean machine or container per system | walkthrough or manual |
| Sample answers match the current data | Running the code | automated |
| Tasks name where to work (repository, folder, file) | — | walkthrough |
| Every new term (from a tool, a skill or the course) is explained in one sentence on the required page or slide where learners first meet it, not only in optional material | List of the unit's new terms vs. its pages and slides | walkthrough or manual |
| Paid features are marked, with the free alternative | Block 5 tool costs | manual |
| Slides match the session plan and participant page (task wording, links, commands, deadlines) | Session plan, `RESOURCES.md` | automated (search) or manual |
| Slide timing fits the plan (slides per input block vs. its minutes; a slide that asks the room questions before each click takes 4–5 minutes; an input on new concepts that invites questions takes about 1.5 times its slide time, or gets a question slot of its own; each breakout or group-room round adds about 3 minutes to open, join and close, more in a hybrid room) | Session plan | manual |
| The block minutes on the slides add up to at most the session length, and the hidden timing slide matches them | The slides’ minutes | automated (`to-slides/scripts/deck_timing.py`) |
| Session plan blocks add up to the session length; quiz with discussion about 4 min per item, live demo twice its rehearsed time (at least 5 min if not rehearsed); setup steps in group tasks have their own minutes; one block marked to cut, never the activity its block exists for, homework before it; rechecked after every change to the plan | Session plan | automated (sum), manual (rest) |
| Actual start time of each block noted during the session, for the retro | Session | manual |
| No sample answer appears on a slide before the task it answers | Session plan order | manual |
| Every in-session task uses only what learners met before it (earlier units, or an input or demo earlier in the session); no slide or note presents later homework as already seen | Session plan, video notes, `RESOURCES.md` | manual (outline) or walkthrough |
| The slide PDF in the handbook is the current deck, without speaker notes or hidden answer slides | Deck version, `RESOURCES.md` | manual |
| Quiz questions cover only content learners met before the session | Previous unit’s material | walkthrough or manual |
| Correct answers spread across the letters: no letter for more than half the questions, every letter used when there are as many questions as options; no question gives its answer away in its wording | Quiz source | automated (`export_quiz.py` warns on clustering) and walkthrough |
| The listed videos teach what the tasks and the quiz rely on, without assuming material outside the course | Video notes from the transcripts | walkthrough |
| Video notes from transcripts exist for the videos due before this session and before the next one; missing ones are named and their risk stated | Video notes (e.g. `checks/videos/week-NN.md`) | manual |
| Quiz answers and explanations appear only in the private source and the tool’s answer settings | `RESOURCES.md` visibility column | automated (search) |
| The quiz link on the slides and in `RESOURCES.md` opens the quiz for this unit, without signing in (anyone can respond), with the house-style title and all questions, the same options as the source and no answer mark in any option; rerun after every edit by hand | The tool | automated for Microsoft Forms (`to-quiz/scripts/check_forms_link.py --list`), otherwise a private browser window |

## Where checks live

`checks/README.md` lists each check with its type, its command or owner, and the units it applies to. Automated checks are scripts under `checks/`, run with one command. `/review-unit` runs them; `/course-retro` adds new ones.
