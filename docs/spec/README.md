# Spec: from engineering book to university reference

## Goal

A compact reference to what people learn at university, and the practical skills adults need. Each card explains one idea with a picture. You can print all of it or only the part you need.

**Start here:** the [update plan](update-plan.md) says what is decided, in which order we work and how subagents share the work.

You find things by **source → domain → discipline → course → subject**. For example University → 07 Engineering → Automotive Engineering → Tire Mechanics → Slip angle. University uses [UNESCO's field numbers](classification.md).

## Files in this spec

| File | Use it for |
| --- | --- |
| [update-plan.md](update-plan.md) | Decisions, steps, and how the agents work |
| [phase-a.md](phase-a.md) | **The checklist for now**: what we do first, ticked off when done |
| [writing-guide.md](writing-guide.md) | How to write a card and a sheet, and the checklist |
| [examples/page-design.typ](examples/page-design.typ) | How cards, learning paths and country pages look. [Build it](examples/collections.md) |
| [structure.md](structure.md) | Folders, codes, catalog, picture code, flexible build, checks |
| [classification.md](classification.md) | UNESCO field numbers, with [fields.json](fields.json) |
| [placement-rules.md](placement-rules.md) | Where a course, discipline or domain belongs |
| [curriculum/](curriculum/) | All disciplines, courses and topics |
| [requests.md](requests.md) | Your wish list: what exists, what is missing, where it goes |
| [prerequisites.md](prerequisites.md) | What you need to know first, and learning paths |
| [attachments.md](attachments.md) | Long lists as separate PDFs, and which data we may print |
| [collection-model.md](collection-model.md) | How countries, animals, cars and statistics are stored |
| [world-tables.md](world-tables.md) | Country pages, currencies and statistics |
| [symbols-and-standards.md](symbols-and-standards.md) | Where symbols, standards and tables live |
| [society.md](society.md) | Forms of government, political ideas and religion |
| [review.md](review.md) | Astra's review: gaps, evidence on learning, faults in today's pages |
| [field-map.md](field-map.md) | Check against the 80 UNESCO fields |
| [migration.md](migration.md) | Where today's 192 sheets go |
| [check_spec.py](check_spec.py) | Checks links, codes, fields and the table below. Run it after every change |

## Coverage

199 disciplines and 1,756 courses. The first plan had 104 disciplines and 613 courses. What was added is marked "(new)". When a whole discipline is new, only its heading is marked.

| Part | Disciplines | Courses | Sheets, about |
| --- | ---: | ---: | ---: |
| **University** | **155** | **1,535** | **4,976** |
| [Foundations](curriculum/university/foundations.md) | 3 | 16 | 68 |
| [01 Education](curriculum/university/01-education.md) | 2 | 20 | 36 |
| [02 Arts and humanities](curriculum/university/02-arts-and-humanities.md) | 23 | 201 | 478 |
| [03 Social sciences, journalism and information](curriculum/university/03-social-sciences-journalism-and-information.md) | 17 | 143 | 364 |
| [04 Business, administration and law](curriculum/university/04-business-administration-and-law.md) | 18 | 183 | 757 |
| [05 Natural sciences, mathematics and statistics](curriculum/university/05-natural-sciences-mathematics-and-statistics.md) | 24 | 285 | 983 |
| [06 Information and communication technologies](curriculum/university/06-information-and-communication-technologies.md) | 5 | 72 | 328 |
| [07 Engineering, manufacturing and construction](curriculum/university/07-engineering-manufacturing-and-construction.md) | 29 | 356 | 1,356 |
| [08 Agriculture, forestry, fisheries and veterinary](curriculum/university/08-agriculture-forestry-fisheries-and-veterinary.md) | 6 | 39 | 76 |
| [09 Health and welfare](curriculum/university/09-health-and-welfare.md) | 18 | 147 | 349 |
| [10 Services](curriculum/university/10-services.md) | 10 | 73 | 181 |
| **Trade school** | **8** | **33** | **99** |
| [Building and Workshop Trades](curriculum/trade/building-and-workshop-trades.md) | 6 | 24 | 72 |
| [Driving and Vehicle Trades](curriculum/trade/driving-and-vehicle-trades.md) | 2 | 9 | 27 |
| **Work** | **8** | **48** | **198** |
| [Working Life](curriculum/work/working-life.md) | 8 | 48 | 198 |
| **Life** | **27** | **130** | **336** |
| [Health, Safety and Outdoors](curriculum/life/health-safety-and-outdoors.md) | 3 | 14 | 33 |
| [Hobbies and Leisure](curriculum/life/hobbies-and-leisure.md) | 13 | 52 | 128 |
| [Home and Household](curriculum/life/home-and-household.md) | 5 | 32 | 89 |
| [Personal and Social Life](curriculum/life/personal-and-social-life.md) | 6 | 32 | 86 |
| **Reference** | **1** | **10** | **0** |
| [Compiled Tables](curriculum/reference/compiled-tables.md) | 1 | 10 | 0 |
| **Total** | **199** | **1,756** | **5,609** |

- 1,724 courses can have sheets. The others are 22 links to another course and 10 compiled tables.
- 128 courses get at least one of [today's sheets](migration.md).
- The topics are a minimum. [Compare them with real syllabi](placement-rules.md#before-a-discipline-is-written) before writing.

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

Several hobbies need a certificate, and the course follows what the test asks for: [hunting](https://www.naturvardsverket.se/om-oss/aktuellt/nyheter-och-pressmeddelanden/2025/februari/sa-gar-det-till-att-ta-jagarexamen/), [boating](https://www.transportstyrelsen.se/sv/sjofart/fritidsbatar/kunskap-och-kompetens/utbildning-for-fritidsbat/) and [flying](https://www.easa.europa.eu/en/node/16636). They are short overviews and do not replace the training.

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

```text
 FOUNDATIONS   Units, notation and scientific method. First in every edition
 =============================================================================
 UNIVERSITY    01 Education                 06 Information technology
               02 Arts and humanities       07 Engineering and construction
               03 Social sciences           08 Agriculture and veterinary
               04 Business and law          09 Health and welfare
               05 Science and mathematics   10 Services
 TRADE SCHOOL  Building and workshop        Driving and vehicles
 WORK          Working life
 LIFE          Home and household           Personal and social life
               Health, safety, outdoors     Hobbies and leisure
 =============================================================================
 REFERENCE     Symbols, standards, laws, constants, tables and index
 ATTACHMENTS   Learning paths, countries, currencies, maps, animals, vehicles
```

Changes to this spec go directly to `master`. Steps with code or sheets use their own branches.
