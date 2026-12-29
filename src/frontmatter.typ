#import "style/page.typ": page-header, page-footer
#let catalog = json("../catalog.json")
#let version = read("../VERSION").trim()
#page-header("REFERENCE", "Contents & Coverage", "00", "Mathematics · physics · engineering · software · business · people")
#v(1.5mm)
#text(size: 9.5pt)[Edition #version · A print-first lookup book of #catalog.parts.map(p => p.chapters.len()).sum() chapters. Draft chapters contain substantive reference material; coverage can be expanded over time.]
#v(3.5mm)
#let part(p) = block(breakable: false, width: 100%, below: 4.6mm)[
  #text(size: 11pt, weight: "bold")[#p.number. #p.title]
  #v(1.3mm)
  #line(length: 100%, stroke: 0.6pt)
  #v(1.6mm)
  #for ch in p.chapters [
    #grid(columns: (6.5mm, 1fr, 13mm), align: (left, left, right), column-gutter: 0.6mm,
      text(size: 9.8pt, str(ch.number)), if ch.page_start != none {link((page: ch.page_start,x:0pt,y:0pt),text(size:9.8pt,ch.title))} else {text(size:9.8pt,ch.title)},
      text(size: 7.8pt, weight: if ch.status == "draft" { "bold" } else { "regular" }, if ch.status == "planned" { "PLAN" } else { "p. " + str(ch.page_start) + if ch.status == "draft" { "*" } else { "" } }))
    #v(1.9mm)
  ]
]
#grid(columns: (1fr, 1fr), gutter: 5mm,
  [#for p in catalog.parts.slice(0,5) { part(p) }],
  [#for p in catalog.parts.slice(5) { part(p) }])
#v(1fr)
#line(length: 100%, stroke: 0.7pt)
#v(1.4mm)
#text(size: 9pt, weight: "bold")[Reading conventions]
#v(1.2mm)
#set text(size: 8.8pt)
#grid(columns: (1fr,1fr), gutter: 5mm,
 [*Axiom*: an assumed premise within a mathematical system. *Definition*: specifies meaning. *Theorem*: follows by proof. *Identity*: equality valid throughout its stated domain.],
 [*Physical law*: empirically established relation. *Model*: a representation under assumptions. *Approximation*: a relation with stated limitations; not an exact identity.])
#v(2.4mm)
#text(size: 9pt, weight: "bold")[How to find something]
#v(1.2mm)
Every sheet has a code in its header: 39F is chapter 39, sheet F. "See 39F" and "39F-06" (sixth panel) use this code. The alphabetical index in chapter 63 links each term to its printed page. Drawing symbols are in chapter 61; standards are listed with their full titles in chapter 62.
#v(1mm)
#page-footer([\* = authored draft; PLAN = roadmap only. Click a chapter title to jump to its first page.])
