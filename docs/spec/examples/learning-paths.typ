// "I want to learn X. What do I need to know first?" One path per course, then two overviews.
// page-design/paths.json and the path drawings are made from prerequisites.json.
#import "/src/style/page.typ": page-footer, page-header
#let gray = luma(90)
#let d = json("page-design/paths.json")
#page-header("LEARNING", "What do I need to know first?", "Example", "Made from the course data")
#v(1.6mm)
#for p in d.paths [
  #block(width: 100%, breakable: false, inset: (x: 1.8mm))[
    #grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
      [#text(size: 10.1pt, weight: "bold", "To learn " + p.name) #h(1.2mm) #text(size: 7.1pt, fill: gray, p.code)],
      text(size: 8.3pt)[*#p.before* courses first, in *#p.steps* steps])
    #v(.65mm) #line(length: 100%, stroke: .5pt) #v(1.4mm)
    #image("page-design/path-" + p.code + ".svg", width: 100%)
    #if p.also.len() > 0 { v(.4mm); align(center, text(size: 7.2pt, style: "italic")[Also useful, not required: #p.also.join(", ")]) }
  ]
  #v(3.4mm)
]
#let top = d.most.at(0).n
#grid(columns: (1fr, 1fr), column-gutter: 2mm,
  block(inset: (x: 1.8mm))[
    #text(size: 10.1pt, weight: "bold")[Learn these first] #v(.65mm) #line(length: 100%, stroke: .5pt) #v(1mm)
    #text(size: 8.15pt)[*The courses that most others build on.* The bar shows how many of the #d.total sample courses need it, directly or further back.] #v(2mm)
    #grid(columns: (35mm, 1fr), row-gutter: 1.55mm, align: (right + horizon, left + horizon), column-gutter: 1.6mm,
      ..d.most.map(m => (text(size: 8.15pt, m.name), grid(columns: (auto, auto), column-gutter: 1.2mm, align: horizon, rect(width: 46mm * m.n / top, height: 2.9mm, fill: luma(187), stroke: .6pt), text(size: 8.15pt, weight: "bold", str(m.n))))).flatten())
  ],
  block(inset: (x: 1.8mm))[
    #text(size: 10.1pt, weight: "bold")[Look up a course] #v(.65mm) #line(length: 100%, stroke: .5pt) #v(1mm)
    #text(size: 8.15pt)[*Read across to plan.* "Needs" is the step just before. "In all" counts every course back to the start.] #v(1.2mm)
    #set text(size: 7.8pt)
    #table(columns: (auto, 1fr, auto, auto, auto), stroke: none, inset: (x: .9mm, y: .98mm), align: (left, left, right, right, right), fill: (_, y) => if y > 0 and calc.even(y) { luma(240) },
      table.header(..([Course], [Needs], [In all], [Steps], [Needed by]).map(strong)), table.hline(stroke: .5pt),
      ..d.rows.map(r => ([#r.name #text(size: 6.8pt, fill: gray, r.code)], if r.needs.len() == 0 [–] else [#r.needs.join(", ")], str(r.before), str(r.steps), str(r.by))).flatten())
  ])
#v(1fr)
#page-footer([Sample data for #d.total courses, still a draft. The full book would have one path per course you choose, and the table for all courses.])
