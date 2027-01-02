// Reuse the original paths in the book's symbol charts. Fail if a cell moves.
#let vector(body, w: 17mm, view: "-27 -19 54 38") = image(
  bytes("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"" + view + "\">" + body + "</svg>"),
  format: "svg", width: w, height: 10mm, fit: "contain",
)
#let chart(panel, index, check, zoom: false) = {
  let svg = read("/assets/chapters/61/61"+panel+".svg")
  let cell = svg.split("<g transform=\"translate(").at(index + 1).split("</g>").first()
  assert(cell.contains(">"+check+"<"), message: "Check symbol in 61"+panel+" for "+check)
  let art = cell.slice(cell.position(")\">") + 3).replace(regex("<text [^>]+font-size=\"7\\.[0-9]+\".*"), "")
  vector(art, view: if zoom { "-18 -14 36 28" } else { "-27 -19 54 38" })
}
#let icon(body) = vector("<g fill=\"none\" stroke=\"black\" stroke-width=\"1.35\" stroke-linejoin=\"round\">"+body+"</g>",
  view: "-14 -14 28 28", w: 10mm)
#let front(kind) = {
  // Explicit strings preserve ASCII minus signs in SVG translations.
  let marks = range(4).map(i => {
    let cold = kind == "cold" or (kind != "warm" and calc.even(i))
    let sign = if kind == "stationary" and not cold { "-1" } else { "1" }
    let path = if cold { "M-4 0 L0 -7 L4 0 Z" } else { "M-4 0 A4 4 0 0 1 4 0 Z" }
    "<path transform=\"translate("+("-18","-6","6","18").at(i)+" 0) scale(1 "+sign+")\" d=\""+path+"\"/>"
  })
  vector("<path stroke=\"black\" stroke-width=\"1.3\" d=\"M-25 0 H25\"/>"+marks.join(""), view: "-28 -14 56 28", w: 19mm)
}
#let braille(dots) = grid(columns: (2mm, 2mm), rows: (2mm,)*3, gutter: .75mm, align: center+horizon,
  ..(1,4,2,5,3,6).map(i => if i in dots { circle(radius: .92mm, fill: black) }
      else { circle(radius: .59mm, stroke: .4pt + luma(155)) }))
#let note(closed) = icon(
  "<ellipse cx=\"-3.5\" cy=\"7\" rx=\"4.9\" ry=\"3.2\" transform=\"rotate(-25 -3.5 7)\" fill=\""
  + (if closed { "black" } else { "white" }) + "\"/><path d=\"M1 6V-12\"/>")
#let wheel = icon("<circle r=\"10.5\" stroke-width=\"2\"/><circle r=\"2.5\"/>" +
  range(8).map(i => "<path transform=\"rotate("+str(45*i)+")\" d=\"M0 2.5 V12.8\"/>").join(""))
#let rainbow = grid(columns: 16mm, rows: (1.1mm,)*8,
  ..("D6006E","E4002B","FE5000","FFCD00","00843D","009AA6","003DA5","A634B2").map(
    c => rect(width: 16mm, height: 1.1mm, stroke: none, fill: rgb("#"+c))))
