# Standard fields and local courses

**Use ISCED-F 2013 for the public field numbers.** Keep a separate local identifier for each course and subject. The field describes the content. A source describes where a person typically learns it. A prerequisite describes what a reader needs to understand first. They answer different needs.

The [UNESCO manual, sections 3–5](https://www.stat.si/StatWeb/File/DocSysFile/9924/ISCED-F-13.pdf#page=5) classifies programs and related qualifications by main subject matter. It also discusses uses in vocational and informal learning. A field code alone specifies neither a syllabus nor the order of study. The [detailed descriptions and inclusions](https://www.uis.unesco.org/sites/default/files/medias/fichiers/2025/04/international-standard-classification-of-education-fields-of-education-and-training-2013-detailed-field-descriptions-2015-en.pdf) resolve boundary cases. Our use for browsing individual courses is an editorial mapping.

## Audit of the current proposal

- **Breadth.** The [field map](field-map.md) includes all 11 broad and 29 narrow fields. Of 80 named detailed fields, 72 have a named home, seven have a partial match and one is intentionally excluded. This counts editorial matches in a plan, without assessing degree completeness.
- **Numbering.** None of the 12 university folders is an exact number-and-scope match. Even local 00 includes measurement and research methods. Local 11 has no ISCED-F broad counterpart. Local 03 means engineering, whereas ISCED-F 03 covers the social sciences, journalism and information. Simply relabeling these folders would misclassify many courses.
- **Classification.** The current [book catalog](../../catalog.json) has no ISCED-F tags. Before this proposal the plan had a broad placement guide and examples against detailed fields. It had no standard field attached to each course. The [draft crosswalk](isced.json) supplies candidates for review. Generated reference material and the optional appendix are outside the count.

The partial matches concern general studies (0011), literacy and numeracy (0021), generalist teacher training (0113), office administration (0415), adult support and care (0921), domestic services (1011), and hair and beauty services (1012). The scope excludes traditional and complementary medicine (0917).

## Reader navigation

**University → 07 Engineering, manufacturing and construction → Tire Mechanics → Slip angle.** Show the broad field as the domain. The optional finer filters are 071 (engineering and engineering trades) and 0716 (motor vehicles, ships and aircraft). The reader can skip the filters. `AUT09` remains the course identity. Slip angle has its own stable subject key.

This table uses short labels for navigation. The right column is a starting point for finding relevant folders in the [existing plan](README.md#coverage). Numbers on the right are local volume identifiers. The individual code-level matches are in the [80-field map](field-map.md).

| ISCED-F broad field | Narrow filters | Illustrative local routes |
| --- | --- | --- |
| 00 Generic programs and qualifications | 001 general, 002 literacy and numeracy, 003 personal development | 00 foundations, 61 planning |
| 01 Education | 011 education | 05 education and teaching |
| 02 Arts and humanities | 021 arts, 022 humanities, 023 languages | 08 humanities, 09 design and arts |
| 03 Social sciences, journalism and information | 031 social and behavioral science, 032 journalism and information | 05 economics, psychology, journalism, libraries |
| 04 Business, administration and law | 041 business and administration, 042 law | 06 business, 07 law, 40 workplace skills |
| 05 Natural sciences, mathematics and statistics | 051 life sciences, 052 environment, 053 physical sciences, 054 math and statistics | 01 sciences, 02 math, 03 geomatics, 06 actuarial science, 10 environment |
| 06 Information and communication technologies | 061 computing | 02 computer science, 03 software, 61 digital life |
| 07 Engineering, manufacturing and construction | 071 engineering and engineering trades, 072 manufacturing, 073 architecture and construction | 03 engineering, 09 architecture, 10 food processing, 20 trades, 21 vehicle repair |
| 08 Agriculture, forestry, fisheries and veterinary | 081 agriculture, 082 forestry, 083 fisheries, 084 veterinary | 10 agriculture, 04 veterinary |
| 09 Health and welfare | 091 health, 092 welfare | 04 health, 05 social work |
| 10 Services | 101 personal services, 102 sanitation and workplace safety, 103 security, 104 transport | 11 services, 04 sport, 06 tourism, 21 driving, 60 household, 63 leisure |

One field can occur under several sources. An automotive engineering course and vocational vehicle repair can both use 0716. Driver training belongs with transport operations in 1041. A license or the presence of a vehicle does not establish a field.

## How to read the crosswalk

The JSON contains one entry for each of the 198 content disciplines plus 61 course-specific entries. It is a list of **candidate fields to investigate**. It is deliberately conservative about what can be confirmed from a title. In particular a candidate inherited from a discipline can be wrong for an individual course.

1. Resolve a course redirect to the owner. Skip generated lists. Use `course_candidates` when the key is present, even if empty. Otherwise consult `discipline_candidates` using the first three letters.
2. A single candidate suggests where to start reading the field descriptions. Several indicate a boundary to resolve. An empty list means no proposed match. Order carries no preference. Preserve leading zeros as text.
3. Check what students actually spend their time learning. Use the detailed inclusions, exclusions and the manual's rules for mixed programs. Never choose by department name, learner, application or the majority of titles in this book. Do not assign everything in Foundations to 00. Use the standard's residual categories only with a reason. For instance, UNESCO explicitly lists nanotechnology under 0719. Such codes are outside the 80 named fields counted above.
4. Save the selected code, scheme version, rationale, supporting syllabus and review state on the course. Derive narrow and broad parents by prefix. Keep genuinely unmapped material findable via its source, course and index. No local number may be presented as an official extension.

| Course population | ISCED-F level | Single candidate | Multiple | Open | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| University | Broad | 1,273 | 230 | 6 | 1,509 |
| University | Narrow | 1,209 | 294 | 6 | 1,509 |
| University | Detailed | 1,125 | 378 | 6 | 1,509 |
| Trade, Work and Life | Detailed | 120 | 74 | 17 | 211 |
| All sources | Detailed | 1,245 | 452 | 23 | 1,720 |

These are proposed matches, with no independent sign-off. Only 44 university courses have a course-specific entry. The remaining 1,465 inherit their discipline's suggestions. A single candidate still needs verification. The six open university courses, SCI01 through SCI06, concern methods, evidence, critical thinking, writing and ethics. Preserve their shared role across disciplines.

The [80-field map](field-map.md) asks whether the plan has somewhere to look up an idea in each field. The course audit asks which field a whole course might belong to. A general course can contain material from a field without belonging to it.

### Reproduce the audit

Run the [audit script](audit_fields.py) from the repository root. It skips redirects and generated tables. The CSV gives the local group, title, source, basis of the suggestion and candidate codes for each level. Import the code columns as text to preserve leading zeros.

```sh
uv run python docs/spec/audit_fields.py
mkdir -p build/spec-review
uv run python docs/spec/audit_fields.py --csv > build/spec-review/field-candidates.csv
```

### Boundaries worth protecting

| Course or discipline | Candidate | Reason to check |
| --- | --- | --- |
| MAT01 Calculus, STA01 Probability Theory, ACT01 Insurance Mathematics | 0541, 0542, 0542 respectively | Statistics includes probability and actuarial science, even if housed in a business school. |
| CSC18 Programming Language Concepts, COE Computer Engineering | 0613, 0714 | Software and electronic hardware follow different fields. |
| MEC05 Fluid Mechanics, PHY12 Fluid Dynamics | 0715 for the mechanical engineering treatment | PHY12 redirects to MEC05. Keep the physics route to the same material. A separate physics syllabus may warrant 0533. |
| GMT01 Geodesy and Satellite Positioning, ARK01 Architectural Design | 0532, 0731 | Geomatics goes with earth science. Architecture goes with construction. |
| AGR08 Agricultural Economics | 0811 | The [UNESCO alphabetical index](https://www.uis.unesco.org/sites/default/files/medias/fichiers/2025/04/international-standard-classification-of-education-fields-of-education-and-training-2013-detailed-field-descriptions-2015-en.pdf#page=80) places this subject with agriculture. |
| EDU11 Learning How to Learn | 0111 or 0031 | The science of learning and a course on personal study habits can have different aims. |

## Building the curriculum below a field

Use the [two-catalog comparison](placement-rules.md#before-a-discipline-is-written) and an applicable qualification descriptor or professional curriculum. Record the source program and level, course identifier, version, required or optional status, assessed outcome and corresponding subjects. A chapter title from one institution alone cannot establish a universal requirement. For an informal skill, use a recognized competence framework or a documented practical task.

**Tire Mechanics** shows the boundary. [KTH SD2222](https://www.kth.se/student/kurser/kurs/SD2222?l=en) supports the brush model and aligning moment. [Chalmers MMF062](https://www.chalmers.se/en/education/your-studies/find-course-and-programme-syllabi/course-syllabus/MMF062/) supports slip, tire forces and vehicle applications. These are reasons to include subjects in AUT09. Neither syllabus has to use our course title. Use [background metadata](prerequisites.md) to identify the mechanics concepts needed for each outcome. Field codes describe content and carry no learning order.
