# Spec: from engineering book to university reference

Proposal for the next revision. The design proofs are separate from the published book.

## Goal

Build a compact reference to what people learn across university degrees and the practical skills adults need. Each card pairs one idea with its limits and a labeled visual. A short application, historical note or revealing fact connects it to the world. You can print all of it or only the part you need.

The reader follows **source → domain → course → subject**. For instance, University → 07 Engineering, manufacturing and construction → Fluid Mechanics → Buoyancy. Use [UNESCO ISCED-F numbers](classification.md) for the public domains. An optional narrow or detailed field helps filter long lists. Choose courses and subjects from actual curricula and learning outcomes.

Each subject is a named idea or skill, usually one card. Record [required and recommended background](prerequisites.md) in the metadata for domains, courses and subjects. It can reveal connections across the curriculum without taking space on a sheet. A discipline such as Mechanical Engineering groups courses for ownership and volume selection. Sheets group related subjects on paper.

## Reviewing the layout

Run `uv run docs/spec/examples/build_proofs.py` from the repository root. Start in `docs/spec/examples/compiled/` with `Library-plan.pdf` for the two trees and `Preview.pdf` for the four-page sequence. The [proof guide](examples/collections.md) lists the separate PDF samples and sources. Generated PDFs stay local.

## Files in this spec

