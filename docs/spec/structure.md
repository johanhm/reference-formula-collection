# Structure and build

## Codes

| Level | Example | Rule |
| --- | --- | --- |
| Source | `university` | Folder name. Shown by the domain number: 00 to 19 university, 20 to 39 trade school, 40 to 59 work, 60 to 79 life, 90 to 99 reference. |
| Domain | `03` | Two digits, unique in the whole book. Used for folders and volumes. |
| Discipline | `AUT` | Three letters, unique in the whole book. |
| Course | `AUT09` | Discipline plus two digits. |
| Sheet | `AUT09A` | Course plus a letter. More than 26 sheets means the course must be split. |
| Card | `AUT09A-03` | Sheet plus two digits. |

- Codes are fixed when phase 1 starts. After that a code is never reused or renumbered, even when the reading order changes or a course is removed.
- A new course gets the next free number in its discipline.
- The reading order is the order in the discipline list, not the number.

## Folders

Text, figures and figure scripts use the same path: source / domain / discipline / course. [The placement rules](placement-rules.md) decide the path.

```text
src/
  catalog.json                       # sources, domains and disciplines: code, name, order
  style/page.typ
  university/                        # also trade/, work/ and life/
    03-engineering-and-technology/
      aut-automotive-engineering/
        09-tire-mechanics/
          course.json                # everything about this course
          a-slip-and-grip.typ        # sheet AUT09A
assets/
  university/03-engineering-and-technology/aut-automotive-engineering/09-tire-mechanics/
    AUT09A-01.svg
scripts/
  figkit.py  symbolkit.py            # shared drawing tools
  figures.py                         # runs the figure scripts
  figures/
    university/03-engineering-and-technology/aut-automotive-engineering/09-tire-mechanics/
      a_slip_and_grip.py             # draws the AUT09A figures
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
  "needs": ["PHY01", "MEC01"],
  "sheets": [],
  "terms": [],
  "sources": [],
  "checked": null
}
```

- `needs` lists the courses to read first. The maps are drawn from it. Circles are not allowed.
- `terms` has the same fields as today: term, symbol, definition, card. The current study fields stay as they are.
- `checked` is the date when facts that can change (law, medicine, standards, prices) were last checked.
- Page numbers are no longer stored. They differ between editions, so Typst finds them when it compiles.
- `lists` holds the symbols, standards, laws and constants of the course. The last chapter is built from them. See [symbols and standards](symbols-and-standards.md).
- A course that is only a link has `"see": "MEC06"` and no sheets.
- `scripts/refresh_index.py` joins all course files into one temporary catalog under `build/`. That file is not committed.

## Flexible build

```text
uv run scripts/build_pdf.py --select AUT              # one discipline
uv run scripts/build_pdf.py --select AUT09,PHY,07     # course, discipline, domain
uv run scripts/build_pdf.py --select life             # a whole source
uv run scripts/build_pdf.py --edition vehicle         # a saved selection
uv run scripts/build_pdf.py --all                     # everything in one PDF
uv run scripts/build_pdf.py --volumes                 # everything, one PDF per volume
```

An edition is a small file:

```json
{ "title": "Vehicle Engineering", "include": ["00", "AUT", "ELE", "MTX"], "exclude": ["AUT14"], "index": true }
```

How it works: the script turns the selection into a list of sheets and gives the path to Typst as an input (`sys_inputs`). `book.typ` reads that list instead of the whole catalog. Every selection gets its own contents, maps, page numbers and index.

**Links to sheets that are not in the edition.** A reference prints `PHY01A, p. 12` with a link when the sheet is included. Otherwise it prints the code and title without a link. A missing sheet must never stop a build, but a code that does not exist anywhere must.

Both parts were tried with the compiler version used here: the selection as an input, and the reference with and without its target.

### Everything in one PDF, or volumes

**One PDF with everything is possible.** Tested with copies of today's sheets on this PC (compiler limited to 15 GB of memory):

| Pages | Time | Memory at most | PDF |
| ---: | ---: | ---: | ---: |
| 221 (today) | 7 s | 2.5 GB | 13 MB |
| 413 | 11 s | 3.2 GB | 24 MB |
| 797 | 15 s | 4.5 GB | 46 MB |
| 1,565 | 26 s | 7.2 GB | 90 MB |

Memory grows evenly, about 0.35 GB per 100 pages. The whole tree with index is about 6,500 pages, so expect around 24 GB of memory, a minute or two, and a PDF of about 370 MB. That is calculated from the table, not tested. It fits in this PC's 32 GB, but WSL gets only 15 GB today and would need a higher limit.

Volumes are still useful for printing, for small computers and for CI:

- One volume has at most 400 sheets. Each domain is a volume, and a larger domain is split between two disciplines.
- Page numbers start at 1 in each volume. References between volumes use codes.
- `--volumes` skips volumes that have not changed.
- If one run needs too much memory, the volumes can be joined into one PDF afterwards. Links between volumes then need extra work.
- `reference.pdf` stays as the **core** edition with today's content, so the existing download link keeps working.

### Terms and index

You should find a term close to the subject, not at the end of the book. All lists are built from `terms` in `course.json`:

1. **Course:** up to 20 key terms with definitions on its last sheet.
2. **Discipline:** every term of the subject with its definition, in alphabetical order, at the end of the subject. This is the main place to look. Terms that live in another subject are listed with a link.
3. **Domain:** a short list with only the term and its code.
4. **Whole book:** the last chapter has the same short list for everything. It has no definitions.

Today there are about 8 terms per sheet and 54 terms with definitions per page. With 5,589 sheets that would be around 44,000 terms, or about 810 pages spread over the subjects.

One concept has one definition in one course. Words with different meanings get the field in brackets, for example "Activity (chemistry)".

## Figure scripts

```text
uv run scripts/figures.py AUT09       # one course
uv run scripts/figures.py AUT         # one discipline
uv run scripts/figures.py --changed   # only scripts changed since the last commit
```

- One script per sheet. It writes only that sheet's figures and never Typst text.
- The same script must give the same file on every computer. Round coordinates and write no dates. Today seven figures change in the last decimals when they are redrawn on another setup: `06B-01`, `06B-04`, `06B-05`, `08B-08`, `14A-06`, `20B-03` and `38B-03`.
- Shared drawing code goes in `figkit.py`. Course scripts do not import each other.
- Aim for less than 30 kB per figure. The complete book will have more than 20,000 figures.

## Checks and CI

`check_catalog.py` must check:

- codes are unique and match the folder and file names
- `src`, `assets` and `scripts/figures` have the same course folders
- every sheet, figure, term and reference exists
- `needs` has no circles
- a symbol, standard or law is listed in only one course
- a course marked as reviewed has sources, a term list and, when required, a "why and where" card (moved sheets lack these at first and stay as draft)

It must no longer expect exactly 63 chapters.

- **Pull request:** check everything, but compile only the volumes that changed.
- **Master:** compile all volumes as parallel jobs. The standard GitHub machines may not have enough memory for one single PDF.
- **Release:** one PDF per volume, the core edition and the master index, with checksums as today.

## Also change in phase 1

- `AGENTS.md`, `README.md` and `CONTRIBUTING.md`: new paths, codes and commands. `AGENTS.md` says printed references use page numbers and not codes. The new rule is code plus page number.
- `src/style/page.typ`: `card-figure` and `panel` find the chapter from the first two characters of the card number. They must look up the course folder instead.
- Keep a table from old to new sheet codes ([migration.md](migration.md)), because printed copies use the old ones.
