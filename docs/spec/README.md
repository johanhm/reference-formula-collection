# Spec: from engineering book to university reference

Status: proposal, 2026-12-31. No sheets are changed yet.

## Goal

One reference that covers the established knowledge taught in university degrees, plus the practical skills an adult needs, in the same style as today: one compact card per idea, with a formula or rule, its conditions and a picture. The book is organized like a university: **domain / discipline / course**. You can print all of it or only the part you need.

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

The tree covers 179 disciplines and 1,566 courses. Your JSON was the starting example (12 domains, 104 disciplines, 613 courses), and everything in it is kept. The other 75 disciplines and 953 courses are marked "(new)". When a whole discipline is new, only its heading is marked.

| Domain | Disciplines | of which new | Courses | of which new | Sheets, about |
| --- | ---: | ---: | ---: | ---: | ---: |
| [00 Foundations and Tools](curriculum/00-foundations-and-tools.md) | 3 | 3 | 14 | 14 | 58 |
| [01 Natural Sciences](curriculum/01-natural-sciences.md) | 9 | 1 | 134 | 71 | 422 |
| [02 Formal Sciences](curriculum/02-formal-sciences.md) | 6 | 1 | 119 | 66 | 574 |
| [03 Engineering and Technology](curriculum/03-engineering-and-technology.md) | 27 | 7 | 337 | 205 | 1335 |
| [04 Medicine and Health Sciences](curriculum/04-medicine-and-health-sciences.md) | 19 | 8 | 154 | 89 | 363 |
| [05 Social and Behavioral Sciences](curriculum/05-social-and-behavioral-sciences.md) | 14 | 4 | 123 | 70 | 311 |
| [06 Business and Management](curriculum/06-business-and-management.md) | 17 | 9 | 102 | 66 | 390 |
| [07 Law](curriculum/07-law.md) | 5 | 2 | 87 | 50 | 393 |
| [08 Humanities](curriculum/08-humanities.md) | 11 | 3 | 115 | 71 | 264 |
| [09 Arts, Architecture and Design](curriculum/09-arts-architecture-and-design.md) | 14 | 6 | 76 | 39 | 168 |
| [10 Agriculture and Environmental Sciences](curriculum/10-agriculture-and-environmental-sciences.md) | 8 | 1 | 48 | 19 | 92 |
| [11 Interdisciplinary Sciences](curriculum/11-interdisciplinary-sciences.md) | 11 | 3 | 56 | 24 | 141 |
| [12 Professional and Applied Education](curriculum/12-professional-and-applied-education.md) | 11 | 3 | 59 | 27 | 122 |
| [13 Working Life and Compliance](curriculum/13-working-life-and-compliance.md) | 5 | 5 | 19 | 19 | 95 |
| [14 Life and Practical Skills](curriculum/14-life-and-practical-skills.md) | 18 | 18 | 118 | 118 | 315 |
| [90 Reference Tables](curriculum/90-reference-tables.md) | 1 | 1 | 5 | 5 | 15 |
| **Total** | **179** | **75** | **1566** | **953** | **5058** |

- 26 of the courses are only links, because the same course is listed in two disciplines. They get no sheets of their own.
- 128 courses already have at least one sheet today.
- Topics are the minimum for a course. The writer may add what a normal textbook for the course treats as basic.

### Is anything missing?

The tree was compared with these lists:

