# Spec: from engineering book to university reference

Status: proposal, 2026-12-31. No sheets are changed yet.

## Goal

One reference that covers the established knowledge taught in university degrees, in the same style as today: one compact card per idea, with a formula or rule, its conditions and a picture. The book is organized like a university: **domain / discipline / course**. You can print all of it or only the part you need.

## Files in this spec

| File | Use it for |
| --- | --- |
| [structure.md](structure.md) | Folders, codes, catalog, figures, flexible build |
| [writing-guide.md](writing-guide.md) | How to write a sheet, also for subjects without formulas |
| [curriculum/](curriculum/) | All disciplines, courses and topics, one file per domain |
| [migration.md](migration.md) | Where each of today's 193 sheets goes |
| [requests.md](requests.md) | Your wish list: what exists, what is missing, where it goes |

An agent that writes a course reads the writing guide and its own part of one curriculum file. It does not need the rest.

## Coverage

The tree starts from your JSON (12 domains, 104 disciplines, 613 courses). Every course and topic in it is kept. 58 disciplines and 668 courses are added and marked "(new)". When a whole discipline is new, only its heading is marked.

| Domain | Disciplines | of which new | Courses | of which new | Sheets, about |
| --- | ---: | ---: | ---: | ---: | ---: |
| [00 Foundations and Tools](curriculum/00-foundations-and-tools.md) | 3 | 3 | 14 | 14 | 58 |
| [01 Natural Sciences](curriculum/01-natural-sciences.md) | 9 | 1 | 124 | 61 | 390 |
| [02 Formal Sciences](curriculum/02-formal-sciences.md) | 6 | 1 | 111 | 58 | 534 |
| [03 Engineering and Technology](curriculum/03-engineering-and-technology.md) | 26 | 6 | 304 | 172 | 1197 |
| [04 Medicine and Health Sciences](curriculum/04-medicine-and-health-sciences.md) | 18 | 7 | 136 | 71 | 319 |
| [05 Social and Behavioral Sciences](curriculum/05-social-and-behavioral-sciences.md) | 12 | 2 | 99 | 46 | 256 |
| [06 Business and Management](curriculum/06-business-and-management.md) | 16 | 8 | 91 | 55 | 353 |
| [07 Law](curriculum/07-law.md) | 5 | 2 | 73 | 36 | 329 |
| [08 Humanities](curriculum/08-humanities.md) | 11 | 3 | 87 | 43 | 199 |
| [09 Arts, Architecture and Design](curriculum/09-arts-architecture-and-design.md) | 14 | 6 | 64 | 27 | 141 |
| [10 Agriculture and Environmental Sciences](curriculum/10-agriculture-and-environmental-sciences.md) | 8 | 1 | 44 | 15 | 84 |
| [11 Interdisciplinary Sciences](curriculum/11-interdisciplinary-sciences.md) | 11 | 3 | 56 | 24 | 141 |
| [12 Professional and Applied Education](curriculum/12-professional-and-applied-education.md) | 11 | 3 | 56 | 24 | 116 |
| [13 Working Life and Compliance](curriculum/13-working-life-and-compliance.md) | 5 | 5 | 17 | 17 | 85 |
| [14 Everyday Life](curriculum/14-everyday-life.md) | 6 | 6 | 0 | 0 | 0 |
| [90 Reference Tables](curriculum/90-reference-tables.md) | 1 | 1 | 5 | 5 | 15 |
| **Total** | **162** | **58** | **1281** | **668** | **4217** |

- 22 of the courses are only links, because the same course is listed in two disciplines. They get no sheets of their own.
- 128 courses already have at least one sheet today.
- Topics are the minimum for a course. The writer may add what a normal textbook for the course treats as basic.

The added disciplines were checked against the 39 professional degrees in the [Swedish Higher Education Ordinance](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/hogskoleforordning-1993100_sfs-1993-100/) (as amended up to SFS 2026:1486). All 39 have a home in the tree. The separate degree lists for the agricultural university (SLU) and the Swedish Defence University were not read, and neither was an international list of fields.

### Depth

