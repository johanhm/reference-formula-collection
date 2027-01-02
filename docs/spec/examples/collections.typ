// Entry point for the four-page overview, paired proofs and separate PDF samples.
#import "/src/style/page.typ": page-style, page-header, page-footer
#import "nordic.typ": countries, flag
#import "symbols.typ": panels
#show: page-style
#set text(lang: "en")
#let proof = sys.inputs.at("proof", default: "paired")
#set document(title: (
  paired: "Symbols and signs · Nordic country profiles",
  preview: "Specification preview · Connections, statistics, symbols and countries",
  reference: "Reference · Four sample sheets",
  countries: "Countries and territories · Nordic selection",
).at(proof))
#let ink = .55pt + black
#let caption(body) = text(size: 8pt, style: "italic", body)
#let heading(title, owner) = [
  #grid(columns: (1fr, auto), align: bottom,
    text(size: 11pt, weight: "bold", title), text(size: 7.8pt, fill: luma(65), owner))
  #v(.95mm)
  #line(length: 100%, stroke: ink)
]
#let panel(p) = block(width: 100%, breakable: false)[
  #heading(p.title, p.home)
  #v(1.7mm)
  #grid(columns: (1fr, 1fr, 1fr), row-gutter: 1.4mm, align: center,
    ..p.items.map(((art, name, hint)) => block(width: 100%, height: 20mm)[
      #block(width: 100%, height: 11.35mm, align(center + horizon, art))
      #text(size: 9.1pt, weight: "bold", name)
      #v(.8mm)
      #caption(hint)
    ]))
  #v(1.45mm)
  #align(center, text(size: 8.15pt, p.note))
]
#if proof == "preview" [#include "prerequisites.typ"; #pagebreak()]
#if proof == "reference" [#include "subject.typ"; #pagebreak()]
#let paired = proof in ("preview", "paired")
#if proof != "countries" [
#page-header("COMPILED TABLES", "Symbols and signs", "TAB01",
  [Visual finder · Selected subjects])
#v(2.2mm)
#heading("Flags  ·  The Nordic cross", [HGE07  /  #if paired [#link(<profiles>)[Country profiles → *p. #context counter(page).at(<profiles>).first()*]] else [Countries.pdf]])
#v(2.2mm)
#grid(columns: (1fr,) * 6, align: center,
  ..countries.map(c => [
    #block(width: 100%)[#if paired {link(label("country-"+c.code), flag(c, 15.7mm))} else {flag(c, 15.7mm)}]#label("flag-"+c.code)
    #v(1.4mm)
    #text(size: 10pt, weight: "bold", c.name) #h(.8mm) #text(size: 7.5pt, c.code)
    #v(.75mm)
    #caption(c.colors)
  ]))
#v(6mm)
#for row in panels.chunks(2) [
  #grid(columns: (1fr, 1fr), column-gutter: 5.2mm, ..row.map(panel))
  #v(1fr)
]
#line(length: 100%, stroke: .4pt + luma(145))
#v(1.4mm)
#text(size: 8.7pt)[*Look-alikes*  #h(1.3mm) An A in a circle on a circuit diagram marks an ammeter. On a banner, the same letter inside a circle can stand for anarchism.]
#v(1.6mm)
#page-footer([Course codes identify the home subjects. #if paired [Select a Nordic flag to open its profile.] else [Full profiles appear in Countries.pdf.] The hoist is on the left.])

]
#if paired [#pagebreak()]
#if proof in ("preview", "paired", "countries") [#include "atlas.typ"]
#if proof == "reference" [#pagebreak() #include "basic-statistics.typ"]
