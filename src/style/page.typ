#let page-header(part, title, identifier, subtitle) = [
  #grid(columns: (1fr, auto), align: (left, right + bottom),
    [#text(size: 8pt, tracking: 1.2pt, weight: "bold")[REFERENCE FORMULA COLLECTION] #linebreak()
     #text(size: 21pt, weight: "bold", title)],
    [#align(right)[#text(size: 8.3pt, weight: "bold")[#part / #identifier] #linebreak()
    #text(size: 7.8pt, subtitle)]])
  #v(1mm)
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
  #block(width: 100%, height: 12.5mm, inset: 0pt)[#fitted-formula(formula)]
  #block(width: 100%, height: 11.0mm, inset: 0pt)[#set text(size: 8.15pt); #facts]
  #align(center)[#figure]
  #align(center)[#text(size: 7.2pt, style: "italic", caption)]
]
