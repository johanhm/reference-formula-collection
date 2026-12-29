#import "../style/page.typ": page-header, page-footer
#let index = json("index.json")
// Glossary text is plain Unicode; "v_c" and "e^(kx)" print as subscript and superscript.
#let marked(body) = {
  show regex("_(\\{[^}]*\\}|[\\p{L}\\p{N}.]*[\\p{L}\\p{N}](,[\\p{L}\\p{N}]+)*)"): m => sub(m.text.slice(1).trim(regex("[{}]")))
  show regex("\\^(\\{[^}]*\\}|\\([^)]*\\)|[−\\p{L}\\p{N}*]+)"): m => super(m.text.slice(1).trim(regex("[{}()]")))
  body
}
#let entry(t) = block(width:100%, breakable:false, below:0mm, stack(dir:ttb, spacing:1.25mm,
  grid(columns:(1fr,auto), column-gutter:2mm, align:(left+bottom,right+bottom),
    [#text(size:9.6pt,weight:"bold",t.term)#if t.symbol != "" [ #text(size:8.5pt, fill:luma(60),marked(t.symbol))]],
    text(size:7.6pt, fill:luma(40))[p. #for (i,p) in t.locations.enumerate() { if i > 0 [ · ]; link((page:p,x:0pt,y:0pt),str(p)) }]),
  text(size:8.6pt,marked(t.definition)),
  line(length:100%,stroke:.25pt+luma(125)),
  v(0.55mm),
))
#for (i,p) in index.pages.enumerate() {
  if i>0 {pagebreak()}
  page-header("REFERENCE APPENDICES","Terminology & Symbols","63", "Alphabetical lookup · " + str(i+1) + "/" + str(index.pages.len()))
  v(1.5mm)
  grid(columns:(1fr,1fr),gutter:5mm,
    { for t in p.left {entry(t)} },
    { for t in p.right {entry(t)} })
  v(1fr)
  page-footer([#index.term_count canonical entries. Page numbers refer to printed sheets; each link opens the relevant page.])
}
