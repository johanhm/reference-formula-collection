# Required knowledge and recommended background

**Store the relationships in the catalog. Printing them is optional.** A reader or editor can trace prerequisites, find subjects that share a foundation, or follow a concept into other fields. The normal book has no prerequisite pages, callouts, links in sheet headers or extra index columns.

## What authors record

Give every domain, course and subject a `background` field. Write the relationship on the item that uses the knowledge. Name the smallest useful concept and give a short reason for each link.

| Level | Scope | Example |
| --- | --- | --- |
| Domain | A broad, narrow or detailed [ISCED-F field](classification.md) with an explicit learning focus | Physics, for quantitative mechanics, requires mathematics. History gives useful context to both politics and sociology. |
| Course | The stated outcomes of a specific course | Classical Mechanics (PHY01) uses calculus. Comparative Politics (POL02) recommends Modern History (HIS04). |
| Subject | One concept at its canonical location | Instantaneous velocity requires the derivative. History helps explain changes in representative democracy. |

**Required** means the reader needs this knowledge to understand the stated treatment. **Recommended** means the reader can proceed without it, but it adds perspective or makes application easier. A recommendation never blocks progress. Neither relationship requires completing an entire degree or passing an exam.

For example, the record for representative democracy can include the following metadata.

```json
{
  "name": "Representative democracy",
  "parent": "course:POL02",
  "background": {
    "required": {},
    "recommended": {
      "subject:institutions": "Place elections in their social context.",
      "course:HIS04": "Compare changes in representation over time."
    }
  }
}
```

- Use stable keys such as `domain:05`, `domain:0533`, `course:PHY01` and `subject:velocity`. Preserve leading zeros. Resolve redirects before checking links. Keep the reason beside the target and the evidence in the owning record's sources.
- A `parent` records where an item belongs. It creates no learning requirement. An introductory description of motion can live in Physics without requiring calculus. A specific quantitative treatment can require it.
- Store only immediate links. The course and subject records can point across domains and sources. A requirement for one subject never automatically applies to every subject in the course or field.
- Use `"background": null` for unassessed material. Empty `required` and `recommended` objects mean there are no recorded links beyond the stated baseline for that scope.
- Record an alias, an application or a related topic separately. Its mere existence gives no evidence that a reader needs it first.

## Relationships the catalog can derive

1. **Prerequisites.** Follow all required links recursively. Count each shared foundation once. Stop and flag an unfinished path at an unassessed entry. A required cycle is an error.
2. **Recommendations.** Collect suggestions on the requested item and its required path. Do not follow optional branches into further requirements. When a target is also required by an independent path, show it once as required. Recommendations can be reciprocal.
3. **Siblings.** Items with the same parent are siblings in the catalog. Two detailed fields with the same three-digit prefix are siblings in ISCED-F. They need no dependency on each other.
4. **Shared background.** Find peers at the same level with a common direct input. Preserve the strength on each link. Physics and statistics both use mathematics. Social structures and democracy both benefit from history. Shared background can connect different branches of the catalog.
5. **Later uses.** Reverse the direct links to see where a course or subject is used. Keep required and recommended uses separate. A domain overview may summarize these connections, but a course-level link alone cannot establish a requirement for the entire domain.

Check for missing targets, duplicate keys, self-links, empty reasons and conflicting strengths. Check cycles only among required links. Perform these checks against the catalog even if no graph is printed.

## Inspect without printing

The [sample metadata](examples/prerequisites.json) combines records that would live in the [shared catalog and course files](structure.md#catalog). The relationships are editorial examples for selected outcomes. They have no effect on the published catalog. The [lookup tool](examples/background.py) reads this file directly.

```sh
uv run python docs/spec/examples/background.py
uv run python docs/spec/examples/background.py domain:0533
uv run python docs/spec/examples/background.py course:POL02
uv run python docs/spec/examples/background.py subject:acceleration
```

## Optional appendix

**Approved for the next revision.** The layout and counting rules below apply when an edition requests `"background_appendix": true`. The default is off. Generate the appendix from the same background records used for lookup. Place it after the index so enabling it leaves sheet numbers and index targets unchanged.

### Connections across fields

Use one A4 page for a single [graph across fields](examples/prerequisites.typ). Show direct links only. If all courses cannot fit legibly, label the selection and show a connected subset of courses or a field overview. Use the fields' own background records for a field overview. The graph selection never limits the statistics.

- Draw arrows from earlier knowledge to the text of the item that uses it. Use solid lines with filled tips for required knowledge and dashed lines with hollow tips for recommendations. Include a small key.
- Set each label on two lines. Use a short bold name and a small code on the first line, with an italic subtitle from `scope` below. Keep arrowheads clear of the type.
- Leave labels unboxed. Leave the space below the graph free of tables and summaries.

### Dependency statistics

Start the [statistics table](examples/statistics.typ) on a fresh A4 page. Include one row per course and one per recorded subject in the selected catalog, including items omitted from the drawing. Group by the course's [reviewed ISCED-F detailed field](classification.md#how-to-read-the-crosswalk), showing its code and name, then sort by course code. Keep courses awaiting classification together under **Unassigned**. Indent subjects under their owning course. Neither course membership nor a shared field creates a prerequisite.

Repeat the column headings on each page. Keep a field together when it fits. When a field spans pages, repeat its heading and break between courses where possible. In the PDF, link each drawn course to its row and its table code back to the graph. Leave codes for undrawn courses unlinked.

| Column | Direct | Total |
| --- | --- | --- |
| Requires | Prerequisites the item names | All prerequisites reached through required links |
| Needed by | Items that require this one immediately | All items that depend on this one through required links |
| Recommends | Optional background the item names | Its recommendations plus those of its required prerequisites |
| Optional for | Items that recommend this one directly | All items whose recommendation totals contain this one |

**Depth** is the number of links on the longest required path back to a starting point. Zero means no required background in the assessed scope.

Count unique courses and subjects. Totals include direct links. When several paths reach the same item, count it once. Exclude the item itself. Required status takes precedence over recommended status. Never follow an optional link to infer further requirements. Derive **Needed by** and **Optional for** by reversing the corresponding direct and total sets. Domain records serve as headings and have their own independent metadata.

Flag unassessed records and incomplete paths wherever they affect a count. Reserve zero for a known absence of links or steps. Make the same rows and nine measures available as a sortable CSV even when the appendix is off. Preserve leading zeros in field codes.

### Build the pilot

The [sample relationships and field assignments](examples/prerequisites.json) are a draft. The pilot shows 75 courses and 100 direct links on the first page. Its two table pages cover those courses and 14 subjects across 27 detailed fields. The pilot rejects incomplete course and subject records. Its six columns are arranged by hand and assume links between adjacent columns. A general graph layout, splitting oversized fields and the edition switch are future work.

The CSV provides the same statistics without building the PDF. Import the ISCED-F column as text to preserve leading zeros.

```sh
mkdir -p build/spec-review
uv run python docs/spec/examples/background.py --csv > build/spec-review/dependency-statistics.csv
uv run python -c "import typst; typst.compile('docs/spec/examples/prerequisites.typ', root='.', ignore_system_fonts=True, output='build/spec-review/prerequisites.pdf')"
```
