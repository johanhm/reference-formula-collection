# Structure and build

## Codes

| Level | Example | Rule |
| --- | --- | --- |
| Source | `university` | `university`, `trade`, `work`, `life` or `reference` |
| Domain | `07` | At university the [UNESCO field number](classification.md). Elsewhere a name, such as `home-and-household` |
| Discipline | `AUT` | Three letters, used once in the whole book |
| Course | `AUT09` | Discipline plus two digits |
| Subject | `slip-angle` | Permanent key for the idea. It does not change if the card moves |
| Sheet | `AUT09A` | Course plus a letter. More than 26 sheets means the course must be split |
| Card | `AUT09A-03` | Sheet plus two digits |

- Codes are fixed when phase 1 starts. After that a code is never reused or renumbered, even when the reading order changes or a course is removed.
- A new course gets the next free number in its discipline.
- The reading order is the order in the discipline list, not the number.
- A compiled table such as `TAB02` keeps one code, however many pages it fills.

## Folders

Text lies in course folders. Pictures and the code that draws them lie in topic folders and are named after what they show, so a picture keeps its name when a card moves.

```text
src/
  catalog.json                       # sources, domains, fields and disciplines
  style/page.typ
  university/                        # also trade/, work/ and life/
    07-engineering-manufacturing-and-construction/
      aut-automotive-engineering/
        09-tire-mechanics/
          course.json                # everything about this course
          a-slip-and-grip.typ        # sheet AUT09A
assets/figures/
  tires/
    slip-angle.svg                   # named after what it shows
scripts/
  draw.py                            # draws pictures, see below
  drawing/                           # shared tools: canvas, axes, labels, styles
  figures/
    tires/
      slip_and_grip.py               # one function per picture
editions/
  core.json  vehicle.json  ...       # what goes in a printed book
```

## Catalog

Today one `catalog.json` of 427 kB holds everything. Agents working in parallel would get conflicts there all the time. Split it:

```json
{
  "code": "AUT09",
  "title": "Tire Mechanics",
  "status": "planned",
  "background": null,
  "subjects": {
    "slip-angle": {"name": "Slip angle", "background": null, "card": null}
  },
  "sheets": [],
  "terms": [],
  "sources": [],
  "checked": null
}
```

