#import "src/style/page.typ": page-style
#show: page-style
#show heading: set block(above: 2mm, below: 1mm)
#let catalog = json("catalog.json")
#include "src/frontmatter.typ"
#for part in catalog.parts {
  for chapter in part.chapters {
    for source in chapter.pages {
      pagebreak()
      include source
    }
  }
}
