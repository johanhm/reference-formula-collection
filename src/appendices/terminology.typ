#import "../style/page.typ": page-header, page-footer
#let index = json("index.json")
#let entry(t) = block(width:100%, breakable:false, below:0.6mm)[
  #text(size:10pt,weight:"bold",t.term)
  #if t.symbol != "" [ #text(size:8.5pt, fill:luma(60),t.symbol)]
  #v(0.7mm)
  #text(size:8.7pt,t.definition)
  #v(0.6mm)
  #text(size:7pt, fill:luma(50))[Ref. #link((page:t.page_start,x:0pt,y:0pt),t.refs.join(" · "))]
  #v(0.8mm)
  #line(length:100%,stroke:.25pt+luma(125))
]
#for (i,p) in index.pages.enumerate() {
  if i>0 {pagebreak()}
  page-header("REFERENCE","Terminology & Symbols","45", "Alphabetical lookup · " + str(i+1) + "/" + str(index.pages.len()))
  v(1.5mm)
  grid(columns:(1fr,1fr),gutter:5mm,
    { for t in p.left {entry(t)} },
    { for t in p.right {entry(t)} })
  v(1fr)
  page-footer([#index.term_count canonical entries. References show chapter, sheet and panel; links open the relevant chapter.])
}
