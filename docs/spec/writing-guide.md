# How to write a sheet

The current sheets are the standard. Keep the look: text and picture together on every card, black and white, classic serif type, A4. Do not design a new layout for a new subject.

Good examples to look at first: `33A` Feedback Control (formulas), `39E` Interfaces & Software Architecture (concepts), `57C` Software, Data & Battery Rules (rules).

## Parts of a sheet

One A4 page with a header, up to eight cards in two columns, and a footer with related sheets. Use the functions in `src/style/page.typ`: `card`, `fig-card`, `wide-card`, `panel`, `sheet` and `standards-table`.

Each card has:

1. **Title:** the name people search for.
2. **Main line:** the formula, rule or pattern.
3. **Facts:** two or three short lines. What the symbols mean with units, when it is valid, and one useful rule of thumb.
4. **Picture:** shows the idea itself, not decoration.
5. **Caption:** what to notice in the picture.

If the text does not fit, split the idea into two cards. Do not make the text smaller.

## Subjects without formulas

The main line and the picture change, but the card stays the same.

| Subject | Main line | Picture |
| --- | --- | --- |
| Law | The rule in one sentence, with act and section | Decision path, hierarchy or timeline |
| Medicine | Mechanism or normal range with unit | Anatomy sketch, curve or decision path |
| History | What changed, where and when | Timeline or map |
| Language | Sentence or word pattern | Table of forms, mouth position or script |
| Philosophy | The claim in one sentence | Argument map |
| Social science | Definition or finding with effect size | Chart from real data, or model |
| Business | Key figure or decision rule | Chart, matrix or flow |
| Programming | Short code or signature | Structure or sequence diagram |
| Arts and music | Principle or notation | Drawn example |
| Practical skill | Key number, ratio or rule | Steps in order, or right and wrong side by side |

## Parts of a course

| Part | Where | Rule |
| --- | --- | --- |
| Why and where | First sheet | See below |
| Main cards | All sheets | Basics first, then methods, then limits |
| Common mix-ups | Where needed | Two similar terms side by side, such as accuracy and precision |
| Terms | Last sheet, full width, one card row | At most 20 key terms with one-line definitions |

The term list comes from `course.json`, and so does the full list at the end of each discipline. Do not write the definitions twice.

### Why and where

"Why do I need this?" is a common question once the basics are done. Answer it with a wide card at the start of the course:

- **Question:** what problem does this solve?
- **Used in:** three concrete examples, at least one from ordinary life or work.
- **Needs:** courses to know first.
- **Often misunderstood:** one thing.

It is required for every university course except domain 00. In the other sources it is needed only when the use is not obvious. In a depth C course a normal card is enough. For a single abstract idea, such as eigenvalues, add a short "Used in" line on its own card. If teaching research shows that people often misunderstand the idea, say what they get wrong and cite the study.

## Pictures

- Draw to scale when size matters. When it is impossible, write "not to scale" or use two pictures.
- Label axes, units and example values. Use line type and hatching, not color.
- Charts with real data name the source and year.
- Draw with code. Do not use AI-made pictures for science.
- Use a wide card when the picture carries the idea.

Pictures that are wanted from the start:

- **SI units:** one familiar picture for each of the 22 named derived units, for example about 1 N for the weight of a small apple.
- **Number bases:** the same number in base 2, 8, 10 and 16, plus base e and base π as curiosities with their limits.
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

**Standards:** give the number, title and purpose. Do not copy the content.

## Language

- American English, short sentences, common words.
- SI units. Other units only when the field uses them.
- Explain a technical term the first time, or link to its card.
- The same symbol means the same thing in the whole course.

## Checklist before a course is done

- [ ] Every topic in the curriculum is covered, or the reason it is missing is written down.
- [ ] Formulas: units checked and one example calculated.
- [ ] Rules and facts: compared with the source.
- [ ] Figures: created by the script, and they match the numbers in the text.
- [ ] "Why and where" card and term list are there.
- [ ] No term is defined twice in the book.
- [ ] The sheet was compiled, turned into an image and looked at: nothing is cut off, overlapping or too small.
- [ ] `check_catalog.py` and `lint.py` pass.
- [ ] Status is `draft`. Only a reviewer who did not write it may set `reviewed`.
