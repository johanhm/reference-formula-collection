# Update plan

How we get from today's book to the new one. One lead agent plans, hands out work and merges. Subagents do the work in parallel, and never two in the same files.

**We do this in phases over several months.** [Phase A](phase-a.md) builds the foundation first: today's book in the new structure. Then come automotive, electrical engineering, cabling and CAD. That page is the checklist, and we tick things off there. The whole [curriculum](curriculum/) is a map of what can come later, not a promise.

## What is decided

| Question | Decision | Rules |
| --- | --- | --- |
| Numbers | UNESCO fields 01 to 10 at university. Names, no numbers, for life, work and trade school. Course codes such as `AUT09` stay | [Field numbers](classification.md) |
| Card | Same size and look. Idea in bold first, labels in the picture, source in gray beside the title, and at most one last line | [Parts of a card](writing-guide.md#the-parts-of-a-card) |
| Long lists | Countries, currencies, maps, animals and cars are separate PDFs | [Attachments](attachments.md) |
| Learning order | Each course stores what you need first. Printed as learning paths with counts | [Learning paths](prerequisites.md#learning-paths) |
| Picture code | One named function per picture, sorted by topic | [Picture code](structure.md#picture-code) |
| Astra's review | The text is used. The layouts are replaced by [page-design.typ](examples/page-design.typ) | [What was taken](#what-we-took-from-the-review) |

## Steps

```text
1 Picture code ──► 2 Folders and numbers ──┬─► 3a New card ────────┐
                                           ├─► 3b Flexible build ──┼─► 4 Pilot ──► 5 Old cards ──► 6 New courses
                                           └─► 3c Learning paths ──┘
                                           └─► 7 Attachments, any time after step 2
```

| Step | Work | Agents | Done when |
| --- | --- | --- | --- |
| **0. Two wrong cards** | `52A-05` and `54A-05` say things the studies did not find. [Corrections](review.md#findings-in-the-existing-pages) | 1 | The cards match the studies |
| **1. Picture code** | 70 scripts with 16,500 lines become small files with readable names. One chapter is converted first as a model | 1 first for the shared tools and the electrical chapters. Then 2 or 3 at a time, each with its own scripts | Every picture is the same file, byte for byte. Only its name is new |
| **2. Folders and numbers** | Move 192 sheets to course folders by script, split `catalog.json`, new codes, mixed sheets split | 1, nobody else works meanwhile | Every sheet looks the same except codes and page numbers. All links work |
| **3a. New card** | Add the new card to `page.typ` beside the old one | 1 | The sample cards print as in the design |
| **3b. Flexible build** | `--select`, editions, volumes, CI | 1 | One discipline, one edition and the whole book build |
| **3c. Learning paths** | Background for the first disciplines, `learn.py`, the printed pages | 1 | No circles, and paths for ten courses read by a person |
| **4. Pilot** | Three new courses of different kinds, and `24A` and `07B` redone with the new card | 3 writers, 1 reviewer | **You approve it on paper** |
| **5. Old cards** | 1,226 cards get the new form. 90 made-up equations become a sentence | 3 to 6 writers, 1 reviewer | Each discipline is reviewed |
| **6. New courses** | Phase A: only the courses on the [checklist](phase-a.md#2-then-add-your-subjects). Later phases: you choose again | Same | The [checklist](writing-guide.md#checklist-before-a-course-is-done) is met |
| **7. Attachments** | A later phase. Countries first, then currencies, then the map atlas | 1 per PDF | Every number has a source, a year and a [license](attachments.md#may-we-print-the-data) |

Pilot courses, all from phase A: `AUT09` Tire Mechanics (formulas), `ELE13` Wiring, Connectors and Harness Design (tables and drawings), `AUT18` Vehicle Diagnostics (a method, almost no formulas).

**Why this order.** Pictures get their own names first, so moving a card no longer breaks its picture. The folders are moved before anything new is written, so nothing is written twice. Nothing large starts before you have seen the pilot on paper.

**For later phases.** The [review](review.md#essentials-to-add-first) found gaps that matter more than new subjects: everyday numbers, finding and judging evidence, lost phone and accounts, unpaid bills, and helping a relative in care.

## How the agents work

- **The lead** is the only one who changes shared files: `page.typ`, `scripts/drawing/`, `scripts/draw.py`, the discipline list and the spec. The lead merges, runs all checks and looks at the pages.
- **A worker** owns its files alone. In step 1 a list of scripts, later one discipline. Each worker has its own branch and worktree and makes one commit per finished part.
- **A reviewer** did not write the text. It checks facts against the sources, units, and the printed page as an image.
- **Scripts do what can be done by script.** Agents only do what needs judgment, such as names, texts and pictures.
- **Start small.** Two or three workers first. More when the first merge was easy.
- **Stop any time.** Each part is committed, and the status is saved per course as `planned`, `draft` or `reviewed`. A new chat can continue from this page alone.
- **Count the cost** after the first batch of each step, and use it to plan the rest of that step.
- Each step has its own branch. It is merged into local `master` when you say so. Nothing is pushed unless you ask.

Text for a worker in step 1:

```text
Convert these picture scripts: <LIST>. Work only on them and on assets/figures/<TOPICS>.
Read "Picture code" in docs/spec/structure.md and the finished files in scripts/figures/functions.
Give every picture, function and variable a name that says what it is. Write a docstring that says what the picture shows.
Do not change how any picture looks. Prove that every SVG is the same, byte for byte.
Ruff and Pyright must pass. Commit one script at a time. Report what you could not do.
```

Text for a writer in steps 4 to 6:

```text
Write course <CODE>. Work only in its folder and in its picture topic.
Read docs/spec/writing-guide.md, the <DISCIPLINE> part of docs/spec/curriculum/ and two finished sheets.
Compare the subject list with two real syllabi first. Report missing subjects. Do not move or add courses.
Search the catalog before you define a term. If it exists, link to it.
Note what the reader must know first, and what only helps.
Choose the last line of each card by judgment. Many cards need none.
Look at every page as an image. Finish with the checklist, and report what you could not check.
```

## What we took from the review

| Astra's suggestion | What we do |
| --- | --- |
| UNESCO numbers, next to our own | Yes, but only UNESCO. Two systems would be confusing: 03 was engineering with us and 07 is engineering at UNESCO |
| Required and recommended background | Yes. Stored per course and subject |
| One picture with the links of 75 courses | No. It cannot be followed. One path per course instead |
| Long lists as attachments, built from the same data | Yes |
| Missing essentials and gaps in degrees | Yes. They go first in step 6 |
| One application, history or trivia note on every card | Only where it fits, chosen for each card |
| No worked examples or quiz questions | No quizzes. Examples in plain words are fine, without calculations |
| Standards listed in every domain, symbols with their subject | Yes |
| Comparison of how people govern themselves | Yes |
| Separate field checks for every single course | No. One field per discipline, and 228 courses with their own |

## Still open

- **Size.** The full tree is about 5,609 sheets. Lower depth in business, law and the humanities is the easiest way to make it smaller.
- **Languages.** The list in `LAN` is a suggestion.