- The field comes from the discipline in [fields.json](fields.json). A course has its own `field` only when it differs. Field numbers are text, so that 07 keeps its zero.
- `subjects` holds each concept once. A planned subject can have an unknown location or requirements. Set `card` to its canonical destination once written.
- Use [background metadata](prerequisites.md) on domain records in the shared catalog, on each course and on each subject. The `background` object has separate `required` and `recommended` links. A null value marks an unassessed record. See the [pilot records](examples/prerequisites.json).
- Subject `references` point to measures, collections and illustrative records by stable ID. Keep them separate from required and recommended background. See the [source tree](collection-model.md#source-tree) and [population pilot](examples/population.json).
- `terms` currently uses `term`, optional `symbol`, `definition` and `ref`. Preserve the distinction between references to an entire sheet and to a particular card. See the [catalog types](../../scripts/catalog_data.py).
- `checked` is the date when facts that can change (law, medicine, standards, prices) were last checked.
- Page numbers are no longer stored. They differ between editions, so Typst finds them when it compiles.
- `lists` holds the [symbols, standards, laws and constants](symbols-and-standards.md) of the course. For [world tables](world-tables.md#records-and-checks), the owner references the files holding place, event, measure and observation records. Use stable keys to join them. A course can reference another course's record.
- Resolve `lists.standard_uses` against the catalog's standard definitions. Generate the [standards list at the end of each domain chapter](symbols-and-standards.md#standards-in-every-domain) and merge those lists into `TAB02` for the edition.
- A course that is only a link has `"see": "MEC06"` and no sheets.
- `scripts/refresh_index.py` joins all course files into one temporary catalog under `build/`. That file is not committed.

## Flexible build

```text
uv run scripts/build_pdf.py --select AUT              # one discipline
uv run scripts/build_pdf.py --select AUT09,PHY,07     # course, discipline, UNESCO field
uv run scripts/build_pdf.py --select life             # a whole source
uv run scripts/build_pdf.py --edition vehicle         # a saved selection
uv run scripts/build_pdf.py --all                     # everything in one PDF
uv run scripts/build_pdf.py --volumes                 # everything, one PDF per volume
```

A number always means a UNESCO field, and a longer number a smaller part: `07`, `071` or `0716`. Everything else is chosen by name, such as `life/home-and-household`.

An edition is a small file.

```json
{ "title": "Vehicle Engineering", "include": ["foundations", "AUT", "ELE", "MTX"], "exclude": ["AUT14"], "index": true }
```

The script turns the selection into a list of sheets and gives the path to Typst as an input (`sys_inputs`). `book.typ` reads that list instead of the whole catalog. Every selection gets its own contents, page numbers and index.

The [optional dependency appendix](prerequisites.md#optional-appendix) follows the index when an edition sets `"background_appendix": true`. The default is `false`. Catalog lookup and CSV export remain available in either case.

**Links to sheets that are not in the edition.** An included reference shows its title and a linked page number. For a known target outside the selection, give its title and home course without a page link. Reject references that do not resolve anywhere in the catalog.

Both parts were tried with the compiler version used here: the selection as an input, and the reference with and without its target.

### Everything in one PDF, or volumes

**A single PDF for all teaching volumes is possible.** Tested with copies of today's sheets on this PC (compiler limited to 15 GB of memory):

| Pages | Time | Memory at most | PDF |
| ---: | ---: | ---: | ---: |
| 221 (today) | 7 s | 2.5 GB | 13 MB |
| 413 | 11 s | 3.2 GB | 24 MB |
| 797 | 15 s | 4.5 GB | 46 MB |
| 1,565 | 26 s | 7.2 GB | 90 MB |

Memory grows evenly, about 0.35 GB per 100 pages. The whole tree with index is about 6,500 pages, so expect around 24 GB of memory, a minute or two, and a PDF of about 370 MB. That is calculated from the table, not tested. It fits in this PC's 32 GB, but WSL gets only 15 GB today and would need a higher limit.

Volumes are still useful for printing, for small computers and for CI:

- One volume has about 400 sheets at most. Life, work and trade school are one volume each. At university each field is a volume. Fields 02, 04, 05 and 07 are larger and are split by narrow field, and 07 further by detailed field.
- Page numbers start at 1 in each volume. References between volumes use codes.
- `--volumes` skips volumes that have not changed.
- If one run needs too much memory, the volumes can be joined into one PDF afterwards. Links between volumes then need extra work.
- `reference.pdf` stays as the **core** edition with today's content, so the existing download link keeps working.

### Separate reference collections

See the [PDF tree](attachments.md). Keep the core index, symbols, standards, basic statistics and compact code tables in the book. Build `Countries.pdf` and `Currencies.pdf` independently from the shared records. Both carry local page numbers and a reverse index. The optional prerequisite pages can be exported independently. The [proof builder](examples/build_proofs.py) illustrates this separation without changing the production build.

### Terms and index

You should find a term close to the subject, not at the end of the book. All lists are built from `terms` in `course.json`:

1. **Course:** up to 20 key terms with definitions on its last sheet.
2. **Discipline:** every term of the subject with its definition, in alphabetical order, at the end of the subject. This is the main place to look. Terms that live in another subject are listed with a link.
3. **Public domain** lists terms with links to their canonical pages.
4. **Whole book** lists each term with its subject page. Definitions stay with the subjects.

Today there are about 8 terms per sheet and 54 terms with definitions per page. With 5,589 sheets that would be around 44,000 terms, or about 810 pages spread over the subjects.

One concept has one definition in one course. Words with different meanings get the field in brackets, for example "Activity (chemistry)".

## Picture code

```text
uv run scripts/draw.py                            # everything
uv run scripts/draw.py functions                  # one topic
uv run scripts/draw.py linear-function            # one picture
uv run scripts/draw.py --changed                  # only what changed since the last commit
uv run scripts/draw.py --list                     # all names with a description
```

One function draws one picture. The function name becomes the file name, and the first line of the docstring says what the picture shows:

```python
@picture()
def linear_function(figure: Figure) -> None:
    """Four lines y = mx + 1: the slope m sets the steepness."""
    axes = Axes(figure, x_range=(-3, 4), y_range=(-2, 4), x_label="*x*", y_label="*y*")
```

This draws `assets/figures/functions/linear-function.svg`. The card asks for it by name: `picture: "functions/linear-function"`.

- **Names** say what something is: `figure`, `axes`, `slope`, `vertex_y`. No single letters such as `f`, except symbols from the formula itself.
- **No card codes** in Python or in file names. A card may move, and the picture stays.
- **One file per sheet or theme**, in a topic folder, with at most about 400 lines. There is no central list of pictures. The command finds them.
- **Shared tools** lie in `scripts/drawing/`. Files with pictures do not import each other.
- **A comment** explains a number that cannot be understood from its name, such as a position chosen to avoid a line.
- **The same code gives the same file** on every computer. Round coordinates and write no dates. Today seven pictures change in the last decimals on another setup: `06B-01`, `06B-04`, `06B-05`, `08B-08`, `14A-06`, `20B-03` and `38B-03`.
- **Ruff and Pyright** pass without exceptions.
- Aim for less than 30 kB per picture. The complete book will have more than 20,000.

## Checks and CI

`check_catalog.py` must check:

- codes are unique and match the folder and file names
- every picture on a card exists, and every picture is used
- every sheet, figure, term and reference exists
- each discipline has a valid field and lies in the folder of that field
- each reviewed subject resolves to one primary card
- assessed domain, course and subject links resolve without self-links, duplicates or conflicting strengths
- required links alone form an acyclic graph. Recommendations may be reciprocal
- enabling the appendix preserves sheet numbers and index targets, and all card and index links resolve in both builds
- each course on the graph links to its statistics row and back, and the PDF and CSV agree on all nine measures for every course and subject
- each symbol meaning, standard or law has one owner. Variant references resolve to the right source and the compiled legend links to the home sheet
- each domain has a standards review, all uses resolve and `TAB02` contains every edition-specific standard from the domain lists exactly once
- the [collection checks](collection-model.md#acceptance-checks) pass and shared values agree across every selected view
- the [country roster and statistics checks](world-tables.md#records-and-checks) pass for the edition's selection and data snapshot
- a course marked as reviewed has sources, a term list and, when required, [an opening application or guide to choosing a method](writing-guide.md#why-and-where). Moved sheets stay in draft until reviewed.

It must no longer expect exactly 63 chapters.

- **Pull request:** check everything, but compile only the volumes that changed.
- **Master:** compile all volumes as parallel jobs. The standard GitHub machines may not have enough memory for one single PDF.
- **Release:** one PDF per volume, the core edition, selected attachments and the master index, with checksums as today.

## Also change in phase 1

- `AGENTS.md`, `README.md` and `CONTRIBUTING.md`: new paths, codes and commands. Keep linked page numbers for printed lookup references.
- `src/style/page.typ`: `card-figure` and `panel` find a picture from the first two characters of the card number. A card must name its picture instead.
- Keep a table from old to new sheet codes ([migration.md](migration.md)), because printed copies use the old ones.
