// The table covers the complete sample, regardless of which courses are drawn.
#import "/src/style/page.typ": page-header, page-footer
#let nodes = json("prerequisites.json").nodes
#let items = nodes.keys().filter(key => key.starts-with("course:") or key.starts-with("subject:"))
#let owner(key) = if key.starts-with("course:") { key } else { nodes.at(key).parent }
#let domain(key) = nodes.at(owner(key)).parent
#let fields = items.map(domain).dedup().sorted()

// Process predecessors first. Count a shared ancestor once, at its strongest
// relationship. A recommendation never extends the required path.
#let paths = {
  let pending = items
  let done = (:)
  while pending.len() > 0 {
    let todo = ()
    for key in pending {
      let bg = nodes.at(key).background
      assert(bg != none, message: "Unassessed background for " + key)
      let direct = bg.required.keys()
      let optional = bg.recommended.keys()
      assert((direct + optional).all(k => k in items), message: "Missing input for " + key)
      if direct.any(k => k not in done) {
        todo.push(key)
        continue
      }
      let parents = direct.map(k => done.at(k))
      let required = (direct + parents.map(r => r.required).flatten()).dedup()
      let extra(k) = k != key and k not in required
      let suggested = (optional + parents.map(r => r.suggested).flatten()).dedup().filter(extra)
      done.insert(key, (
        direct: direct, required: required,
        optional: optional.filter(extra), suggested: suggested,
        depth: calc.max(0, ..parents.map(r => r.depth + 1)),
      ))
    }
    assert(todo.len() < pending.len(), message: "Cycle in required links")
    pending = todo
  }
  done
}
#let counts(key) = {
  let path = paths.at(key)
  let users(kind) = paths.values().filter(p => key in p.at(kind)).len()
  (
    path.direct.len(), path.required.len(), users("direct"), users("required"),
    path.optional.len(), path.suggested.len(), users("optional"), users("suggested"),
    path.depth,
  )
}
#let compact = sys.inputs.at("proof", default: "") == "preview"
#let field-rows(field) = {
  let group = items.filter(k => domain(k) == field)
  let names = group.sorted(key: k => (owner(k), k))
  let heading = table.cell(colspan: 11, fill: luma(232), inset: (x: 1.2mm, y: 1.16mm))[
    #text(size: 8.9pt, weight: "bold")[#field.slice(7) #h(1.6mm) #nodes.at(field).name]
  ]
  (if compact { () } else { (heading,) }) + names.map(key => {
    let course = key == owner(key)
    let name = nodes.at(key).name
    let values = counts(key)
    let code = if course {
      link(label("graph-" + key), text(size: 7.8pt, weight: "bold", key.slice(7)))
    } else { [] }
    let title = [
      #metadata((id: key, values: values))#label("stats-" + key)
      #if course { name } else { h(2mm); emph[↳ #name] }
    ]
    let cells = values.enumerate().map(((i, value)) => text(
      weight: if i in (1, 3) and value > 0 { "bold" } else { "regular" },
      fill: if value == 0 { luma(125) } else { black },
      str(value),
    ))
    let prefix = if compact { (text(size: 7pt, field.slice(7)),) } else { () }
    (..prefix, code, title, ..cells)
  }).flatten()
}
#let group-heading(body) = table.cell(colspan: 2, align: center, text(weight: "bold", size: 9pt, body))
#let statistics(group) = {
  set text(size: if compact { 7.55pt } else { 8.9pt })
  let offset = if compact { 1 } else { 0 }
  let field = if compact { ([Field],) } else { () }
  table(
    columns: (..(10mm,) * offset, 14mm, 1fr, ..(if compact { 11.6mm } else { 12.5mm },) * 8, 11mm),
    align: (..(left,) * offset, left, left, ..(center,) * 9),
    stroke: (x, y) => (
      top: if y > 1 { .22pt + luma(200) },
      left: if x - offset in (2, 4, 6, 8, 10) { .32pt + luma(155) },
    ),
    inset: (x: .85mm, y: if compact { .52mm } else { 1.07mm }),
    table.header(
      table.cell(colspan: 2 + offset, text(size: 9pt, weight: "bold")[Domain, course and subject]),
      group-heading[Requires], group-heading[Needed by],
      group-heading[Recommends], group-heading[Optional for], [*Depth*],
      ..(..field, [Code], [Name], ..([Direct], [Total]) * 4, [Steps]).map(x => text(size: 7.6pt, x)),
    ),
    table.hline(stroke: .6pt),
    ..group.map(field-rows).flatten(),
    table.hline(stroke: .55pt),
  )
}

// Keep each field together. The A4 pilot fits 58 single-line rows per page,
// including the field headings. Check long names when changing the sample.
#let pages = if compact { (fields,) } else {
  let result = ()
  let group = ()
  let rows = 0
  for field in fields {
    let count = 1 + items.filter(k => domain(k) == field).len()
    assert(count <= 58, message: "Split this field at a course boundary: " + field)
    if rows + count > 58 {
      result.push(group)
      group = ()
      rows = 0
    }
    group.push(field)
    rows += count
  }
  if group.len() > 0 { result.push(group) }
  result
}
#for group in pages [
  #pagebreak()
  #page-header("APPENDIX", "Dependency statistics", "Courses and subjects",
    [ISCED-F #group.first().slice(7)–#group.last().slice(7) · Draft selection])
  #v(2.5mm)
  #text(size: 8.7pt)[*Direct* counts immediate links. *Total* includes direct and indirect links, counting each item once. *Depth* is the longest required path.]
  #v(2.2mm)
  #statistics(group)
  #v(1fr)
  #page-footer([Counts include courses and indented subjects. Optional totals include suggestions from prerequisites. Course codes link back to the graph.])
]