| Depth | Sheets per course, about | For |
| --- | ---: | --- |
| A | 5 | Foundations, engineering core, computing, your work, Swedish, Nordic and EU law and society |
| B | 3 | Other science and engineering, medicine, economics |
| C | 2 | Overview subjects |

The numbers are planning values. A course may use fewer sheets, never empty ones.

### What is left out

- **No scientific support:** homeopathy, astrology, graphology, neuro-linguistic programming, learning styles, personality types such as MBTI, and similar. They may appear only as examples of weak evidence in `SCI03` Evidence and Research Quality.
- **Disputed theories** inside a real field are shown as history, with the state of the evidence.
- **Religion and theology** are covered as history, texts and society. The book does not judge belief.
- **Trade skills and hobbies** wait for domain 14, Everyday Life.

### Law and society

The order is always Sweden, then Nordic, then EU, then the world. Swedish rules are the base text. Nordic differences and EU rules follow on the same sheet when they concern the same question. Law was missing a Nordic layer, so it is now its own discipline (`LNO`). Society has the new discipline `SNE`.

## Map of the book

The visual table of contents works like a software architecture. Lower layers do not depend on higher ones.

```text
 PRACTICE     13 Working life        14 Everyday life (later)
 ---------------------------------------------------------------
 SOCIETY      05 Social   06 Business   07 Law   08 Humanities   09 Arts
 ---------------------------------------------------------------
 APPLIED      03 Engineering   04 Medicine   10 Agriculture
              11 Interdisciplinary           12 Professional
 ---------------------------------------------------------------
 CORE         01 Natural sciences            02 Formal sciences
 ---------------------------------------------------------------
 BASE         00 Foundations: numbers, units, notation, method
```

There are three zoom levels, all generated from the catalog:

1. **Book map:** domains as layers (one page).
2. **Domain map:** disciplines as modules, with arrows to the modules they need.
3. **Discipline map:** courses as services. Each shows what it needs and what it gives.

## Plan

| Phase | Work | Done when |
| --- | --- | --- |
| 1. Refactor | New folders, codes, split catalog, figure runner, editions, CI. No new content. | All 193 sheets look the same as before, except codes and page numbers. All checks pass. |
| 2. Pilot | Four courses of different kinds (below). | You approve the look on paper. |
| 3. Your work | Priority 1 in [requests.md](requests.md), then leadership and change. | Each course meets the checklist in the writing guide. |
| 4. Engineering | Priority 2, then the rest of domains 00 to 03. | Same |
| 5. All other domains | One domain at a time. | Same |
| 6. Everyday life | Choose courses for domain 14 first. | Same |

Pilot courses:

- Formula: `AUT09` Tire Mechanics
- Code: `CSC18` Programming Language Concepts
- Law: `LSE03` Contract Law
- Timeline: `HIS10` Swedish and Nordic History

The pilot also measures how much usage one sheet costs. Use that number to plan phases 3 to 5.

## Working with subagents

- **One lead agent** hands out work, merges, and runs the full checks. Only the lead changes shared files such as the style, scripts and discipline list.
- **One writer per discipline**, one course at a time. A writer changes only the course's own three folders.
- **One reviewer** who did not write the course checks facts, units, sources and the rendered page.
- Each discipline has its own branch and worktree, with one commit per finished course.
- Status is saved per course (`planned`, `draft`, `reviewed`). Work can stop when usage runs out and continue later without old chat history.
- Start with two or three writers. Add more when the merges go smoothly.

Text to give a writer:

```text
Write course <CODE> in the reference book.
Read docs/spec/writing-guide.md and the <DISCIPLINE> part of docs/spec/curriculum/<FILE>.
Look at two finished sheets close to your subject before you start.
Change only the src, assets and scripts/figures folders of this course.
Search the catalog before you define a term. If it exists, link to it.
Finish with the checklist in the writing guide and report what you could not check.
```

## Please confirm before phase 1

1. **Codes:** sheets get course codes such as `AUT09A` instead of `33A`. This is what lets many agents add courses without renumbering.
2. **Size:** about 4,217 sheets, plus maps and indexes. Lower depth in domains 04 to 12 is the easiest way to make it smaller.
3. **Languages:** the list in `LAN` is a suggestion.
