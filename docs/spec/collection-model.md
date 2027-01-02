# How collections and statistics fit the curriculum

[PDF bundles](attachments.md) · [Course metadata](structure.md#catalog) · [World data](world-tables.md) · [Working population sample](examples/population.json)

**A subject explains an idea. A collection identifies things. A statistic measures something at a particular time.** A map or ranking is another way to read those records. Keep the teaching route unchanged even when one subject connects to thousands of entries.

## Source tree

```text
Curriculum
└── Learning source → ISCED-F domain → course → subject
    ├── Teaching card, figure and one memorable application or fact
    ├── Required and recommended background
    ├── Terms, symbols and relevant standards
    └── References to entities, measures and collections

Shared records
├── Entities       places, species, crops, companies, vehicle models
├── Relationships  part of, grows in, produced by, uses, variant of
├── Measures       definitions, units, denominators, aggregation rules
├── Observations   entity × place × period × measure × other dimensions
├── Geography      boundaries, grids, coordinate systems and valid dates
├── Assets         photographs, diagrams, maps, captions and rights
└── Sources        publisher, edition, retrieval date, license and scope

Edition
├── Snapshot       selected record versions and source releases
├── Views          profiles, identification plates, rankings, tables, maps
└── Bundles        selected views → ordered sections → PDFs → local indexes
```

The tree shows where records are maintained. The links between them can cross domains. A crop can grow in many countries, and each country can grow many crops. Keep a single record for the crop. A country page looks up the records that refer to that country.

## What goes in the subject metadata

Keep one teaching owner per subject and one steward per shared record. Use links with roles so that a teaching application does not accidentally become a learning prerequisite. The proposed subject entry below sits in the `subjects` dictionary of `HGE02`, Population Geography.

```json
{
  "population-density": {
    "name": "Population density",
    "background": null,
    "card": null,
    "references": {
      "measures": ["density"],
      "collections": ["places"],
      "examples": ["place:sweden"]
    }
  }
}
```

Here `null` means unassessed background and an unwritten teaching card. The subject links to a measure, a collection and one illustrative place. It does not enumerate every place, include annual data or name a PDF. Keep a reverse lookup so the profile can return to the subject. A collection may exist while a teaching card is still planned.

| Record | Store once | Derive when building |
| --- | --- | --- |
| Entity | Stable ID, kind, preferred name, aliases, external codes with validity dates, steward, sources | Search and alphabetic positions, list of appearances |
| Relationship | Source ID, role, target ID, dates, evidence and status | Both directions of a lookup, including variant families and neighbors |
| Measure | Concept, unit, denominator, population, permitted dimensions, missing states, method and aggregation | Labels, comparable groups, derived values |
| Observation | Measure, relevant IDs, geography version, period, value or missing status, uncertainty and source revision | Rank for a chosen population, trend, national summary or shaded area |
| Asset | Subject or entity ID, view, scale, date, creator, source, permission, credit and accessible description | Thumbnail, print crop, grayscale version and credit list |
| View | Selector, grouping, layout, sorting, tie policy, map classification, coverage and source cutoff | Ordered rows, legends, page numbers and cross-references |

Store large record sets beside the owner in data files referenced from `course.json`. Split observations by series and period so an update to company results does not rewrite a botany course. Give each release a manifest of inputs and checksums. Let the edition choose the file and section that display each view.

Use the [SDMX information model](https://docs.sdmx.org/latest/framework/framework/3_framework-the-sdmx-information-model/) as a guide to dimensions, measures and attributes. Use [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) for the distinction between an evolving data series, a dated dataset and its downloadable forms. These are design references. The example JSON uses a small local format.

## One observation, several uses

The [six-place pilot](examples/population.json) is working data. The [Typst reader](examples/nordic.typ) joins places by stable key and checks for missing or duplicate rows. It computes people per square kilometre once from the source values. Two printed views already use that result.

```text
HGE02 → Population density
└── Nordic population, 2025 + corresponding land area
    ├── Reference.pdf          ranked bars and compact comparison
    ├── Countries.pdf          density in the matching profile
    ├── World-statistics.pdf   proposed series by place and year
    └── World-atlas.pdf        proposed shading by reporting area
```

To combine non-overlapping areas, sum people and land separately before division. A national average cannot supply a local density grid. A second source with its own resolution and uncertainty is needed for that map.

## Illustrated collections

| Guide and teaching owner | A repeatable entry | How it connects |
| --- | --- | --- |
| Animals · `BIO06`, `BIO16` | Common and scientific names, identifying silhouette, relative scale, range, habitat, diet and distinguishing feature | Species → parent taxon, synonyms and documented range. Check [Catalogue of Life](https://www.catalogueoflife.org/data/download) and [Darwin Core terms](https://dwc.tdwg.org/list/) |
| Plants and flowers · `BIO07` | Whole plant, leaf, flower and fruit details, flowering season by region, habitat and look-alikes | One plant can appear in the flower finder and a fruit index. Check accepted names using [Kew](https://powo.science.kew.org/) |
| Fruits and crops · `AGR03` | Harvested part, crop or cultivar, climate, growing season, use and commodity code | Separate species, cultivar, harvested product and processed commodity. Link harvest area, production and yield to place and year using [FAOSTAT](https://data.fao.org/catalog/iso/d24a448b-3b62-4c09-8c1d-4a39bb599876) |
| Companies · `ACC06`, `ACC07` | Group, subsidiaries, brands, headquarters, industry, principal products, founding or merger events | Store financial observations per reporting entity. Link manufacturers to individual models. Verify with audited reports and [SEC filings](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) where covered |
| Cars · `AUT21`, `HIS13` | Model, generation, years, manufacturer, side silhouette and a separate chassis or unit-body drawing. Label load-bearing structure, wheelbase and powertrain location | A platform may serve several models. Record variant and body style. Compare [Toyota vehicle lineage](https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/products_technology/vehicle_lineage_chart/vehicle_lineage_chart/index.html) with the [Model T chassis at The Henry Ford](https://www.thehenryford.org/collections/explore/artifact/161931) |
| Aircraft · `AER03`, `AER09` | Family, variant, maker, service dates, role, side and plan views, wingspan and airframe arrangement | Separate aircraft type, variant and individual airframe. Use a matching [type certificate data sheet](https://www.faa.gov/faq/how-can-i-locate-type-certificate-data-sheet-tcds-aircraft) where applicable |
| Tanks · `HIS05`, `MIL04` | Country, era, maker, model, variant, service history, side silhouette, hull and running gear | Link historical records and museum examples to their exact variants. See [The Tank Museum collection](https://tankmuseum.org/tank-nuts/tank-collection) |

**An apple illustrates the split.** Its tree has a botanical record. Blossom and fruit views point to that same tree. A named cultivar has its own identity. The harvested crop links to an agricultural series. A map of orchard suitability needs a model, while a production map needs observed harvests. Keep both meanings visible in the titles.

For famous models, label the selection criterion, such as a documented design milestone, high production volume or historical significance. Include one brief reason for inclusion. Keep actual dimensions separate from schematic drawings. Use original or licensed illustrations and verify image rights independently from the data.

### Ranking large companies

Default to consolidated annual revenue for a specified fiscal period and reporting universe. [Fortune's Global 500](https://fortune.com/ranking/global500/2025/) illustrates a revenue ranking. Keep separate tables for market capitalization on a named date, employees and assets. Define currency conversion, reporting year, consolidated group boundaries, restatements, ties and exclusions. A subsidiary and its consolidated parent must not both contribute the same revenue to an aggregate. Never infer a worldwide ranking from a partial filings database.

## Geography and map layers

Maintain **two independent ways of locating a place**. A physical continent, a statistical region and an administrative subdivision answer different questions.

```text
Regional index       continent or named scheme → region → subregion → place
Administrative index country or territory → first subdivision → local subdivision
Overlays             time zone, river basin, habitat, language area, resource field
```

Use a named convention for continents and [UN M49](https://unstats.un.org/unsd/methodology/M49) for statistical groupings. Allow overlapping, transcontinental and historical memberships. Keep native subdivision names such as county, province, state and prefecture. Use ISO 3166-2 where assigned and dated geometry from national agencies or [geoBoundaries](https://www.geoboundaries.org/). Give time zones [IANA identifiers](https://www.iana.org/time-zones), effective dates and clock changes. One place can span several zones.

### World atlas

Give readers the effect of switching map modes on paper. Repeat the same world extent, equal-area projection and base geography on facing pages. Change one theme at a time. Include a small key, date, unit, source and link to the comparison table. Keep breaks fixed across comparable years. Use light-to-dark shading for rates, symbols sized by area for totals, distinct patterns for categories and a separate mark for missing data. Flags retain the sole color exception.

| Layer | What to map | Evidence and limits |
| --- | --- | --- |
| Population | People per km² by area or by grid cell | [WorldPop](https://hub.worldpop.org/geodata/listing?id=77) for a modeled grid. Print year and resolution. A national shading shows only the national mean |
| Religion | One small map per affiliation, including unaffiliated share, with the same percentage scale | [Pew country estimates](https://www.pewresearch.org/dataset/dataset-of-global-religious-composition-estimates-for-2010-and-2020/). Keep self-identification, attendance and membership separate |
| Government | Parliamentary, presidential and other institutional arrangements by category. Separate maps for elections and political rights if sourced | [IPU Parline](https://data.ipu.org/compare/?field=political_system). A constitutional form alone cannot measure democratic practice |
| Culture and language | Cultural participation, language use, heritage locations and survey measures on separate maps | [UNESCO culture indicators](https://www.unesco.org/en/articles/unesco-thematic-indicators-culture-2030-agenda). Show overlaps, sample coverage and nonresponse. Avoid assigning one culture to every resident |
| Oil and metals | Separate physical deposits, economic reserves and annual production. Distinguish extraction from refining | [EIA international energy data](https://www.eia.gov/international/data/) and [USGS mineral summaries](https://pubs.usgs.gov/publication/mcs2026). Country totals cannot locate deposits |
| Forests | Forest area, share of land and change over a stated interval | [FAO forest assessments](https://www.fao.org/forest-resources-assessment/data/en). Distinguish mapped tree cover from land classified as forest |
| Soil and farming | Measured soil properties, modeled suitability for a named crop, observed yield and harvested area | [FAO agro-ecological zones](https://www.fao.org/gaez/gaezv4/en/). State climate period, water regime and input assumptions. There is no single fertility score suitable for every crop |

## Acceptance checks

- Resolve every ID, preserve external codes as strings and keep aliases searchable. Reject duplicate observations for the same dimensions and revision. Keep conflicting sources attributable.
- Check time, coverage, units, geography and missing data before comparing values. Recalculate ratios from compatible inputs. Suppress unsupported subtotals and comparisons.
- Check that a profile, table, rank and map agree for the same observation. Updating one input should update every affected view. Let a source revision coexist with a previous edition.
- Compile each selected PDF independently. Verify credits and asset permissions, map legends in grayscale, local links, and a usable printed lookup when companion files are absent.
