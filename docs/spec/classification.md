# Field numbers

**University uses the numbers of UNESCO's list of study fields, ISCED-F 2013. We have no domain numbers of our own.** The list has three levels. The broad field is our domain.

| Level | Example | Used for |
| --- | --- | --- |
| Broad field | 07 Engineering, manufacturing and construction | Domain, folder and printed volume |
| Narrow field | 071 Engineering and engineering trades | Splitting a large volume |
| Detailed field | 0716 Motor vehicles, ships and aircraft | Shown under each discipline and used for searching |

UNESCO stops there. It has no numbers for single courses, so a course keeps its own code, such as `AUT09` Tire Mechanics.

[fields.json](fields.json) holds the field of every discipline with the reason. [check_spec.py](check_spec.py) checks that the codes exist, that each discipline is in the right file and that the numbers in the [coverage table](README.md#coverage) are right.

## Three choices

**One home field per discipline.** UNESCO classifies whole study programs by their main subject, so the discipline is the closest match. It also keeps a subject together in one folder. A course that clearly belongs to another field has its own number in `courses` in `fields.json`. There are 228 of them. The number is used for searching and never moves the course.

**Life, work and trade school have names instead of numbers.** With UNESCO numbers, 15 of the 27 everyday subjects land in "10 Services", so cooking sits beside diving and flying. They keep clear headings such as Home and Household. The field is still shown under each discipline.

**Foundations has no number.** Units, notation and scientific method are used by all fields. UNESCO would put scientific method under Arts and humanities, and it does not allow 00 to be used for leftovers.

## Places that may surprise you

These follow UNESCO. Each file in the curriculum starts with a list of subjects you might look for there.

| Subject | Is in | Not in |
| --- | --- | --- |
| Veterinary medicine | 08 Agriculture, forestry, fisheries and veterinary | 09 Health |
| Architecture and urban planning | 07 Engineering, manufacturing and construction | 02 Arts |
| Food science | 07 Engineering, manufacturing and construction | 08 Agriculture |
| Economics | 03 Social sciences | 04 Business |
| Insurance mathematics, forensic science | 05 Natural sciences, mathematics and statistics | 04 Business, 10 Services |
| Sports science, fire protection | 10 Services | 09 Health, 07 Engineering |
| Software engineering | 06 Information and communication technologies | 07 Engineering |

## What is uncertain

37 disciplines have `"sure": false`. The most doubtful:

| Discipline | Home | Problem |
| --- | --- | --- |
| `LGC` Logic | 0223 Philosophy and ethics | UNESCO lists logic there, but half of the courses are mathematics |
| `NTR` Nutrition Science | 0915 Therapy and rehabilitation | UNESCO names it in two places |
| `EPH` Engineering Physics | 0533 Physics | Could be engineering |
| `BME` Biomedical Engineering | 0714 Electronics and automation | Could be 0914 Medical technology |
| `IND`, `SYE`, `PDT`, `EGP` | 0719 Engineering not elsewhere classified | UNESCO has no better place |
| `NHB`, `MKR` | 1015 Travel, tourism and leisure | The courses have no common field |

The choice was made from course titles and topics, not from syllabi. [Check it](placement-rules.md#before-a-discipline-is-written) before a discipline is written. It is our own use of the list, not an official classification.

## Other lists that were compared

| List | Why not |
| --- | --- |
| US CIP 2020 | Finer, and it has cooking and boating. But it is made for US programs and has automotive engineering only as a technician program |
| Swedish SUN 2020 | Built on the same UNESCO list. The last level often separates types of degree instead of subjects |
| Older UNESCO list of science fields | 24 fields of science. Nothing for home, services or hobbies |

Sources: [UNESCO manual](https://www.stat.si/StatWeb/File/DocSysFile/9924/ISCED-F-13.pdf#page=5) and [detailed field descriptions with an alphabetical index](https://www.uis.unesco.org/sites/default/files/medias/fichiers/2025/04/international-standard-classification-of-education-fields-of-education-and-training-2013-detailed-field-descriptions-2015-en.pdf). [Does the plan cover all 80 fields?](field-map.md)

## Building the curriculum below a field

A field number says what a course is about. It says nothing about what to teach or in what order. Compare the course with [two real syllabi](placement-rules.md#before-a-discipline-is-written) first.

**Tire Mechanics** shows how. [KTH SD2222](https://www.kth.se/student/kurser/kurs/SD2222?l=en) supports the brush model and aligning moment. [Chalmers MMF062](https://www.chalmers.se/en/education/your-studies/find-course-and-programme-syllabi/course-syllabus/MMF062/) supports slip, tire forces and use in vehicles. So these subjects belong in `AUT09`. What a reader must know first is stored as [background](prerequisites.md).
