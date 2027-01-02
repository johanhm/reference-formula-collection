# Where things go

Readers browse by **source → domain → course → subject**. Editors store courses under **source / local volume group / discipline / course**. Every course has one home. Other routes link to it.

| Reader level | Meaning | Example |
| --- | --- | --- |
| Source | Usual learning setting | University |
| Domain | ISCED-F broad field | 07 Engineering, manufacturing and construction |
| Course | Coherent set of outcomes | Tire Mechanics (`AUT09`) |
| Subject | Lookup unit with a permanent key | Slip angle |

The local folder is 03 Engineering and Technology. Automotive Engineering (`AUT`) is its discipline. These two editorial labels organize files and editions.

## Step 1: Source

The source is chosen for a whole **discipline**, never for a single course. Go from the top. The first yes decides.

| Order | Question | Source |
| ---: | --- | --- |
| 1 | Is it a subject in a normal university degree? | **University** |
| 2 | Do you learn it at a trade school or a driving school? | **Trade school** |
| 3 | Do you need it only in a job, and learn it there? | **Work** |
| 4 | Is it something most adults need, or a hobby? | **Life** |

A hobby that needs a certificate, such as hunting or flying, is still a hobby and goes in Life. A practical skill can draw on university theory through its background metadata.

**Reference** contains the compiled symbol and standards registers, basic statistics, compact tables and index. Large directories such as countries and currencies have their own [attachment PDFs](attachments.md). A [cross-field appendix](prerequisites.md#optional-appendix) can follow the index if the edition requests it. Symbols, standards, laws and constants live with the subject that uses them. See [symbols and standards](symbols-and-standards.md).

Because university comes first, a skill you use at home can still belong there. Training belongs to Sports Science, and handling emotions belongs to Psychology.

## Step 2: Domain

Use [ISCED-F 2013](classification.md) for the public domain across all sources. Classify each course by its main subject matter. Start with the [candidate fields](isced.json). Check the syllabus against UNESCO's inclusions and exclusions before selecting a detailed field. Its first three digits give the narrow field and the first two give the domain. For Tire Mechanics, the path is 07 → 071 → 0716.

Leave unsupported assignments open. Keep the course accessible through its source and name. Record the evidence for mixed courses. Never derive a field number from a folder, a course prefix or a prerequisite.

Choose a local volume group for the discipline by content and practical print size. A new local group needs at least two disciplines that do not fit elsewhere. It cannot create a new UNESCO field.

## Step 3: Discipline

A subject is its own discipline when **both** are true:

1. It has its own degree, profession, certificate or clear everyday name.
2. It has at least two courses of its own.

Otherwise it is a course in the closest discipline.

## Step 4: Course

1. **Search first.** If more than half of the content is already in another course, add the rest there as topics.
2. **Choose the subject that develops the knowledge**, not the one that uses it. Statistics for psychologists is still Statistics.
3. **General before special.** The general version is the home. A special version is its own course only when it has content the general one lacks. `AUT13` Battery Management and Aging is more than `ENR03` Energy Storage.
4. **Still two possible homes?** Choose the one where most of the courses it needs are.
5. **Size:** a course fills 2 to 26 sheets. Less than that is a topic. More than that must be split.

### Theory and practice

The same subject may be in two sources only when the practical version has its own steps, tools or rules. Example: Electrical Engineering explains how current works. `ELI02` Electrical Work at Home shows how to change a switch and what the law lets you do. Classify any knowledge the practical subject draws on as required or recommended in its metadata.

## Step 5: Subject

Give each separately searchable idea or skill a name, stable key, location, scope and [background metadata](prerequisites.md#what-authors-record). Use the same key wherever the subject appears. A course title alone cannot identify its required background.

## Examples of hard cases

| Subject | Place | Why |
| --- | --- | --- |
| Strength training | `SPO09` Strength Training | Part of a university subject |
| Managing emotions | `PSY19` Managing Emotions | Part of a university subject |
| Learning how to learn | `EDU11` Learning How to Learn | Part of a university subject |
| Machine and electrical safety | `OHS05` Machine and Electrical Safety | Part of a university subject |
| Battery and data rules for products | `LEU07` Product and Technology Regulation | They are laws |
| House painting | `PNT03` Outdoor Painting | A trade with its own certificate |
| Traffic rules | `DRV01` Traffic Rules and Signs | Needs a license |
| Part numbers | `PDT01` Part Numbers and Labels | Learned at work |
| Sales and product management | `CMM` and `PDM` | Mostly learned at work, even if some universities have a course |
| Coaching | `LOC02` Coaching and People Management | The course follows its discipline, and leadership is a university subject |
| Cooking | `COO02` Cooking Methods | Everyone does it without training |
| First aid | `AID01` First Aid and CPR | Most adults need it |
| Drawing symbols | `MEC31` Drawing Symbols and Mechanical Standards | Lives where it is used. The last chapter collects all symbols |
| Flying a small plane | `FLY04` Takeoff, Circuit and Landing | A hobby. The theory is in `AER` and `AVI` |
| Boating certificate | `BOT07` Boating Certificates and Radio | A hobby. Professional shipping is `NAU` |
| Wine and beer | `DRK01` Tasting and Describing | A hobby. How they are made in industry is in `FSC` |
| Retail | `RET01` Retail Strategy and Formats | Handelshögskolan has a full degree in it |

## Before a discipline is written

Compare the discipline with two university catalogs and their course syllabi, or use the official training plan for a trade. For everyday skills, check a recognized competence framework or a documented practical task. Record the program, level, course, version, date, required or optional status and assessed outcomes. Match these to the subjects, flag omissions and explain local additions. The [Tire Mechanics comparison](classification.md#building-the-curriculum-below-a-field) illustrates how two syllabi inform a course.

## Who decides

- A writer who finds a wrong place reports it and does not move anything.
- The lead agent decides with these rules. If they do not give a clear answer, ask the owner and add the case to the table above.
- After phase 1 has started, a course that moves gets a new code only if its discipline changes. The old code stays as a link.