#let panels = (
  (title: "Electrical circuits", home: [#link("https://webstore.iec.ch/en/publication/2723")[IEC 60617] · ELE26], items: (
    (chart("A-02", 0, "resistor (IEC)"), "Resistor", "IEC form"),
    (chart("A-02", 1, "resistor (US)"), "Resistor", "US form"),
    (chart("A-02", 8, "capacitor"), "Capacitor", "Stores charge"),
    (chart("A-03", 0, "diode"), "Diode", "Rectification"),
    (chart("A-03", 4, "light-emitting"), "Light-emitting diode", "Light out"),
    (chart("A-04", 1, "ammeter"), "Ammeter", "Measures current"),
  ), note: [The rectangle and zigzag both represent a resistor.]),
  (title: "Fluid power", home: [#link("https://www.iso.org/standard/60184.html")[ISO 1219-1] · MEC19], items: (
    (chart("D-01", 10, "hydraulic pump,"), "Hydraulic pump", "Triangle points out"),
    (chart("D-01", 12, "hydraulic motor,"), "Hydraulic motor", "Triangle points in"),
    (chart("D-01", 14, "air compressor"), "Air compressor", "Open triangle"),
    (chart("D-03", 0, "check valve"), "Check valve", "One-way flow"),
    (chart("D-03", 9, "filter"), "Filter", "Traps particles"),
    (chart("D-03", 15, "pressure gauge"), "Pressure gauge", "Indicates pressure"),
  ), note: [A filled triangle indicates liquid. An open one indicates gas.]),
  (title: "Geometric tolerances", home: [#link("https://www.iso.org/standard/66777.html")[ISO 1101] · MEC12], items: (
    (chart("C-03", 0, "straightness", zoom: true), "Straightness", "Line or axis"),
    (chart("C-03", 1, "flatness", zoom: true), "Flatness", "Surface form"),
    (chart("C-03", 2, "roundness", zoom: true), "Roundness", "Circular section"),
    (chart("C-03", 6, "parallelism", zoom: true), "Parallelism", "Same direction"),
    (chart("C-03", 7, "perpendicularity", zoom: true), "Perpendicularity", "Right angle"),
    (chart("C-03", 9, "position", zoom: true), "Position", "Feature location"),
  ), note: [The first three control form without a datum reference.]),
  (title: "Weather maps", home: "ATM11", items: (
    (front("cold"), "Cold front", "Cold air advances"),
    (front("warm"), "Warm front", "Warm air advances"),
    (front("stationary"), "Stationary front", "Little movement"),
    (front("occluded"), "Occluded front", "Warm air lifted"),
    (text(size: 21pt, weight: "bold", "H"), "High pressure", "Local maximum"),
    (text(size: 21pt, weight: "bold", "L"), "Low pressure", "Local minimum"),
  ), note: [On a stationary front the marks alternate sides.]),
  (title: "Music notation", home: "MUS13", items: (
    (icon("<ellipse rx=\"7.5\" ry=\"4.7\" fill=\"black\"/><ellipse rx=\"3.4\" ry=\"4.5\" fill=\"white\" transform=\"rotate(-30)\"/>"), "Whole note", "Four quarters"),
    (note(false), "Half note", "Two quarters"),
    (note(true), "Quarter note", "One quarter"),
    (icon("<path d=\"M-3 -10V12M3 -12V10\"/><path stroke-width=\"3\" d=\"M-7 -2L7 -6M-7 6L7 2\"/>"), "Sharp", "Raise a semitone"),
    (icon("<path d=\"M-3 -12V10 Q8 3 4 -1 Q1 -4 -3 2\"/>"), "Flat", "Lower a semitone"),
    (icon("<path d=\"M-3 -12V7L3 5V-7L-3 -5M3 4V12\"/>"), "Natural", "Unaltered pitch"),
  ), note: [A quarter note gets one beat in common time.]),
  (title: "Braille  ·  English letters", home: "LNG11", items: (
    (braille((1,)), "A", "Dot 1"),
    (braille((1,2)), "B", "Dots 1, 2"),
    (braille((1,4)), "C", "Dots 1, 4"),
    (braille((1,4,5)), "D", "Dots 1, 4, 5"),
    (braille((1,5)), "E", "Dots 1, 5"),
    (braille((1,2,4)), "F", "Dots 1, 2, 4"),
  ), note: [Filled dots are raised. Read 1–3 down the left column and 4–6 down the right.]),
  (title: "Religious symbols", home: "REL02", items: (
    (icon("<path stroke-width=\"3\" d=\"M0 -12V12M-8 -4H8\"/>"), "Latin cross", "Christianity"),
    (icon("<path d=\"M0 -12L10.4 6H-10.4ZM0 12L10.4 -6H-10.4Z\"/>"), "Star of David", "Judaism"),
    (wheel, "Dharma wheel", "Buddhism"),
  ), note: [The eight spokes can represent the Noble Eightfold Path.]),
  (title: "Movements and campaigns", home: "POL09 · SOC11", items: (
    (icon("<circle r=\"11.5\"/><path d=\"M0 -11.5V11.5M-8.13 8.13L0 0L8.13 8.13\"/>"), "Peace sign", "Nuclear disarmament"),
    (icon("<circle r=\"11\"/><path d=\"M-7 10L0 -12L7 10M-9 2H9\"/>"), "Circled A", "Anarchism"),
    (rainbow, "Rainbow flag", "Pride · 1978 design"),
  ), note: [Gerald Holtom designed the disarmament symbol in 1958.]),
)
