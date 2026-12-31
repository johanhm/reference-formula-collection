# Spec: from engineering book to university reference

Status: proposal, 2026-12-31. No sheets are changed yet.

## Goal

One reference that covers the established knowledge taught in university degrees, plus the practical skills an adult needs, in the same style as today: one compact card per idea, with a formula or rule, its conditions and a picture. The book is organized by where you normally learn something, and then by subject: **source / domain / discipline / course**. You can print all of it or only the part you need.

## Files in this spec

| File | Use it for |
| --- | --- |
| [placement-rules.md](placement-rules.md) | Where a course, discipline or domain belongs, and why |
| [symbols-and-standards.md](symbols-and-standards.md) | Where each symbol, standard and table lives, and how the last chapter is built |
| [structure.md](structure.md) | Folders, codes, catalog, figures, flexible build |
| [writing-guide.md](writing-guide.md) | How to write a sheet, also for subjects without formulas |
| [curriculum/](curriculum/) | All disciplines, courses and topics. One folder per source, one file per domain |
| [migration.md](migration.md) | Where each of today's 193 sheets goes |
| [requests.md](requests.md) | Your wish list: what exists, what is missing, where it goes |

An agent that writes a course reads the writing guide and its own part of one curriculum file. It does not need the rest.

## Coverage

The tree covers 199 disciplines and 1,750 courses. Your JSON was the starting example (12 domains, 104 disciplines, 613 courses), and everything in it is kept. The other 95 disciplines and 1,137 courses are marked "(new)". When a whole discipline is new, only its heading is marked.

| Domain | Disciplines | Courses | Sheets, about |
| --- | ---: | ---: | ---: |
| **University** | **155** | **1,531** | **4,956** |
| [00 Foundations and Tools](curriculum/university/00-foundations-and-tools.md) | 3 | 16 | 68 |
| [01 Natural Sciences](curriculum/university/01-natural-sciences.md) | 14 | 173 | 520 |
| [02 Formal Sciences](curriculum/university/02-formal-sciences.md) | 8 | 131 | 623 |
| [03 Engineering and Technology](curriculum/university/03-engineering-and-technology.md) | 27 | 353 | 1,395 |
| [04 Medicine and Health Sciences](curriculum/university/04-medicine-and-health-sciences.md) | 19 | 160 | 375 |
| [05 Social Sciences, Education and Media](curriculum/university/05-social-sciences-education-and-media.md) | 20 | 169 | 412 |
| [06 Business and Management](curriculum/university/06-business-and-management.md) | 16 | 114 | 408 |
| [07 Law](curriculum/university/07-law.md) | 5 | 87 | 393 |
| [08 Humanities](curriculum/university/08-humanities.md) | 12 | 125 | 291 |
| [09 Arts, Architecture and Design](curriculum/university/09-arts-architecture-and-design.md) | 14 | 90 | 207 |
| [10 Agriculture and Environmental Sciences](curriculum/university/10-agriculture-and-environmental-sciences.md) | 9 | 56 | 115 |
| [11 Services, Safety and Defense](curriculum/university/11-services-safety-and-defense.md) | 8 | 57 | 149 |
| **Trade school** | **8** | **33** | **99** |
| [20 Building and Workshop Trades](curriculum/trade/20-building-and-workshop-trades.md) | 6 | 24 | 72 |
| [21 Driving and Vehicle Trades](curriculum/trade/21-driving-and-vehicle-trades.md) | 2 | 9 | 27 |
| **Work** | **8** | **48** | **198** |
| [40 Working Life](curriculum/work/40-working-life.md) | 8 | 48 | 198 |
| **Life** | **27** | **130** | **336** |
| [60 Home and Household](curriculum/life/60-home-and-household.md) | 5 | 32 | 89 |
| [61 Personal and Social Life](curriculum/life/61-personal-and-social-life.md) | 6 | 32 | 86 |
| [62 Health, Safety and Outdoors](curriculum/life/62-health-safety-and-outdoors.md) | 3 | 14 | 33 |
| [63 Hobbies and Leisure](curriculum/life/63-hobbies-and-leisure.md) | 13 | 52 | 128 |
| **Reference** | **1** | **8** | **0** |
| [90 Compiled Tables](curriculum/reference/90-compiled-tables.md) | 1 | 8 | 0 |
| **Total** | **199** | **1,750** | **5,589** |

- 22 of the courses are only links, because the same course is listed in two disciplines. They get no sheets of their own.
- 129 courses already have at least one sheet today.
- Topics are the minimum for a course. The writer may add what a normal textbook for the course treats as basic.

### Is anything missing?

The tree was compared with these lists:

