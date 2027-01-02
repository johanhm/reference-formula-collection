# How to write a sheet

The current sheets set the visual standard. Keep text and picture together, in black and white, with classic serif type on A4. [Flags may use color](symbols-and-standards.md#flags-and-emblems). The [standalone design proofs](examples/subject.typ) show how the same grid can carry a physical law or a research finding. See the [print notes and evidence](review.md#print-proofs).

Good examples to look at first: `33A` Feedback Control (formulas), `39E` Interfaces & Software Architecture (concepts), `57C` Software, Data & Battery Rules (rules).

## Parts of a sheet

One A4 page with a header, up to eight cards in two columns, and a footer with related sheets. Use the functions in `src/style/page.typ`: `card`, `fig-card`, `wide-card`, `panel`, `sheet` and `standards-table`.

### One subject per card

| Place | Content |
| --- | --- |
| Title | Use the name people search for. Add common names as index entries. |
| Main line | State the relationship, decision rule, finding or claim. Use a sentence for an idea that has no equation. |
| Scope | Put the decisive condition beside the rule. Define symbols, units and direction. Include the exception that changes the choice. |
| Visual | Put labels next to the relevant parts. Match the names and symbols in the text. A table, timeline or annotated passage can carry the idea. |
| Caption | State what changes, what stays fixed, or what distinguishes similar cases. Omit a caption that only repeats a label. |
| Application, history or trivia | Give the reader something memorable. Use a real application, a documented origin or a surprising fact that explains the idea in a line or two. |

Prefer the application. Name the object or setting and explain what the idea lets someone do there. A historical note should say who did what and when. Distinguish an early observation, a publication, an invention and a later formulation. Credit shared or uncertain origins accurately. Keep the source with the claim.

Use the space for reference material. Leave out worked numerical examples, quiz prompts and answer keys. Keep actual reference values, units, dates and scales when they are part of the subject. Verify calculations off the printed page.

For instance, a Pitot tube card can end with *From rivers to aircraft*. Henri Pitot presented his river instrument in 1732. A pitot-static system now measures airspeed. The [source notes](review.md#print-proofs) document both uses.

If the text does not fit, remove optional history first, then use a wide card or split the subject. Preserve the conditions and type size.

## Subjects without formulas

The main line and the picture change, but the card stays the same.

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

- **SI units** Pair each named derived unit with its use, such as a spring scale for the newton or a pressure gauge for the pascal.
- **Number bases** Compare place values and digit sets across binary, octal, decimal and hexadecimal. Connect bit grouping to computing. Give non-integer bases a short note on their limits.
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

- [ ] The [field code](classification.md) and subject list have supporting curriculum evidence. Flag open classifications.
- [ ] Check the course and subject metadata. Mark only indispensable knowledge as required. Keep useful background optional.
- [ ] Give symbols a [home and a compiled entry](symbols-and-standards.md#how-it-works). Check that similar shapes remain distinguishable in black and white.
- [ ] Check the relevant standards and their status with the publishers. Verify that every use reaches the domain list and the single entry for that edition in `TAB02`.
- [ ] For [comparative statistics](world-tables.md#records-and-checks), give the geography, period, denominator, method and source. Mark missing values explicitly.
- [ ] Every topic in the curriculum is covered, or the reason it is missing is written down.
- [ ] Check units, limiting cases and a test calculation off the page.
- [ ] The visual explains the idea, and any application or historical detail has a clear connection and a source.
- [ ] Rules and facts: compared with the source.
- [ ] Figures: created by the script, and they match the numbers in the text.
- [ ] The opening sheet shows where the material is used when required. The term list fits on the last sheet.
- [ ] No term is defined twice in the book.
- [ ] The sheet was compiled, turned into an image and looked at: nothing is cut off, overlapping or too small.
- [ ] `check_catalog.py` and `lint.py` pass.
- [ ] Status is `draft`. Only a reviewer who did not write it may set `reviewed`.
