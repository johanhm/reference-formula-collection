# Symbols, standards, terms and tables

Each symbol, standard, law, constant and term has one home in the subject that explains it. Local group 90 collects the records from all subjects for the final chapter and [separate attachments](attachments.md). The [optional appendix](prerequisites.md#optional-appendix) is independent of these lists.

## How it works

Each course can have lists in its `course.json`. This proposed record illustrates a schematic symbol.

```json
{
  "lists": {
    "symbols": [
      {
        "id": "fluid-check-valve",
        "subject": "check-valve",
        "name": "Check valve",
        "aliases": ["Non-return valve"],
        "family": "Fluid power",
        "meaning": "Permits flow in one direction and blocks reverse flow.",
        "figure": "check-valve.svg",
        "source": "iso-1219-1-2012"
      }
    ],
    "standards": [
      {
        "id": "iso-1219-1-2012",
        "designation": "ISO 1219-1:2012",
        "title": "Fluid power systems and components — Graphical symbols and circuit diagrams — Part 1: Graphical symbols for conventional use and data-processing applications",
        "source": "https://www.iso.org/standard/60184.html"
      }
    ],
    "standard_uses": [
      {
        "id": "iso-1219-1-2012",
        "subject": "check-valve",
        "purpose": "Read the valve symbol in a hydraulic circuit."
      }
    ],
    "laws": [],
    "constants": []
  }
}
```

- Teach the symbol in context. For instance, `MEC19` shows the check valve in a working circuit and identifies the allowed direction of flow. The compiled entry uses the same vector drawing, a short meaning and a linked page number. A second course references the symbol ID.
- Print **one continuous collection** in `TAB01` for the whole edition. Group by domain and subject, with flags and emblems together in labeled sections. Repeat section headings. Let readers find a symbol by name, alias or visible feature such as a crescent, wheel, diagonal band or forked end. Link look-alikes to one another.
- Give each distinct meaning a stable key. The same shape can have several meanings. A meaning can have several dated or regional variants. Reuse shared artwork where appropriate. Reject duplicate owners of a key, missing sources and broken references.
- Keep detailed inventories in the owning course's records. Print the useful local legend next to the diagram or discussion. The full collection includes all the records, even those summarized locally. Link to the actual home sheet. A smaller edition includes its selected subjects and labels its coverage.
- Phase 1 should test a circuit symbol, a flag with variants, a shape with two meanings and a standards list. Check the home pages and compiled entries in grayscale. The collection has yet to be implemented.

| Code | Contents and location |
| --- | --- |
| `TAB01` Symbols and Signs | All subject legends, flags, emblems and a visual finder |
| `TAB02` Standards | [One register](#standards-in-every-domain) with every relevant standard, its uses, domains and linked pages |
| `TAB03` Laws and Regulations | Sweden, Nordic countries, EU, world |
| `TAB04` Constants and Units | Constants, conversions, prefixes |
| `TAB05` Mathematical Tables | Identities, transforms, special functions |
| `TAB06` Material and Element Data | Periodic table, materials |
| `TAB07` Abbreviations and Codes | Abbreviations, signal codes, geographic, currency, language and script codes. See also the [currency directory](world-tables.md#currency-directory) |
| `TAB09` Countries and Territories | Separate `Countries.pdf` with [profiles](world-tables.md#country-and-territory-profiles), flags, airports and land and maritime maps |
| `TAB10` Comparative Statistics | [Basic statistics](world-tables.md#comparisons-for-tab10) in the book with extended series in a proposed companion PDF |
| `TAB08` Index of Terms | Alphabetical list with linked subject pages. The definitions are [in each subject](structure.md#terms-and-index) |

## Standards in every domain

**Every domain chapter ends with a compact list of relevant standards.** This applies across University, Trade school, Work and Life. The full edition also has one consolidated register in `TAB02`. A reader can start with a task, a domain or a standard number.

| Where | What the reader sees |
| --- | --- |
| Subject and course | Identify the standard beside the diagram, method or practice it governs. Explain what it helps the reader interpret, specify or check. Keep the local list with the subject. |
| End of each domain chapter | Gather every standard cited by its courses, including those owned elsewhere. Group by application. Give the designation and edition, title, purpose here and linked page numbers for the relevant subjects. Merge repeated citations and list all uses. |
| End of the book · `TAB02` | One alphabetical register by issuing body, then natural number, part and edition. Each row gives the full designation, title, short purpose, all relevant domains and linked subject pages. Preserve joint designations such as ISO/IEC/IEEE. |

**Record once, reference anywhere.** Keep one owner for each distinct publication and edition. Any course can add a `standard_uses` entry naming the same ID, the local subject and its application. A national adoption or a translation can have a different identifier. Record the relationship explicitly. Keep amendments, replacements and older editions identifiable. Give the publisher's source, status, date checked and jurisdiction where applicable. Mark the status unverified while in draft. Treat laws, voluntary standards and professional guidance separately.

**Relevance check.** Review each domain against the bodies active in its subjects. Include ISO, IEC, IEEE, regional and national bodies such as CEN and SIS, and specialist organizations where relevant. Include a document when it defines a convention, test, interface, terminology or practice used in that chapter. If a reviewed chapter has no applicable formal standard, record the scope and finding and give a short note at the chapter end. Leave an unassessed list marked as pending in planning. Never fill space with unrelated standards or empty pages.

### Starting points for the eleven broad fields

These examples guide the search for standards. The field identifies where a reader might use a document. Each standard retains its own publisher's identifier. Verify editions, status and applicability when writing the subject.

| ISCED-F domain | Example to check | Reader's use |
| --- | --- | --- |
| 00 Generic programs and qualifications | [ISO 690](https://www.iso.org/standard/72642.html) | Identify a source in a bibliography |
| 01 Education | [ISO 21001](https://www.iso.org/standard/21001) | Review how an educational organization manages its services |
| 02 Arts and humanities | [ISO 639](https://www.iso.org/standard/74575.html) | Identify a language independently of a country |
| 03 Social sciences, journalism and information | [ISO 2789](https://www.iso.org/standard/78525.html) | Compare library statistics under consistent definitions |
| 04 Business, administration and law | [ISO 9001](https://www.iso.org/standard/9001) | Identify quality management requirements for a process |
| 05 Natural sciences, mathematics and statistics | [ISO 80000-1](https://www.iso.org/standard/76921.html) | Interpret physical quantities and units |
| 06 Information and communication technologies | [IEEE 754](https://standards.ieee.org/ieee/754/6210/) | Interpret floating-point formats and rounding |
| 07 Engineering, manufacturing and construction | [ISO 1219-1](https://www.iso.org/standard/60184.html) | Read hydraulic and pneumatic symbols |
| 08 Agriculture, forestry, fisheries and veterinary | [ISO 22005](https://www.iso.org/standard/36297.html) | Trace feed or food through a supply chain |
| 09 Health and welfare | [ISO 15223-1](https://www.iso.org/standard/77326.html) | Read a symbol on a medical device label |
| 10 Services | [ISO 7010](https://www.iso.org/standard/72424.html) | Identify a registered safety sign |

**Build check.** For a given edition, the set of IDs in `TAB02` must equal the union of the domain lists. Resolve definitions against the full catalog, even when the owner is outside the selection. Link only to included pages. Test IEEE 754 in both numerical analysis and computing. It should appear in both domain lists and once in the register for the same edition. A computing-only volume should still resolve its title and local use.

## What the book has today

- **Symbols:** about 340 drawings on five sheets: electrical, logic and software, mechanical, fluid power, process and safety. Mathematical symbols have seven more sheets.
- **Standards and laws:** 261 entries, of which 38 are laws. Strong for electrical, vehicles, machines, safety, software and quality.
- **Missing or almost missing:** buildings, medical devices, aerospace, railway, ships, aircraft, telecom, food, maps, weather, music, military and the environment.

## Where each list lives

The numbers in the last column come from general knowledge. The writer checks number, title and edition before use.

| Subject | Course | Today | To add |
| --- | --- | --- | --- |
| Mathematics | `NUM03` Mathematical Symbols | `01C`, `03A` to `03F` | Set and logic marks used in proofs |
| Electrical | `ELE26` Electrical Symbols and Standards | `61A`, `62B` | Installation plans, more EN and SS |
| Home installation | `ELI05` Installation Symbols and Rules | Missing | SS 436 40 00 |
| Mechanical drawing | `MEC31` Drawing Symbols and Mechanical Standards | `61C`, `62A` | More materials and fasteners |
| Hydraulics and pneumatics | `MEC19` Fluid Power | `61D` | Electrohydraulic parts |
| Software | `SWE20` Software Diagrams and Standards | `61B`, `62C` | C4, entity diagrams, BPMN |
| Control and automation | `MTX16` Control and Automation Symbols | One card in `61B` | IEC 60848, ladder diagrams |
| Process plants | `CEN16` Process Symbols and Standards | `61E` | More equipment |
| Safety | `OHS08` Safety Signs and Standards | `62D`, one card in `61E` | Full set of common ISO 7010 signs |
| Vehicles | `AUT27` Vehicle Symbols and Standards | One table in `62B` | ISO 2575 warning lamps |
| Quality and management | `IND16` Quality and Management Standards | Two tables in `62C` | ISO 50001 |
| Security | `CYB10` Security Standards and Frameworks | A few in `62C` | ISO/IEC 15408, NIST framework |
| Materials | `MTR23` Material Data and Standards | A few in `62A` | EN 10027, EN 573, ISO 1043 |
| Buildings | `ARK09` Building Drawing Symbols | Missing | ISO 7519 |
| Structures | `CIV15` Structural Design Codes, `CIV21` Construction Drawings and Marks | One Eurocode | EN 1990 to EN 1999, ISO 3766 |
| Building services | `BSE05` Building Services Symbols and Standards | Missing | ISO 14617 |
| Fire | `FPE05` Fire Plans, Signs and Standards | Little | EN 2, EN 54, ISO 23601 |
| Railway | `RWY04` Railway Signals and Standards | Missing | EN 50126 family, Swedish signals |
| Aerospace | `AER19` Aerospace Standards | One standard | EN 9100, DO-178C, ECSS |
| Aircraft operation | `AVI08` Aviation Charts, Signs and Codes | Missing | ICAO Annex 4 and 14, weather codes |
| Ships and boats | `NAU07` Nautical Symbols and Signals | Missing | Chart INT 1, collision rules, buoys |
| Radio and telecom | `TEL12` Radio Bands, Symbols and Standards | Little | ITU bands, IEEE 802.11, 3GPP |
| Medical devices | `BME12` Medical Device Symbols and Standards | One law | ISO 15223-1, IEC 60601-1, ISO 14971, ISO 13485 |
| Food | `FSC08` Food Labels and Standards | Missing | ISO 22000, Codex |
| Environment | `ENV10` Environmental Labels and Standards | One standard | ISO 14040, ecolabels |
| Packages and trade | `LGS07` Handling Marks and Trade Terms | Incoterms, barcodes | ISO 780 |
| Chemistry | `CHE22` Chemical Notation and Laboratory Symbols | Hazard classes | Glassware, structural formulas |
| Biology | `BIO26` Biological Diagrams and Names | Missing | Pedigrees, evolutionary trees |
| Maps | `GEO04` Cartography | Missing | Swedish map symbols |
| Geology | `EAR19` Geological Map Symbols | Missing | ISO 710 |
| Weather | `ATM11` Weather Map Symbols | Missing | WMO symbols |
| Military | `MIL15` Military Symbols and Ranks | Missing | NATO APP-6, ranks |
| Music | `MUS13` Music Notation and Symbols | Missing | Full basic notation |
| Language | `LNG16` Phonetic Alphabet and Notation | Missing | International Phonetic Alphabet |
| Text and print | `GID17` Proofreading Marks and Paper Sizes | Missing | ISO 216, ISO 5776 |
| Laws | The law courses, `LSE`, `LNO`, `LEU` and `LIN` | `62E`: 36 EU and UN entries, 2 from the United States | Swedish and Nordic laws. None are listed today |
| Traffic | `DRV01` Traffic Rules and Signs | Missing | Swedish road signs |
| Laundry | `CLO01` Laundry and Stains | Missing | ISO 3758 |

A subject outside the table still owns its symbols and standards. The build collects those too.

## Flags and emblems

**Coverage target.** Account for every current national and territorial flag in the [country roster](world-tables.md#country-and-territory-profiles). For each place record a distinct flag, a shared flag, no separate official flag, or an unresolved assignment. Keep unresolved entries visible in the coverage report. Do not invent a design for a missing flag.

Extend coverage to every documented item in each named collection below. Give the source roster or catalog, version, date, entries covered, unresolved cases and exclusions. Historical flags, local variants, religions and movements are open-ended. Report completeness against a defined source and period.

| Collection | Home and scope |
| --- | --- |
| Countries and territories | `HGE07` owns the current designs, civil and state variants, naval ensigns and use dates. `HGE05` explains territory and status. `TAB09` reuses the appropriate thumbnail. |
| Regional and historical | `CUH03` covers regions, provinces and municipalities. `HIS20` covers predecessor states, dynastic banners, former designs, seals, coats of arms, and the vocabulary of heraldry and flag design. |
| Peoples and organizations | `CUH05` covers Indigenous peoples across borders. `POL03` covers international organizations. `SOC11` covers community, labor, civil rights and protest flags. |
| Signal flags | `NAU07` owns maritime signal flags and pennants. `DIV02` explains diving signals in context. `CUL04` covers racing and other sports flags. Keep the system and jurisdiction with the meaning. |
| Religious symbols | `REL02` owns the comparative guide. Link the specific community and period in `REL05`–`REL09`. Include variants of crosses, menorahs, the Star of David, crescents, the Dharma wheel, Om, the Khanda and other attested symbols. Track objects, gestures and traditions without an agreed emblem. |
| Political ideas and movements | `POL09` covers ideological emblems. `SOC11` owns movement-specific uses. Index motifs such as roses, raised fists, the circled A, hammer and sickle and peace signs by documented user, period and meaning. `IFL01` and `HIS25` provide historical context for propaganda and persecution. |

**Identification.** Record the name, alternate names, user or community, place, period, meaning, use, variants, source, permission to reproduce and links to similar designs. Distinguish an official emblem from common or attributed use. Do not infer a person's religion or politics from a shape alone. For contested or appropriated designs, keep the original and later uses separate. For excluded depictions use a text-only historical entry with a source and no illustration in either location. The [US Holocaust Memorial Museum's history of appropriation](https://encyclopedia.ushmm.org/content/en/article/history-of-the-swastika) illustrates why the distinction matters.

**Printing flags.** Flags may use color throughout the book. Use documented proportions, orientation and colors. Show both sides when they differ. Mark the edge nearest the pole (the hoist) and give distinguishing colors in words so a grayscale copy stays usable. Use a larger inset for fine details. Test similar designs at actual A4 size. Store approval, effective date and first use separately where known. For instance, [Canada's flag history](https://www.canada.ca/en/canadian-heritage/services/flag-canada-description.html) distinguishes approval in 1964 from proclamation and first raising in 1965.

**Test the visual finder.** A reader looking under trees should find the sycamore associated with the [Oromo Gada system](society.md#cases-to-remember) and reach `ANT05` to see how leadership rotates. A reader looking up a valve by its outline should reach the same `MEC19` legend as someone searching for “non-return valve.”

## Symbol coverage across the curriculum

The original ownership table above has 38 rows mixing symbols, standards and laws. Seven groups had no specific course code in that table. Law had a general entry, and the later migration notes mentioned product labels at work. Health, society, personal life, outdoor skills and hobbies had no dedicated row. Some courses already included signs that were missing from the collection.

The additions and cross-references below cover all 19 teaching volume groups. These are local folder numbers. Use the reviewed [ISCED-F fields](classification.md) in the reader's view.

| Local group | Gap or missed connection | Proposed home and contents |
| --- | --- | --- |
| 00 Foundations | Measurement and evidence | `QTY01` unit and prefix symbols, `QTY04` uncertainty notation, `SCI04` argument maps. Link to values in `TAB04`. |
| 01 Natural sciences | Symbols outside the laboratory | `AST06` sky charts, `AST07` planetary signs, `PHY14` optical paths, `PHY10` particle labels, `BIO26` pedigrees and tree legends |
| 02 Formal sciences | Logic and reading data | `LGC01` connectives, `LGC02` quantifiers, `STA09` plot marks and conventions, `STA19` missing, suppressed and provisional values |
| 03 Engineering | Details easily lost in broad drawing lists | `MEC12` datum and tolerance frames, `GMT02` survey marks, `CEN16` instrument tags, `BSE05` building services. Link equivalent marks used in trades. |
| 04 Medicine and health | Clinical charts beyond device labels | `DEN01` tooth notation by system, `RMP04` image orientation and side markers, `NUR02` chart legends |
| 05 Society and education | Flags, political emblems and accessible learning | [Flag and emblem collections](#flags-and-emblems), `TEA06` communication boards, `HGE04` thematic map legends |
| 06 Business | Currency, workflow and scheduling | `FIN16` links to currency signs in `ECO04`, `PRM01` covers milestones and dependencies, `INF01` links to the process notation in `SWE20` |
| 07 Law | Citation and humanitarian signs | `LGM01` section and paragraph marks, `LIN03` protective emblems in historical and legal context. Keep standards and laws in their respective lists. |
| 08 Humanities | Writing, artifacts, belief and identity | `LNG11` scripts and Braille, `ARC04` excavation plans, `HIS20` heraldry and seals, `REL02` religious symbols |
| 09 Arts and design | Public signs and creative notation | `GID07` wayfinding and accessibility, `GID03` interface icons, `FTD02` pattern markings, `PER03` movement notation, `FAR04` iconography |
| 10 Agriculture and environment | Field maps and production labels | `AGR02` soil profiles, `FOR03` forestry maps, `FSC08` origin and certification marks linked to `ENV10` |
| 11 Services and safety | Operational signs and flags | `EMG02` emergency map legends, `NAU07` signal flags, `AVI08` ground signals, `OHS07` transport labels distinct from `CHE22` lab pictograms |
| 20 Building trades | Reading plans on site | `PLB01` links pipe and fitting marks to `BSE05`, `WSK03` links welding callouts to `MEC31`, `ELI05` links circuit symbols to `ELE26` |
| 21 Driving and vehicles | Road surface and dashboard | `DRV01` road markings and signal indications, with vehicle indicators linked to `AUT27` |
| 40 Work | Product identification and approval | `PDT01` barcodes and revision marks, `PDT04` conformity marks and `PDT03` links to safety legends |
| 60 Home | Controls, recycling and patterns | `HOM05` appliance controls, `HOM06` local sorting linked to `ENV10` and `MTR23`, `CLO02` sewing references, `CLO05` knit and crochet charts |
| 61 Personal and social life | Games and daily digital use | `CUL04` chess notation, card suits, sports signals and flags, `DIG02` file and sync states linked to `GID03` |
| 62 Outdoors and safety | Outdoor navigation | `OUT02` trail blazes and route markers, with map and weather legends linked to `GEO04` and `ATM11` |
| 63 Hobbies | Flags, radio and recreation | `HAM01` Morse and Q codes, `MTS02` local piste markings, `BOT02` and `DIV02` links to maritime flags, `FLY05` spelling alphabet linked to aviation codes |

## Sheets that must be split

Phase 1 moves whole sheets. These hold cards for several subjects, so their cards move one step later:

| Card | Content | New home |
| --- | --- | --- |
| `61B-01` | Logic elements | `ELE26` Electrical Symbols and Standards |
| `61B-02` | Control block diagrams | `MTX16` Control and Automation Symbols |
| `61E-05` | Safety signs and marks | `OHS08` Safety Signs and Standards |
| `62A-01` | Units, symbols and documents | Row by row: units to `QTY01` SI Units, the rest to the subject that uses it |
| `62B-02` | Vehicles | `AUT27` Vehicle Symbols and Standards |
| `62C-02` | Quality, measurement and statistics | `IND16` Quality and Management Standards |
| `62C-03` | Management, business and people | Row by row, most to `IND16` Quality and Management Standards |
| `62D-03` | Dangerous goods and chemicals | `OHS07` Dangerous Goods |
| `62D-04` | Part numbers, codes and labels | `PDT01` Part Numbers and Labels |
| `62E-02` | EU materials and environment | `LEU13` EU Chemicals and Materials Law |
| `62E-03` | EU work, software, data and trade | Row by row, each to its law course |
| `62E-04` | EU and UN vehicle rules | `LEU19` EU Transport and Vehicle Law |
| `62E-05` | United States | `LIN19` Major Legal Systems |
