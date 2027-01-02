# The reference and its attachments

[Spec](README.md) · [Data model](collection-model.md) · [Print proofs](examples/collections.md) · [Country and statistics records](world-tables.md) · [Prerequisites](prerequisites.md)

**Keep the teaching sheets, symbols and basic comparisons in the book.** Put long runs of similar entries in separate PDFs. A reader looking up a flag can identify it in the book, then open a country profile, find its currency and compare other places using the same currency.

## Proposed download layout

```text
Reference.pdf
attachments/
├── Countries.pdf
├── Currencies.pdf
├── Learning-paths.pdf
└── World-statistics.pdf
```

This is the proposed reading set. The current published filename stays `reference.pdf`. The [local samples](examples/collections.md) demonstrate the first three attachments. The fourth is a proposal. Preview files are for design review only.

| File | What to keep there | Find it by |
| --- | --- | --- |
| `Reference.pdf` | Subject sheets with their diagrams, legends and local standards. Full symbol finder including flags, consolidated standards, laws, constants, formulas, essential material data, short code tables, basic statistics and index | Term, subject, symbol, standard or code |
| `Countries.pdf` | One [profile per country or territory](world-tables.md#layout-for-tab09), capital, busiest airport, 2D map, land and maritime boundaries, history, government, languages and culture. Regional maps and a border index follow the profiles | Name, local name, ISO code, M49, neighbor pair or sea |
| `Currencies.pdf` | [Currency directory](world-tables.md#currency-directory) with codes, minor units, issuers, coins, notes, monetary unions and historical changes. Reverse index by country or territory | Currency, ISO 4217, issuing authority or place |
| `Learning-paths.pdf` | [What you need to know first](prerequisites.md#learning-paths) for the courses you choose, and the table for all courses, from the same background records. The same pages can follow the index in a combined edition | Field, course or subject |
| `World-statistics.pdf` | Longer [comparative series](world-tables.md#comparisons-for-tab10), trends and distributions with coverage, definitions, survey wording and source notes | Indicator, year or place |

The small set of basic indicators in `TAB10` is part of every core edition. The counts belong with the learning paths. The currency directory expands `TAB07` from `ECO04`. The place directory keeps its `TAB09` ID. Moving a list to its own file does not create a course or change existing IDs.

## Expanded library

See the [printable A4 plan](examples/library-plan.typ) in the [proof guide](examples/collections.md). The following bundles group related downloads. Keep the actual PDFs side by side under `attachments/` so a reader can add one file at a time. A bundle selects existing files. It does not duplicate records or require another copy of a PDF. The stars identify the available design samples.

```text
Reference.pdf *                     subjects, symbols, standards, basic statistics
attachments/
├── Learning
│   └── Learning-paths.pdf *        what to learn first, and a table of all courses
├── Places
│   ├── Countries.pdf *             profiles, capitals, airports and sea borders
│   ├── Regions.pdf                 continents, regions, provinces and states
│   ├── Time-zones.pdf              zone maps and clock changes
│   ├── Airports-and-ports.pdf      facilities, codes and traffic
│   └── World-heritage.pdf          sites, history and locations
├── Society and economy
│   ├── Languages-and-scripts.pdf   names, writing systems and use
│   ├── Currencies.pdf *            codes, issuers, coins and banknotes
│   └── Companies.pdf               groups, brands and dated rankings
├── Maps and statistics
│   ├── World-atlas.pdf             matching map plates
│   │   ├── People                  density, languages, religion, culture
│   │   ├── Government              institutions, elections and borders
│   │   └── Resources               oil, metals, forests, soils and crops
│   └── World-statistics.pdf        full tables, trends and definitions
├── Nature and agriculture
│   ├── Animals.pdf                 illustrated identification and ranges
│   ├── Plants.pdf                  trees, flowers, leaves and fruit finder
│   └── Crops.pdf                   fruits, grains, vegetables and other crops
├── Vehicles
│   ├── Cars.pdf                    model generations and chassis
│   ├── Aircraft.pdf                families, variants and airframes
│   └── Tanks.pdf                   historical models and silhouettes
└── Science
    ├── Substances.pdf              physical properties and conditions
    └── Planetary-systems.pdf       stars, planets and orbits
```

**When to split a file.** Start flowers as an illustrated section of `Plants.pdf` and fruits as a finder shared with `Crops.pdf`. Start resource maps as one atlas section. Give a section its own download when readers need it independently, its update schedule differs or its size makes the parent hard to print. The underlying data keeps its IDs.

**Where to put a number.** Keep the essentials and how to interpret them in the reference. Put a few defining values beside each item. Put long comparisons of places and years in `World-statistics.pdf`, geographical patterns in `World-atlas.pdf` and specialized rankings beside their collection. A company revenue ranking belongs in `Companies.pdf`. A table of national oil production belongs in `World-statistics.pdf`. The matching oil map uses that same series.

**Build order.** First prove the same geographic series in a profile, table and map. Then try the species, fruit and crop links, followed by a car generation and its chassis. These test three different needs before expanding the number of records. See the [owners, record examples and map rules](collection-model.md).

## Sources for further collections

The first three extend the place profiles. The [illustrated guides](collection-model.md#illustrated-collections) and [atlas layers](collection-model.md#world-atlas) have additional sources. Use official identifiers where available. Confirm reuse rights, update frequency and coverage before importing any dataset.

| Order | Candidate | Repeated entry and useful reverse lookup | Starting source |
| ---: | --- | --- | --- |
| 1 | `Airports-and-ports.pdf` | Facility, city served, coordinates, transport function, airport or port identifiers and dated traffic. Look up a location by a code on a ticket or freight document. A trade location may serve several facilities | [UNECE UN/LOCODE](https://unlocode.unece.org/recommendation16/), [IATA](https://www.iata.org/en/publications/directories/code-search/) and national traffic statistics |
| 2 | `Languages-and-scripts.pdf` | Language, local name, codes, scripts, direction, geographic use and dated speaker estimates. Index both ways because a language can use several scripts and a script can serve many languages | [Library of Congress language codes](https://www.loc.gov/standards/iso639-2/php/code_list.php) and [ISO 15924 registry](https://unicode.org/iso15924/). Census sources supply speaker counts |
| 3 | `Time-zones.pdf` | Zone identifier, representative city, territory, standard offset, clock changes and effective dates. Find all zones in a country. A fixed UTC offset alone loses seasonal and historical changes | [IANA Time Zone Database](https://www.iana.org/time-zones) |
| 4 | `Substances.pdf` | Substance, formula, structural diagram, phase, physical properties, conditions, uncertainty and uses. Search by name, identifier or formula. Keep common constants and the periodic table in the book | [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/) |
| 5 | `World-heritage.pdf` | Site ID, locator map, inscription year, criteria, historical context and all participating states. Find transboundary sites from either side | [UNESCO World Heritage List](https://whc.unesco.org/en/list/) |
| 6 | `Animals.pdf` and `Plants.pdf` | Accepted scientific name, synonyms, rank, parent taxon and source checklist. Start with a defined region or group. Use a separate source for distribution and conservation status | [Catalogue of Life releases](https://www.catalogueoflife.org/data/download) |
| 7 | `Planetary-systems.pdf` | Host star, confirmed planets, discovery method and date, orbital period, radius, mass and uncertainties. Compare planets around the same star. Keep alternate published estimates attached to their sources | [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html) |

## May we print the data?

The book has the license CC BY 4.0, so anyone may sell copies. Data that only allow private or non-commercial use cannot be printed in it. Checked 2027-01-02:

| Source | License | Print it? |
| --- | --- | --- |
| Natural Earth, IANA time zones, OurAirports | Public domain | Yes |
| USGS, EIA | US public domain | Yes, but not pictures from others |
| Marine Regions, GeoNames, WorldPop, FAO forest data | CC BY 4.0 | Yes, with credit |
| Catalogue of Life, Kew checklist | CC BY 4.0 | Names yes. Check each list, and not Kew's texts or pictures |
| geoBoundaries | Different for each layer | Check each layer |
| Pew Research, religion | Only excerpts | A few rows, not a world map |
| UN/LOCODE, FAO GAEZ | Unclear | Ask first |
| IPU Parline, seats in parliaments | Forbids commercial use | No. Use each parliament's own page |
| Fortune Global 500 | Personal use only | No. Use the companies' own reports |

## Publication rules

- Every attachment works alone. Include a scope statement, snapshot date, abbreviations, source and license notes, searchable names and a local index. Mark partial coverage. Use only flags in color.
- Generate each view from the same records as the teaching chapters. An update to a flag, place name or currency relationship must reach every use. Store the observation period separately from the publication date.
- Within one file use linked page numbers. Across files print the destination filename and stable lookup key. Add relative links where supported and test with the folder moved. Losing a companion file must leave the core book usable.
- Each PDF starts at page 1. Adding an attachment leaves the book's pagination and index intact. Build from checked snapshots, report missing entries and include only populated, verified files in a release.