| List | Result |
| --- | --- |
| [ISCED-F 2013](https://www.eur.nl/sites/corporate/files/2019-06/Overview%20ISCED%20codes.pdf), the international list of 80 fields of education | All have a home, except alternative medicine, which is left out |
| [Swedish Higher Education Ordinance](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/hogskoleforordning-1993100_sfs-1993-100/), 39 professional degrees | All have a home |
| Degrees at [the agricultural university (SLU)](https://lagen.nu/1993:221) and [the Swedish Defence University](https://lagen.nu/2007:1164) | All have a home |
| [CIP 2020](https://nces.ed.gov/ipeds/cipcode/browse.aspx?y=56), the US list of study programs | Used to find gaps. Some parts could not be read, mainly business and some health subjects |
| Course lists of [Handelshögskolan](https://www.hhs.se/education/bachelor/business-economics/program-structure/), two bachelor and five master programs, read 2026-12-31 | The core was there. 21 courses were missing, mainly in retail, finance and accounting, and are added. Its language courses are in `LAN` |

This makes the list of fields close to complete. The list of courses can never be: universities create new ones every year, and most of the added courses come from general knowledge and not from course catalogs. A missing course can be added at any time without changing other codes. A missing topic is added by the person who writes the course.

### Outside university

Trade school, work and life have 43 disciplines and 211 courses. They cover your own list, what the book already had about working life, and what these sources point to as essential:

| Source | What it adds |
| --- | --- |
| [LifeComp](https://joint-research-centre.ec.europa.eu/lifecomp/conceptual-reference-model_en), the EU framework for personal and social skills | Self-regulation, flexibility, well-being, empathy, communication, cooperation, learning to learn |
| [DigComp](https://joint-research-centre.ec.europa.eu/digcomp/digital-competence-framework_en), the EU framework for digital skills | Finding information, sharing, creating, safety, solving problems |
| Surveys of what people wish school had taught ([UK](https://www.highspeedtraining.co.uk/hub/wishful-skills-in-schools/), [US](https://www.fox10phoenix.com/news/us-students-want-financial-planning-life-skills-education-survey)) | Budget first, then mental health, insurance, taxes, home repair, cooking, cleaning. These are small surveys ordered by companies |
| [Swedish advice on home preparedness](https://www.krisinformation.se/en/hazards-and-risks/home-preparedness/) | Water, food, heat and information for about a week |

Hobbies have their own domain, 63. Several of them need a certificate, and the course follows what the test asks for: [hunting](https://www.naturvardsverket.se/om-oss/aktuellt/nyheter-och-pressmeddelanden/2025/februari/sa-gar-det-till-att-ta-jagarexamen/), [boating](https://www.transportstyrelsen.se/sv/sjofart/fritidsbatar/kunskap-och-kompetens/utbildning-for-fritidsbat/) and [flying](https://www.easa.europa.eu/en/node/16636). They are short overviews and do not replace the training.

Some practical skills belong to a university subject and are placed there: training, emotions, stress, learning, everyday nutrition, project management and presentations.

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
 LIFE         60 Home and household   61 Personal and social   62 Health, safety, outdoors
              63 Hobbies and leisure
 WORK         40 Working life
 TRADE        20 Building and workshop       21 Driving and vehicles
 =========================================================================
 UNIVERSITY
   Society    05 Social, education, media   06 Business   07 Law
              08 Humanities                 09 Arts, architecture, design
   Applied    03 Engineering   04 Medicine and health
              10 Agriculture and environment   11 Services, safety, defense
   Core       01 Natural sciences           02 Formal sciences
   Base       00 Foundations: numbers, units, notation, method
 =========================================================================
 REFERENCE    90 Symbols, standards, laws, tables, index: collected from all of the above
```

There are three zoom levels, all generated from the catalog:

1. **Book map:** sources and domains as layers (one page).
2. **Domain map:** disciplines as modules, with arrows to the modules they need.
3. **Discipline map:** courses as services. Each shows what it needs and what it gives.

## Plan

| Phase | Work | Done when |
| --- | --- | --- |
| 1. Refactor | New folders, codes, split catalog, figure runner, editions, CI. No new content. Then split the few sheets that mix subjects, and build the last chapter from the lists. | All 193 sheets look the same as before, except codes and page numbers. All checks pass. |
| 2. Pilot | Five courses of different kinds (below). | You approve the look on paper. |
| 3. Your work | Priority 1 in [requests.md](requests.md), then leadership and change. | Each course meets the checklist in the writing guide. |
| 4. Engineering | Priority 2, then the rest of domains 00 to 03. | Same |
| 5. Other university domains | One domain at a time. | Same |
| 6. Trade school, work and life | Domains 20 to 63. Can move earlier if you want. | Same |

Pilot courses, one of each kind:

- Formula: `AUT09` Tire Mechanics
- Code: `CSC18` Programming Language Concepts
- Law: `LSE03` Contract Law
- Timeline: `HIS10` Swedish and Nordic History
- Practical skill: `COO02` Cooking Methods

The pilot also measures how much usage one sheet costs. Use that number to plan phases 3 to 6.

## Working with subagents

- **One lead agent** hands out work, merges, and runs the full checks. Only the lead changes shared files such as the style, scripts and discipline list.
- **One writer per discipline**, one course at a time. A writer changes only the course's own three folders.
- **One reviewer** who did not write the course checks facts, units, sources and the rendered page.
- Each discipline has its own branch and worktree, with one commit per finished course.
- Status is saved per course (`planned`, `draft`, `reviewed`). Work can stop when usage runs out and continue later without old chat history.
- Before a discipline is written, its course list is compared with two real course catalogs. See [the rule](placement-rules.md#before-a-discipline-is-written).
- Start with two or three writers. Add more when the merges go smoothly.

Text to give a writer:

```text
Write course <CODE> in the reference book.
Read docs/spec/writing-guide.md and the <DISCIPLINE> part of docs/spec/curriculum/<FILE>.
Do not move or add courses. Report it if something is in the wrong place.
Look at two finished sheets close to your subject before you start.
Change only the src, assets and scripts/figures folders of this course.
Search the catalog before you define a term. If it exists, link to it.
Finish with the checklist in the writing guide and report what you could not check.
```

## Decisions

- **Codes:** confirmed. Sheets get course codes such as `AUT09A` instead of `33A`.
- **Top level:** confirmed. The source comes first: university, trade school, work, life. [The rules](placement-rules.md) decide where everything goes.
- **Symbols, standards and terms:** confirmed. They live in the subject that uses them, and [the last chapter collects them](symbols-and-standards.md).
- **Planning:** changes to this spec go directly to `master`. Phases with code or sheets use their own branches.
- **Size:** open. The full tree is about 5,589 sheets. Lower depth in domains 04 to 11 is the easiest way to make it smaller.
- **Languages:** open. The list in `LAN` is a suggestion.