| List | Result |
| --- | --- |
| [ISCED-F 2013](https://www.eur.nl/sites/corporate/files/2019-06/Overview%20ISCED%20codes.pdf), the international list of 80 fields of education | All have a home, except alternative medicine, which is left out |
| [Swedish Higher Education Ordinance](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/hogskoleforordning-1993100_sfs-1993-100/), 39 professional degrees | All have a home |
| Degrees at [the agricultural university (SLU)](https://lagen.nu/1993:221) and [the Swedish Defence University](https://lagen.nu/2007:1164) | All have a home |
| [CIP 2020](https://nces.ed.gov/ipeds/cipcode/browse.aspx?y=56), the US list of study programs | Used to find gaps. Some parts could not be read, mainly business and some health subjects |

This makes the list of fields close to complete. The list of courses can never be: universities create new ones every year, and the added courses come from general knowledge and not from course catalogs. A missing course can be added at any time without changing other codes. A missing topic is added by the person who writes the course.

### Life and practical skills

Domain 14 has 18 areas and 118 courses. It covers your own list, plus what these sources point to as essential:

| Source | What it adds |
| --- | --- |
| [LifeComp](https://joint-research-centre.ec.europa.eu/lifecomp/conceptual-reference-model_en), the EU framework for personal and social skills | Self-regulation, flexibility, well-being, empathy, communication, cooperation, learning to learn |
| [DigComp](https://joint-research-centre.ec.europa.eu/digcomp/digital-competence-framework_en), the EU framework for digital skills | Finding information, sharing, creating, safety, solving problems |
| Surveys of what people wish school had taught ([UK](https://www.highspeedtraining.co.uk/hub/wishful-skills-in-schools/), [US](https://www.fox10phoenix.com/news/us-students-want-financial-planning-life-skills-education-survey)) | Budget first, then mental health, insurance, taxes, home repair, cooking, cleaning. These are small surveys ordered by companies |
| [Swedish advice on home preparedness](https://www.krisinformation.se/en/hazards-and-risks/home-preparedness/) | Water, food, heat and information for about a week |

Project management, presentations and planning at work already have a home in domains 06, 08 and 13. Domain 14 links to them.

### Depth

| Depth | Sheets per course, about | For |
| --- | ---: | --- |
| A | 5 | Foundations, engineering core, computing, your work, Swedish, Nordic and EU law and society |
| B | 3 | Other science and engineering, medicine, economics, most practical skills |
| C | 2 | Overview subjects |

The numbers are planning values. A course may use fewer sheets, never empty ones.

### What is left out

- **No scientific support:** homeopathy, astrology, graphology, neuro-linguistic programming, learning styles, personality types such as MBTI, and similar. They may appear only as examples of weak evidence in `SCI03` Evidence and Research Quality.
- **Disputed theories** inside a real field are shown as history, with the state of the evidence.
- **Religion and theology** are covered as history, texts and society. The book does not judge belief.
- **Alternative medicine** is a field in the international list above. It is left out on purpose.

### Law and society

The order is always Sweden, then Nordic, then EU, then the world. Swedish rules are the base text. Nordic differences and EU rules follow on the same sheet when they concern the same question. Law was missing a Nordic layer, so it is now its own discipline (`LNO`). Society has the new discipline `SNE`.

## Map of the book

The visual table of contents works like a software architecture. Lower layers do not depend on higher ones.

```text
 PRACTICE     13 Working life        14 Life and practical skills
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
| 2. Pilot | Five courses of different kinds (below). | You approve the look on paper. |
| 3. Your work | Priority 1 in [requests.md](requests.md), then leadership and change. | Each course meets the checklist in the writing guide. |
| 4. Engineering | Priority 2, then the rest of domains 00 to 03. | Same |
| 5. All other domains | One domain at a time. | Same |
| 6. Life and practical skills | Domain 14. Can move earlier if you want. | Same |

Pilot courses, one of each kind:

- Formula: `AUT09` Tire Mechanics
- Code: `CSC18` Programming Language Concepts
- Law: `LSE03` Contract Law
- Timeline: `HIS10` Swedish and Nordic History
- Practical skill: `COO02` Cooking Methods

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

## Decisions

- **Codes:** confirmed. Sheets get course codes such as `AUT09A` instead of `33A`.
- **Size:** open. The full tree is about 5,058 sheets. Lower depth in domains 04 to 12 is the easiest way to make it smaller.
- **Languages:** open. The list in `LAN` is a suggestion.
