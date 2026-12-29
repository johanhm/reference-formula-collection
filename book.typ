#import "src/style/page.typ": page-style
#show: page-style
#show heading: set block(above: 2mm, below: 1mm)
#include "src/frontmatter.typ"
#pagebreak()
#include "src/chapters/01-foundations/foundations.typ"
#pagebreak()
#include "src/chapters/04-algebra-functions/functions.typ"
#pagebreak()
#include "src/chapters/16-statics/statics.typ"
#pagebreak()
#include "src/appendices/terminology.typ"