| File | Use it for |
| --- | --- |
| [review.md](review.md) | Coverage gaps, evidence on learning, print findings and recommendations for the pilot |
| [society.md](society.md) | Coverage of self-government, political ideas and religion, with a plan for comparing forms of government |
| [attachments.md](attachments.md) | [Proposed download bundles](attachments.md#expanded-library), core book and separate guides, maps and tables |
| [collection-model.md](collection-model.md) | [Source tree](collection-model.md#source-tree), subject metadata, shared records, illustrated catalogs, rankings and thematic world maps |
| [world-tables.md](world-tables.md) | Country maps, land and maritime borders, airports, currencies, milestones and comparative statistics |
| [classification.md](classification.md) | Standard field numbers, alignment audit and the distinction between fields and courses |
| [isced.json](isced.json) | Draft field candidates for all content disciplines with course-specific exceptions |
| [audit_fields.py](audit_fields.py) | [Recalculate coverage or export a CSV](classification.md#reproduce-the-audit) for all 1,720 proposed content courses |
| [prerequisites.md](prerequisites.md) | Store background knowledge at three levels, trace requirements and find related fields |
| [examples/prerequisites.typ](examples/prerequisites.typ) | Optional graph and [statistics by field](prerequisites.md#dependency-statistics). [Build the PDF and CSV](prerequisites.md#build-the-pilot) |
| [field-map.md](field-map.md) | The 80 named ISCED fields, their closest courses and practical uses |
| [examples/subject.typ](examples/subject.typ) | Two standalone A4 design proofs. [Build instructions](review.md#print-proofs) |
| [examples/collections.typ](examples/collections.typ) | [Four-page preview and separate PDF samples](examples/collections.md) with six Nordic profiles. [Build all proofs](examples/build_proofs.py) |
| [placement-rules.md](placement-rules.md) | Where a course, discipline or domain belongs, and why |
| [symbols-and-standards.md](symbols-and-standards.md) | Where each symbol, standard and table lives, and how the last chapter is built |
| [structure.md](structure.md) | Folders, codes, catalog, figures, flexible build |
| [writing-guide.md](writing-guide.md) | How to write a sheet, also for subjects without formulas |
| [curriculum/](curriculum/) | All disciplines, courses and topics. One folder per source, one file per local volume group |
| [migration.md](migration.md) | Where the 192 authored sheets and generated index go |
| [requests.md](requests.md) | Your wish list: what exists, what is missing, where it goes |

Start with the writing guide and the relevant discipline in the curriculum. Check the field mapping and the subjects that the course builds on.

## Coverage

The numbers below identify local volume groups and folders. The [field crosswalk](classification.md#reader-navigation) shows where their courses fit in ISCED-F.

The tree has 199 discipline headings and 1,752 entries. The original plan had 12 domains, 104 disciplines and 613 courses. The other 95 disciplines and 1,139 entries are marked "(new)". When a whole discipline is new, only its heading is marked.

| Local volume group | Disciplines | Courses | Sheets, about |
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
| **Reference** | **1** | **10** | **0** |
| [90 Compiled Tables](curriculum/reference/90-compiled-tables.md) | 1 | 10 | 0 |
| **Total** | **199** | **1,752** | **5,589** |

- 1,720 courses can own authored material. The other entries are 22 links and 10 generated reference lists. The sheet estimate excludes generated pages.
- 128 of those courses receive at least one existing sheet in the [proposed migration](migration.md). They still need a coverage review.
- Topic lists are provisional minima. [Check them against syllabi and assessed outcomes](placement-rules.md#before-a-discipline-is-written) before writing.

### Is anything missing?

The tree was compared with these lists:

| List | Result |
| --- | --- |
| [ISCED-F 2013 field map](field-map.md) | 72 named homes, 7 partial matches and one deliberate exclusion. These are editorial judgments about the plan |
| [Swedish Higher Education Ordinance](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/hogskoleforordning-1993100_sfs-1993-100/), 39 professional degrees | All have a home |
| Degrees at [the agricultural university (SLU)](https://lagen.nu/1993:221) and [the Swedish Defence University](https://lagen.nu/2007:1164) | All have a home |
| [CIP 2020](https://nces.ed.gov/ipeds/cipcode/browse.aspx?y=56), the US list of study programs | Used to find gaps. Some parts could not be read, mainly business and some health subjects |
| Course lists of [Handelshögskolan](https://www.hhs.se/education/bachelor/business-economics/program-structure/), two bachelor and five master programs, read 2026-12-31 | The core was there. 21 courses were missing, mainly in retail, finance and accounting, and are added. Its language courses are in `LAN` |

Field names establish breadth. The [revision review](review.md) identifies missing methods, outcomes and practical skills within those fields. Many proposed courses still need comparison with actual syllabi. A new course can be added without changing other codes.

### Outside university

Trade school, work and life have 43 disciplines and 211 courses. They cover your own list, what the book already had about working life, and what these sources point to as essential:

| Source | What it adds |
| --- | --- |
| [LifeComp](https://joint-research-centre.ec.europa.eu/lifecomp/conceptual-reference-model_en), the EU framework for personal and social skills | Self-regulation, flexibility, well-being, empathy, communication, cooperation, learning to learn |
| [DigComp](https://joint-research-centre.ec.europa.eu/digcomp/digital-competence-framework_en), the EU framework for digital skills | Finding information, sharing, creating, safety, solving problems |
| Surveys of what people wish school had taught ([UK](https://www.highspeedtraining.co.uk/hub/wishful-skills-in-schools/), [US](https://www.fox10phoenix.com/news/us-students-want-financial-planning-life-skills-education-survey)) | Budget first, then mental health, insurance, taxes, home repair, cooking, cleaning. These are small surveys ordered by companies |
| [Swedish advice on home preparedness](https://www.krisinformation.se/en/hazards-and-risks/home-preparedness/) | Water, food, heat and information for about a week |

Hobbies share local group 63. Several of them need a certificate, and the course follows what the test asks for: [hunting](https://www.naturvardsverket.se/om-oss/aktuellt/nyheter-och-pressmeddelanden/2025/februari/sa-gar-det-till-att-ta-jagarexamen/), [boating](https://www.transportstyrelsen.se/sv/sjofart/fritidsbatar/kunskap-och-kompetens/utbildning-for-fritidsbat/) and [flying](https://www.easa.europa.eu/en/node/16636). They are short overviews and do not replace the training.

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

The [comparative overview](society.md) connects local self-government, historical institutions and modern regimes. Look up a flag or emblem in the [symbol collection](symbols-and-standards.md#flags-and-emblems) and follow it to the relevant [country, community or statistics](world-tables.md).

## Map of the book

This is the local folder layout for editors. Its numbers identify groups of printable volumes. Reading order can cross any of these boundaries.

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
 REFERENCE    90 Symbols, standards, basic statistics, other tables and index
 ATTACHMENTS  Countries and territories, currencies, optional prerequisites
```

The contents organize subjects by source, field and course. The compiled tables and alphabetical index give the locations of the actual material.

Keep the learning relationships in the catalog even if they are never printed. The [optional appendix](prerequisites.md#optional-appendix) shows a cross-field graph followed by a separate table of course and subject statistics. The default edition omits it. No sheet, header or index entry depends on it.

## Plan

| Phase | Work | Done when |
| --- | --- | --- |
| 1. Refactor | New folders, field mapping, subject keys, split catalog, figure runner, editions, CI. No new content. Then split the few sheets that mix subjects, and build the last chapter from the lists. | Compare the 192 authored sheets before splitting, allowing for codes and page numbers. Verify regenerated index targets separately. All checks pass. |
| 2. Pilot | Five courses of different kinds (below). Verify the field assignments and both kinds of background links. | You approve the look on paper. |
| 3. Your work | Priority 1 in [requests.md](requests.md), then leadership and change. | Each course meets the checklist in the writing guide. |
| 4. Engineering | Priority 2, then the rest of local groups 00 to 03. | Same |
| 5. Other university volumes | One volume group at a time. | Same |
| 6. Trade school, work and life | Local groups 20 to 63. Can move earlier if you want. | Same |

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
Record the field evidence. Separate required knowledge from recommended background in the course and subject metadata.
Check docs/spec/symbols-and-standards.md for local legends and docs/spec/world-tables.md for any records this course supplies.
Finish with the checklist in the writing guide and report what you could not check.
```

## Decisions

- **Codes:** confirmed. Sheets get course codes such as `AUT09A` instead of `33A`.
- **Top level:** confirmed. The source comes first: university, trade school, work, life. [The rules](placement-rules.md) decide where everything goes.
- **Symbols, standards and terms** belong to their home subjects and the [compiled collections](symbols-and-standards.md). Every domain chapter ends with its [relevant standards](symbols-and-standards.md#standards-in-every-domain). The full register is in `TAB02`.
- **Collection records** link to subjects. Store entities, observations, images and map geometry once and build [several views](collection-model.md#one-observation-several-uses) from the same data. The expanded bundles are proposals.
- **PDF layout** keeps symbols and basic statistics in the book. Separate [attachments](attachments.md) carry full country profiles, regional sea maps and currencies.
- **Flag colors** are the exception to black-and-white printing. Keep the designs identifiable in grayscale.
- **Dependency appendix** approved for the next revision. Store required and recommended background on domains, courses and subjects. Editions may add [one cross-field graph and a table of dependency statistics](prerequisites.md#optional-appendix) after the index. The default is off.
- **Planning:** changes to this spec go directly to `master`. Phases with code or sheets use their own branches.
- **Size:** open. The full tree is about 5,589 sheets. Lower depth in local groups 04 to 11 is the easiest way to make it smaller.
- **Languages:** open. The list in `LAN` is a suggestion.
