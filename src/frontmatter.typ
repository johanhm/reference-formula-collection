#import "style/page.typ": page-header, page-footer
#let catalog = json("../catalog.json")
#page-header("REFERENCE", "Contents & Coverage", "00", "University mathematics · physics · engineering")
#v(2mm)
#text(size: 10pt)[A print-first lookup book. Draft chapters contain useful starter pages; planned chapters are intentionally not yet in the PDF.]
#v(3mm)
#let part(p) = block(breakable: false, width: 100%, below: 3mm)[
  #text(size: 11pt, weight: "bold")[#p.number. #p.title]
  #v(0.8mm)
  #line(length: 100%, stroke: 0.6pt)
  #v(0.7mm)
  #for ch in p.chapters [
    #grid(columns: (9mm, 1fr, 13mm), align: (left, left, right), column-gutter: 0.8mm,
      text(size: 9.5pt, str(ch.number)), text(size: 10pt, ch.title),
      text(size: 7.8pt, weight: if ch.status == "draft" { "bold" } else { "regular" }, if ch.status == "draft" { "DRAFT" } else if ch.status == "reviewed" { "READY" } else { "PLAN" }))
    #v(2.6mm)
  ]
]
#grid(columns: (1fr, 1fr), gutter: 5mm,
  [#for p in catalog.parts.slice(0,4) { part(p) }],
  [#for p in catalog.parts.slice(4) { part(p) }])
#v(2mm)
#line(length: 100%, stroke: 0.7pt)
#text(size: 9pt, weight: "bold")[Reading conventions]
#v(1mm)
#grid(columns: (1fr,1fr), gutter: 5mm,
 [*Axiom*: an assumed premise within a mathematical system. *Definition*: specifies meaning. *Theorem*: follows by proof. *Identity*: equality valid throughout its stated domain.],
 [*Physical law*: empirically established relation. *Model*: a representation under assumptions. *Approximation*: a relation with stated limitations; not an exact identity.])
#v(3mm)
#text(size: 10pt, weight: "bold")[How to use the reference]
#v(1mm)
Find a chapter by subject or a specific word in the final alphabetical index. A two-part reference such as 04.02 means chapter 04, formula panel 02. Notation and validity conditions accompany the canonical formula; figures illustrate the stated example or model.
#v(1fr)
#page-footer([DRAFT = starter material; READY = reviewed chapter; PLAN = roadmap only.])
