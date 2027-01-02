#let page-header(part, title, identifier, subtitle) = [
  #grid(columns: (1fr, auto), align: (left, right + bottom),
    [#text(size: 8pt, tracking: 1.2pt, weight: "bold")[REFERENCE FORMULA COLLECTION] #linebreak()
     #text(size: 21pt, weight: "bold", title)],
    [#align(right)[#text(size: 8.3pt, weight: "bold")[#part / #identifier] #linebreak()
    #text(size: 7.8pt, subtitle)]])
  #v(1.7mm)
  #line(length: 100%, stroke: 1.05pt + black)
  #v(0.4mm)
]
#let page-footer(note) = [
  #v(0.6mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(1mm)
  #grid(columns: (1fr, auto), align: (left,right),
    text(size: 7.2pt, note),
    context text(size: 7.2pt, weight: "bold")[#counter(page).display("1")])
]
#let page-style(body) = {
  set page(paper: "a4", margin: (x: 8mm, top: 8mm, bottom: 8mm), numbering: none)
  set text(font: "Libertinus Serif", size: 9pt, fill: black)
  set par(leading: 0.3em, spacing: 0pt)
  body
}

// Fit display mathematics to the column without truncating fractions or
// relying on automatic line wrapping. Keep the approved 12 pt size normally.
#let fitted-formula(formula) = layout(size => {
  let nominal = text(size: 12pt, formula)
  let natural = measure(nominal)
  let ratio = calc.min(1.0, size.width / calc.max(natural.width, 1pt))
  align(center + horizon, text(size: 12pt * ratio, formula))
})

#let gray-rule = luma(125)
#let card(n, title, formula, facts, figure, caption) = block(width: 100%, height: 65.8mm, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 0mm))[
  #grid(columns: (1fr, auto), align: (left, right),
    text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: luma(90), n))
  #v(0.65mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(0.8mm)
  #block(width: 100%, height: 12.5mm, inset: 0pt, align(horizon, fitted-formula(formula)))
  #block(width: 100%, height: 11.0mm, inset: 0pt)[#set text(size: 8.15pt); #facts]
  #align(center)[#figure]
  #align(center)[#text(size: 7.2pt, style: "italic", caption)]
]

// A card names its picture: "functions/linear-function" is
// /assets/figures/functions/linear-function.svg. Chapters without picture names
// still use /assets/chapters/NN/<card id>.svg, where NN is the chapter number.
#let picture-file(id, picture) = if picture == none {
  "/assets/chapters/" + id.slice(0, 2) + "/" + id + ".svg"
} else {
  "/assets/figures/" + picture + ".svg"
}
#let card-figure(id, height, picture: none) = image(picture-file(id, picture), width: 100%, height: height, fit: "contain")

// Standard half-width card with a picture.
#let fig-card(id, title, formula, facts, caption, picture: none) = card(id, title, formula, facts, card-figure(id, 33.6mm, picture: picture), caption)

// Full-width card for a visual that carries the idea. It spans both columns and
// one or two card rows, so it can replace two or four standard cards on a sheet.
#let wide-card(id, title, formula, facts, caption, picture: none, rows: 1, head: 14mm) = grid.cell(colspan: 2, block(width: 100%, height: 65.8mm * rows, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 0mm))[
  #grid(columns: (1fr, auto), align: (left, right),
    text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: luma(90), id))
  #v(0.65mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(0.8mm)
  #block(width: 100%, height: head, inset: 0pt, grid(columns: (1fr, 1.1fr), column-gutter: 5mm, rows: 100%,
    align(horizon, fitted-formula(formula)),
    align(horizon + left)[#set text(size: 8.15pt); #facts]))
  #align(center, card-figure(id, 65.8mm * rows - head - 12.6mm, picture: picture))
  #v(0.5mm)
  #align(center, text(size: 7.2pt, style: "italic", caption))
])

// Full-width panel for a table or symbol chart: title, one note, then the figure.
#let panel(id, title, note, picture: none) = grid.cell(colspan: 2, block(width: 100%, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 1.6mm))[
  #grid(columns: (1fr, auto), align: (left, right),
    text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: luma(90), id))
  #v(0.65mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(0.6mm)
  #text(size: 7.6pt, note)
  #v(1mm)
  #image(picture-file(id, picture), width: 100%)
])

// Two-column sheet of standard and wide cards.
#let sheet(..cards) = grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm, ..cards)

// Table of standards: number, full official title and what it is used for.
#let standards-table(id, title, rows) = block(width: 100%, above: 2.6mm, below: 0mm, {
  set block(spacing: 0mm)
  grid(columns: (1fr, auto), align: (left + bottom, right + bottom), text(size: 9.8pt, weight: "bold", title), text(size: 7.1pt, fill: luma(90), id))
  v(1mm)
  line(length: 100%, stroke: .5pt)
  v(.6mm)
  set text(size: 7.4pt)
  set par(leading: .36em, justify: false)
  table(columns: (34mm, 1fr, 47mm), inset: (x: .8mm, y: .86mm), stroke: none, fill: (_, y) => if calc.odd(y) { luma(240) },
    ..rows.map(r => (strong(r.at(0)), r.at(1), emph(r.at(2)))).flatten())
})
