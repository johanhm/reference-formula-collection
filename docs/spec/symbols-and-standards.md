# Symbols, standards, terms and tables

**The rule:** every symbol, standard, law, constant and term lives in the subject that uses it. Domain 90 is the last chapter. It has no content of its own: the build collects the lists from all subjects and prints them together.

## How it works

Each course can have lists in its `course.json`:

```json
"lists": {
  "symbols": [["check-valve", "Check valve"]],
  "standards": [["ISO 1219-1", "Graphical symbols for fluid power", "hydraulic and pneumatic diagrams"]],
  "laws": [],
  "constants": []
}
```

- The course prints its own list on its sheet. Domain 90 prints the same lists again, sorted by subject or number, with the code of the home sheet beside each entry.
- An entry is written once. If two subjects use it, it lives in the one that develops it, and the other links to it.
- A small edition gets only the lists of the subjects that are in it.
- The check stops if a standard, law or symbol is listed in two courses.
- Not tried yet. Phase 1 must show it with one symbol list and one standards list.

| Code | Page in the last chapter |
| --- | --- |
| `TAB01` Symbols and Signs | All symbols, one block per subject |
| `TAB02` Standards | All standards, sorted by number, with subject |
| `TAB03` Laws and Regulations | Sweden, Nordic countries, EU, world |
| `TAB04` Constants and Units | Constants, conversions, prefixes |
| `TAB05` Mathematical Tables | Identities, transforms, special functions |
| `TAB06` Material and Element Data | Periodic table, materials |
| `TAB07` Abbreviations and Codes | Abbreviations, signal codes, marks |
| `TAB08` Index of Terms | Alphabetical list with only the term and its code. The definitions are [in each subject](structure.md#terms-and-index) |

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

A subject that is not in the table keeps its few symbols and standards in the course that uses them. The build collects those too.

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
