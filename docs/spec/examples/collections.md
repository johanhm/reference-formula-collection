# Compiled design examples

[Proposed PDF tree](../attachments.md) · [Symbol inventory](../symbols-and-standards.md) · [Profiles and comparisons](../world-tables.md) · [Map data](maps.md)

From the repository root, build all nine sample PDFs with [the proof builder](build_proofs.py).

```sh
uv run docs/spec/examples/build_proofs.py
```

Open `docs/spec/examples/compiled/`. The PDFs are local, ignored build products. The project keeps the Typst sources and SVGs. Once the pinned compiler is installed, building the samples requires no network, map downloads or GIS packages.

| Relative file | A4 pages | Contents |
| --- | ---: | --- |
| `Page-design.pdf` | 4 | [How the pages look](page-design.typ): cards today and after, cards without a formula, learning paths, countries. **This one decides the layout** when another sample differs |
| `Library-plan.pdf` | 1 | [Printable trees](library-plan.typ) of subject metadata, shared records and proposed PDF bundles. Dots identify working design samples |
| `Preview.pdf` | 4 | Learning paths, compact dependency statistics, symbols, country profiles. Select flags to move between paired pages |
| `Reference.pdf` | 4 | Two [subject sheets](subject.typ), the symbol finder and [basic statistics](basic-statistics.typ). A design sample separate from the published book |
| `attachments/Countries.pdf` | 2 | [Six profiles and a regional map](atlas.typ). Select any local map to inspect sea boundaries, then follow the return link |
| `attachments/Currencies.pdf` | 1 | [Five currencies](currencies.typ), six places and a comparison of coins |
| `attachments/Learning-paths.pdf` | 3 | [Learning paths](learning-paths.typ) and two pages of statistics grouped by field |
| `Collections.pdf` | 2 | [Symbols and countries](collections.typ) with reciprocal flag links |
| `Subjects.pdf` | 2 | [Mechanics and learning](../review.md#print-proofs) |

The preview combines pages for review only. The collection proof shows 48 entries from `TAB01` and six profiles from `TAB09`. The two formats of [dependency statistics](../prerequisites.md#dependency-statistics) use the same 89 records and nine measures. The full catalog, worldwide directories and release packaging remain planned.

## Symbols

[symbols.typ](symbols.typ) reads the electrical, fluid power and geometric tolerancing drawings from the book's [chapter 61 charts](../../../assets/chapters/61/). It checks the original cell caption before using its geometry. The standards links lead to the publishers' descriptions of [IEC 60617](https://webstore.iec.ch/en/publication/2723), [ISO 1219-1](https://www.iso.org/standard/60184.html) and [ISO 1101](https://www.iso.org/standard/66777.html). These are learning illustrations.

- The [Met Office](https://weather.metoffice.gov.uk/learn-about/weather/atmosphere/weather-fronts) and [US National Weather Service](https://www.weather.gov/crp/weather_education) explain weather map conventions. The proof uses shape and placement for fronts.
- [Open Music Theory on duration](https://openmusictheory.github.io/rhythmicValues.html) and [pitch](https://openmusictheory.github.io/pitches.html) support the music entries. The [Braille Authority of North America](https://www.brailleauthority.org/sites/default/files/2023-09/alphabet.pdf) provides the letter patterns. Uppercase labels name the letters. The diagrams show the basic letter cells without a capitalization indicator.
- The religious symbols illustrate selected uses. See [My Jewish Learning on the Star of David](https://www.myjewishlearning.com/article/star-of-david-hot-topic/) and [Yale on the Dharma wheel](https://chaplain.yale.edu/buddhism).
- See the [Campaign for Nuclear Disarmament](https://cnduk.org/the-symbol/), the [International Centre for Research on Anarchism](https://www.cira.ch/media/bulletins/cira-bull-058.pdf#page=14) and the [Gilbert Baker Foundation](https://gilbertbaker.com/rainbow-flag-color-meanings/) for the history of the campaign symbols and the eight-stripe flag.

## Profiles

The land areas of Norway (mainland) and Sweden come from [Statistics Norway](https://www.ssb.no/en/statbank/table/09280) and [Statistics Sweden](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__MI__MI0802/Areal2025/) for 2025.

[nordic.typ](nordic.typ) holds shared flag designs and joins [population and area observations](population.json) to each place. The [same series](../collection-model.md#one-observation-several-uses) drives the core comparison and the country attachment. Only flags use color. The captions on the symbol sheet give the cross color first, then the background and any edging. Inspect the pages in grayscale as well as color.

| Place | Population, geography, languages and institutions | Flag | Historical milestones |
| --- | --- | --- | --- |
| Denmark | [Nordic Cooperation](https://www.norden.org/en/information/facts-about-denmark) | [Dannebrog](https://www.norden.org/en/information/danish-flag) | [Constitution](https://www.thedanishparliament.dk/democracy/the-constitutional-act) and [the former two chambers](https://www.ft.dk/da/leksikon/Rigsdagen) |
| Faroe Islands | [Nordic Cooperation](https://www.norden.org/en/information/facts-about-faroe-islands) | [Merkið](https://www.norden.org/en/information/faroese-flag) | [Ensign recognition](https://www.government.fo/en/foreign-relations/representations-of-the-faroe-islands-abroad/the-representation-of-the-faroe-islands-in-london/flag-of-the-faroe-islands/) and [home rule](https://www.government.fo/en/foreign-relations/constitutional-status/the-home-rule-act/) |
| Finland | [Nordic Cooperation](https://www.norden.org/en/information/facts-about-finland) | [Finnish flag](https://www.norden.org/en/information/finnish-flag) | [ThisisFINLAND history](https://finland.fi/life-society/main-outlines-of-finnish-history/) |
| Iceland | [Nordic Cooperation](https://www.norden.org/en/information/facts-about-iceland) | [Presidential office on proportions](https://olafur.forseti.is/Fanimerkithjodsongur/Gerdognotkunfanans/) and [Nordic Cooperation on colors](https://www.norden.org/en/information/icelandic-flag) | [Study in Iceland](https://study.iceland.is/practical-guide) |
| Norway | [Nordic Cooperation](https://www.norden.org/en/information/facts-about-norway) | [Norwegian flag](https://www.norden.org/en/information/norwegian-flag) | [Storting timeline](https://www.stortinget.no/no/english/about-the-storting/historical-highlights/milestones-in-norways-democratic-history/) |
| Sweden | [Nordic Cooperation](https://www.norden.org/en/information/facts-about-sweden) | [Swedish flag](https://www.norden.org/en/information/swedish-flag) | [Riksdag history](https://www.riksdagen.se/en/how-the-riksdag-works/the-history-of-the-riksdag/the-instrument-of-government-50-years/) |

Use the [UN M49 list](https://unstats.un.org/unsd/methodology/M49) for statistical area numbers and ISO three-letter codes. Density uses the 2025 population divided by land area before display rounding. Where the profile supplies only total area and inland water, subtract lakes and rivers. Geographic measurements are approximate. Iceland's flag uses the presidential office's proportions of 25 units wide by 18 high because the Nordic summary lists inconsistent dimensions.

The bars use the [Pew Research Center country estimates for 2020](https://www.pewresearch.org/wp-content/uploads/sites/20/2025/06/PR_2025.06.09_global-religious-change_appendix-b.pdf). “Other” is the remainder after subtracting the three displayed shares and includes rounding. The Faroe Islands have no separate row in this comparison. The profile uses a [local account of church membership](https://www.faroeislands.fo/people-society/religion) without assigning a percentage from another measure.

Cinema admissions count tickets, including repeat visits. See [UNIC's 2025 report, pages 16–17](https://unic-cinemas.org/fileadmin/user_upload/Publications/2025/UNIC_Annual_Report_2025.pdf#page=17) and [Nordisk Film & TV Fond for Iceland](https://nordiskfilmogtvfond.com/news/stories/nordic-box-office-numbers-down-in-2024-but-optimism-for-years-ahead). The Faroese entry highlights [Ólavsøka](https://www.faroeislands.fo/the-big-picture/national-symbols/national-day/).

## Airports and currencies

Airport names and codes come from [OurAirports](https://ourairports.com/data/). “Busiest” means passengers in calendar year 2024 within the profile area. The Faroese reference identifies its single airport. The sample uses the following traffic and airport sources.

| Country or territory | Airport | IATA / ICAO | Evidence |
| --- | --- | --- | --- |
| Denmark | Copenhagen | CPH / EKCH | [Copenhagen Airports annual traffic](https://www.cph.dk/en/about-cph/press/news/2025/03/passenger%20and%20profit%20growth%20at%20copenhagen%20airport) |
| Faroe Islands | Vágar | FAE / EKVG | [Faroe Islands airport](https://www.faroeislands.fo/people-society/interconnected/airport/) |
| Finland | Helsinki-Vantaa | HEL / EFHK | [Finavia network figures](https://www.finavia.fi/en/newsroom/2025/statistics-2024-peak-year-lapland-airports-finlands-passenger-numbers-are-growing) |
| Iceland | Keflavík | KEF / BIKF | [Statistics Iceland passenger tables](https://www.statice.is/statistics/business-sectors/tourism/passengers/) |
| Norway | Oslo Gardermoen | OSL / ENGM | [Avinor annual traffic report](https://om.avinor.no/siteassets/om-avinor/finansielle-rapporter/arkiv-engelsk/avinor_q4-rapport-2024_eng_korr04.pdf#page=4) |
| Sweden | Stockholm Arlanda | ARN / ESSA | [Swedavia annual traffic](https://www.swedavia.com/about-swedavia/swedaviasnewsroom/2025/swedavias-traffic-statistics-for-december-and-the-full-year-2024-over-40-new-routes-and-continued-investment-for-a-stronger-arlanda/) |

Check codes and minor-unit digits against [ISO 4217 List One](https://www.six-group.com/dam/download/financial-information/data-center/iso-currrency/lists/list-one.xml) from SIX, snapshot dated 17 September 2026. Each authority on the currency page links to its coin denominations. The [Faroese note series](https://www.nationalbanken.dk/en/what-we-do/notes-and-coins/faroese-banknote-series) illustrates a local issue within a shared currency. The [European Central Bank](https://www.ecb.europa.eu/euro/cash_strategy/issuance/html/index.en.html) describes issuance in the euro area.
