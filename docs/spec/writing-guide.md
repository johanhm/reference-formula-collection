# How to write a sheet

The current sheets set the look: text and picture together, black and white, classic serif type on A4. [Flags may use color](symbols-and-standards.md#flags-and-emblems). The size of a card stays the same. What changes is how a card is built, see below. [page-design.typ](examples/page-design.typ) shows eight finished cards, four of them beside today's version.

Good examples to look at first: `33A` Feedback Control (formulas), `39E` Interfaces & Software Architecture (concepts), `57C` Software, Data & Battery Rules (rules).

## Parts of a sheet

One A4 page with a header, up to eight cards in two columns, and a footer with related sheets. Use the functions in `src/style/page.typ`: `card`, `fig-card`, `wide-card`, `panel`, `sheet` and `standards-table`.

### The parts of a card

One card explains one idea.

| Part | What it does | Needed |
| --- | --- | --- |
| Title | The name people search for. Other names go in the index | Always |
| Source | A few gray words beside the title: who and when, the prize, or the law or standard. "Einstein 1905, Nobel Prize 1921" | If it is known and certain |
| Main line | The formula. Without a formula, the idea in one sentence. Never a made-up equation such as "pattern = name for a proven solution" | Always |
| Text | First the idea in bold, in everyday words. Then symbols with units, conditions and limits. At most three lines | Always |
| Picture | Shows the idea. Names and symbols stand next to the thing they name, not in a list beside it. Use the same symbols as the formula | Always |
| Last line | One of the five below, or none | By judgment |

### The last line

Choose **at most one**. Safety always goes first. Otherwise take the one that helps most.

| Kind | Use it when | Example |
| --- | --- | --- |
| **Safety** | Someone can get hurt or something expensive can break. Say what to do. White text on black, so it is found first | Cut the power before you touch the person. |
| **Example** | One everyday case makes the rule clear. In plain words, without numbers | The offer is open until Friday. A yes that arrives on Monday is a new offer. |
| **Used in** | The idea is abstract and the reader wonders what it is for | Natural frequencies, principal stresses, ranking of web pages. |
| **Trivia** | There is something fun to remember that is about the idea itself | Ships have a separate load mark for fresh water, where they lie deeper. |
| Caption | Something in the picture is easy to miss | Same slope for every metal. |

- **Judge each card.** Many cards need no last line. An empty line is better than a forced one.
- **Trivia must be about the idea.** Fun facts about something else lower what people learn, most of all on paper and beside a picture. See the [evidence](review.md#page-design-and-memory).
- **No calculations.** Numbers in an example feel like noise. Use them only on the rare card where the idea cannot be understood without them. Real values, units and limits still belong in the text or the picture.
- **Names and years must be right.** Separate who found it, who explained it and who gave it its name. If it is disputed, leave it out.
- No quiz questions or answer keys. The book is for looking things up.

If the text does not fit, drop the last line first, unless it is about safety. Then use a wide card or split the subject. Never make the text smaller.

## Subjects without formulas

The idea takes the formula's place, in one bold sentence. The rest of the card stays the same.

| Subject | Main line | Picture |
| --- | --- | --- |
| Law | The rule in one sentence, with act and section | Decision path, hierarchy or timeline |
| Medicine | Mechanism or normal range with unit | Anatomy sketch, curve or decision path |
| History | What changed, where and when | Timeline or map |
| Government | Who makes a decision and who can challenge it | [Institutional comparison](society.md#how-people-govern-themselves) or path from proposal to decision |
| Religion and political ideas | A belief, practice or claim held by a named group in a stated period | Source object, contextualized symbol, branch comparison or historical map |
| Language | Sentence or word pattern | Table of forms, mouth position or script |
| Philosophy | The claim in one sentence | Argument map |
| Social science | Definition or finding with population, comparison and limits | Evidence table, chart from real data or model |
| Business | Key figure or decision rule | Chart, matrix or flow |
| Programming | Short code or signature | Structure or sequence diagram |
| Arts and music | Principle or notation | Drawn example |
| Practical skill | Task, first decision and stopping point | Labeled tools, steps or contrasting outcomes |

## Parts of a course

| Part | Where | Rule |
| --- | --- | --- |
| Why and where | First sheet | See below |
| Main cards | All sheets | Basics first, then methods, then limits |
| Common mix-ups | Where needed | Two similar terms side by side, such as accuracy and precision |
| Terms | Last sheet, full width, one card row | At most 20 key terms with one-line definitions |

The term list comes from `course.json`, and so does the full list at the end of each discipline. Do not write the definitions twice.

### Why and where

Open with a useful choice or an application that brings several subjects together. A line under the heading can point to the right method. Use a wide card if readers need a shared diagram. For fluid mechanics, a Venturi meter shows how conservation of mass and energy together explain a flow measurement.

Show the purpose, three applications and one likely confusion across the opening sheet. Include a use in daily life or work. Keep [required and recommended background](prerequisites.md) in the metadata. Reserve the sheet for the subject itself, including the conditions needed to use it correctly. A claim that a misconception is common needs a source.

This orientation is required for university courses outside the local Foundations group 00. Elsewhere include it when the use is unclear. On later sheets a wide row can show a device, process, annotated source or history of a discovery. Reserve space for the terms on the last sheet.

## Pictures

- Draw to scale when size matters. When it is impossible, write "not to scale" or use two pictures.
- Label axes, units, dimensions and necessary parameters. Use line type and hatching. Mark qualitative sketches as schematic.
- Charts with real data name the source and year.
- Draw with code. Do not use AI-made pictures for science.
- Use a wide card when the picture carries the idea.

Pictures that are wanted from the start:

- **SI units:** one small picture for each named unit, showing something you know that has about that size. One newton is the weight of a small apple.
- **Number bases:** the same number in binary, octal, decimal and hexadecimal, with the place values drawn. Base e and base π get a card of their own that shows how they work and why they are rarely used.
- **Solar system:** one figure with sizes to scale and one with distances to scale.
- **Space travel:** the Moon trip with free return, and the Mars transfer with launch window, both with a delta-v budget.

## Programming concepts

- Use one common name and define it without a specific language.
- Show the most common form as the main example.
- Put differences in a footnote table. Example for "interface": Java, C# and Go say `interface`, Swift says `protocol`, Python says `Protocol`, Rust says `trait`.
- Test every code example. State the language version.
- **Ada and SPARK:** SPARK can prove that code has no run-time errors such as overflow, division by zero or an index out of range. State the limits: the proof depends on correct assumptions, and it does not cover faults in hardware or the compiler. The example must pass `gnatprove`, and the result is shown on the sheet.

## Facts and sources

- Use established knowledge: textbooks, standards, laws, official statistics and systematic reviews.
- Each course has at least two sources, and at least one is a textbook, standard or primary source.
- Say what kind of statement it is: definition, theorem, law of nature, model, finding, rule or advice.
- When experts disagree, show the main views and the evidence.
- Do not copy text or figures from protected works.
- No instructions for making weapons, explosives or illegal drugs, or for breaking into systems.

**Law:** cite the act and section from the official source. Write Swedish terms in brackets after the English word, for example "tort damages (skadestånd)". Print "Checked" and the date in the footer.

**Medicine:** use current guidelines and print the date. The sheet explains. It does not tell a patient what to do.

**Practical skills:** show tools, steps and the typical mistake. Say clearly where doing it yourself stops. Swedish rules decide what you may do with electricity, water in wet rooms, building permits and traffic, so check the authority's own page and print the date. Advice on health, training and emotions follows public health guidance or systematic reviews.

**Standards.** Cite the designation, edition, title and local purpose. Record each [use of a standard](symbols-and-standards.md#standards-in-every-domain) for the domain chapter list and the combined register. Do not copy the content.

## Language

- American English, short sentences, common words.
- SI units. Other units only when the field uses them.
- Explain a technical term the first time, or link to its card.
- The same symbol means the same thing in the whole course.

## Checklist before a course is done

- [ ] The subject list is compared with two real syllabi. The [field](classification.md) is right, or the doubt is written down.
- [ ] Check the course and subject metadata. Mark only indispensable knowledge as required. Keep useful background optional.
- [ ] Give symbols a [home and a compiled entry](symbols-and-standards.md#how-it-works). Check that similar shapes remain distinguishable in black and white.
- [ ] Check the relevant standards and their status with the publishers. Verify that every use reaches the domain list and the single entry for that edition in `TAB02`.
- [ ] For [comparative statistics](world-tables.md#records-and-checks), give the geography, period, denominator, method and source. Mark missing values explicitly.
- [ ] Every topic in the curriculum is covered, or the reason it is missing is written down.
- [ ] Check units, limiting cases and a test calculation off the page.
- [ ] The picture explains the idea on its own. The labels stand in the picture.
- [ ] The last line was chosen by judgment, and safety is there when someone can get hurt. Names and years have a source.
- [ ] Rules and facts: compared with the source.
- [ ] Pictures: drawn by [readable code](structure.md#picture-code) with names that say what they show, and they match the numbers in the text.
- [ ] The opening sheet shows where the material is used when required. The term list fits on the last sheet.
- [ ] No term is defined twice in the book.
- [ ] The sheet was compiled, turned into an image and looked at: nothing is cut off, overlapping or too small.
- [ ] `check_catalog.py` and `lint.py` pass.
- [ ] Status is `draft`. Only a reviewer who did not write it may set `reviewed`.
