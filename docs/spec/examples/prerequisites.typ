// Optional appendix proof. The normal book and subject sheets do not import it.
#import "/src/style/page.typ": page-style, page-header, page-footer
#show: page-style
#set text(lang: "en")
#let nodes = json("prerequisites.json").nodes

// Keep print placement out of the metadata. These columns select a sample.
#let columns = (
  (
    ("CHE01", 0), ("BIO01", 1.35), ("BIO08", 3.2), ("MAT17", 5.4),
    ("CSC01", 8), ("NUM04", 10), ("HIS04", 12.1), ("PHI06", 13.4),
    ("LGM01", 14.8),
  ),
  (
    ("CHE02", 0), ("BCH01", 1), ("BIO03", 2.1), ("ENS02", 3.2),
    ("CON03", 4.35), ("MAT18", 5.5), ("MAT02", 6.6), ("STA01", 7.7),
    ("CSC03", 8.85), ("ECO01", 10), ("SOC01", 11.3), ("POL02", 12.5),
    ("POL01", 13.7), ("LSE01", 14.8),
  ),
  (
    ("PHA01", 0), ("BCH02", 1.1), ("AGR06", 2.3), ("CON01", 3.4),
    ("MAT01", 4.6), ("MAT15", 5.9), ("STA02", 7.25), ("CSC02", 8.65),
    ("ECO06", 9.95), ("SOC02", 11.1), ("POL07", 12.35), ("POL04", 13.6),
    ("SNE01", 14.8),
  ),
  (
    ("PHA03", 0), ("BCH03", 1.15), ("AGR03", 2.35), ("CON04", 3.5),
    ("PHY01", 4.65), ("MAT04", 5.8), ("STA04", 7), ("STA10", 8.15),
    ("CSC15", 9.25), ("ECO15", 10.45), ("SOC03", 11.65), ("POL06", 12.8),
    ("SNE02", 14.25),
  ),
  (
    ("MED06", 0), ("SPO01", 1.15), ("AGR07", 2.4), ("MEC05", 3.55),
    ("MEC01", 4.7), ("MTX01", 5.85), ("ECO03", 7), ("JOU03", 8.15),
    ("CSC24", 9.25), ("ECO09", 10.55), ("URB02", 11.7), ("SWK01", 12.95),
    ("SNE06", 14.25),
  ),
  (
    ("PHA06", 0), ("SPO04", 1.2), ("AGR01", 2.4), ("CIV06", 3.5),
    ("AUT01", 4.55), ("MTX03", 5.6), ("FIN14", 6.85), ("JOU01", 8.1),
    ("CSC26", 9.25), ("PCD03", 10.6), ("URB06", 11.75), ("SWK04", 12.95),
    ("SWK08", 14.25),
  ),
)
#let keys = columns.map(col => col.map(pair => "course:" + pair.first())).flatten()
#assert(keys.len() == keys.dedup().len())
#let height = 7
#let pitch = 16
#let links = {
  let edges = ()
  for dest in keys {
    for (strength, refs) in nodes.at(dest).background {
      for src in refs.keys().filter(src => src in keys) {
        edges.push((src: src, dest: dest, hard: strength == "required"))
      }
    }
  }
  edges
}
#let at(x, y, body) = place(top + left, dx: x*1mm, dy: y*1mm, body)
#let connector(start, end, hard) = {
  let (x, y) = start
  let (u, v) = end
  let dx = (u - x - 1.2)*1mm
  let dy = (v - y)*1mm
  let path(stroke) = curve(stroke: stroke, curve.move((0pt, 0pt)),
    curve.cubic((dx*.53, 0pt), (dx*.47, dy), (dx, dy)))
  at(x, y, path(1.75pt + white))
  at(x, y, path(if hard { .56pt + black } else { (thickness: .42pt, dash: (.85mm, .65mm)) }))
  at(u - 1.3, v - .6, polygon(fill: if hard { black } else { white }, stroke: .36pt,
    (0pt, 0pt), (1.24mm, .6mm), (0pt, 1.2mm)))
}
#let course(key) = {
  let node = nodes.at(key)
  grid(columns: (auto,), row-gutter: .8mm, align: center,
    [#text(size: 6.8pt, weight: "bold", node.short)#h(.8mm)#text(size: 5.3pt, fill: luma(65), key.slice(7))],
    text(size: 6.4pt, style: "italic", node.scope))
}
#let diagram() = context {
  let coords = (:)
  for (col, entries) in columns.enumerate() {
    for (id, row) in entries {
      let key = "course:" + id
      let size = measure(course(key))
      assert(size.height <= (height - 1)*1mm, message: "Too many lines in " + key)
      let width = size.width / 1mm + 2.2
      let x = 12.5 + col*33.8 - width/2
      assert(width <= 27 and x >= 0 and x+width <= 194, message: "Shorten " + key + " " + str(width))
      coords.insert(key, (x: x, y: row*pitch, width: width, col: col))
    }
  }
  // Fan out the ports in vertical order to keep neighboring arrows separate.
  let port(key, other, incoming) = {
    let ids = if incoming {
      links.filter(e => e.dest == key).map(e => e.src)
    } else {
      links.filter(e => e.src == key).map(e => e.dest)
    }
    let i = ids.sorted(key: id => coords.at(id).y).position(id => id == other)
    coords.at(key).y + height/2 - .35 + (i - (ids.len() - 1)/2) * 1.65
  }
  block(width: 100%, height: (14.8*pitch + height)*1mm, breakable: false, {
    for edge in links.sorted(key: e => -calc.abs(coords.at(e.src).y - coords.at(e.dest).y)) {
      let (a, b) = (coords.at(edge.src), coords.at(edge.dest))
      assert(b.col == a.col + 1, message: "Adjust the pilot layout for " + edge.dest)
      connector((a.x + a.width, port(edge.src, edge.dest, false)), (b.x, port(edge.dest, edge.src, true)), edge.hard)
    }
    for (key, p) in coords {
      at(p.x, p.y, block(width: p.width*1mm, height: height*1mm,
        align(horizon + center)[#link(label("stats-" + key), course(key))#label("graph-" + key)]))
    }
  })
}
#let sample(hard) = box(width: 12mm, height: 2.8mm, connector((0, 1.5), (11, 1.5), hard))
#page-header("APPENDIX", "Connections across fields", "Course background",
  [#keys.len() courses · #links.len() links · Draft selection])
#v(3.2mm)
#grid(columns: (auto, auto, 1fr), column-gutter: 6mm, align: horizon,
  [#sample(true) *Required*], [#sample(false) *Recommended*],
  align(right)[Follow arrows to later uses. Trace them back to prior knowledge.])
#v(5.5mm)
#diagram()
#v(1fr)
#page-footer([Illustrative course links · The italic line names the topic covered by the connection.])

#include "statistics.typ"
