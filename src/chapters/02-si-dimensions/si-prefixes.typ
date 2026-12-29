#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "SI Prefixes", "02C", "All 24 official prefixes · decimal factors")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "A prefix is a decimal multiplier, never an independent unit. The blank prefix row gives the unscaled unit. Case is significant: M (mega) differs from m (milli); the smallest and largest prefixes were added by the CGPM in 2022.")
#v(2mm)
#table(columns: (20mm, 32mm, 1fr, 27mm), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Prefix"), text(weight: "bold", "Exact decimal factor"), text(weight: "bold", "Power of ten")),
  text(size: 13pt, "Q"), text("quetta"), text("1 000 000 000 000 000 000 000 000 000 000"), text("10³⁰"),
  text(size: 13pt, "R"), text("ronna"), text("1 000 000 000 000 000 000 000 000 000"), text("10²⁷"),
  text(size: 13pt, "Y"), text("yotta"), text("1 000 000 000 000 000 000 000 000"), text("10²⁴"),
  text(size: 13pt, "Z"), text("zetta"), text("1 000 000 000 000 000 000 000"), text("10²¹"),
  text(size: 13pt, "E"), text("exa"), text("1 000 000 000 000 000 000"), text("10¹⁸"),
  text(size: 13pt, "P"), text("peta"), text("1 000 000 000 000 000"), text("10¹⁵"),
  text(size: 13pt, "T"), text("tera"), text("1 000 000 000 000"), text("10¹²"),
  text(size: 13pt, "G"), text("giga"), text("1 000 000 000"), text("10⁹"),
  text(size: 13pt, "M"), text("mega"), text("1 000 000"), text("10⁶"),
  text(size: 13pt, "k"), text("kilo"), text("1 000"), text("10³"),
  text(size: 13pt, "h"), text("hecto"), text("100"), text("10²"),
  text(size: 13pt, "da"), text("deca"), text("10"), text("10¹"),
  text(size: 13pt, "—"), text("no prefix"), text("1"), text("10⁰"),
  text(size: 13pt, "d"), text("deci"), text("0.1"), text("10⁻¹"),
  text(size: 13pt, "c"), text("centi"), text("0.01"), text("10⁻²"),
  text(size: 13pt, "m"), text("milli"), text("0.001"), text("10⁻³"),
  text(size: 13pt, "µ"), text("micro"), text("0.000 001"), text("10⁻⁶"),
  text(size: 13pt, "n"), text("nano"), text("0.000 000 001"), text("10⁻⁹"),
  text(size: 13pt, "p"), text("pico"), text("0.000 000 000 001"), text("10⁻¹²"),
  text(size: 13pt, "f"), text("femto"), text("0.000 000 000 000 001"), text("10⁻¹⁵"),
  text(size: 13pt, "a"), text("atto"), text("0.000 000 000 000 000 001"), text("10⁻¹⁸"),
  text(size: 13pt, "z"), text("zepto"), text("0.000 000 000 000 000 000 001"), text("10⁻²¹"),
  text(size: 13pt, "y"), text("yocto"), text("0.000 000 000 000 000 000 000 001"), text("10⁻²⁴"),
  text(size: 13pt, "r"), text("ronto"), text("0.000 000 000 000 000 000 000 000 001"), text("10⁻²⁷"),
  text(size: 13pt, "q"), text("quecto"), text("0.000 000 000 000 000 000 000 000 000 001"), text("10⁻³⁰")
)

#v(2mm)
#text(weight: "bold")[Worked conversions]
$ 1 "kPa"=10^3 "Pa" quad 1 "MPa"=10^6 "Pa" quad 1 "mPa"=10^(-3) "Pa" $
$ 1 "mm"^2=(10^(-3) "m")^2=10^(-6) "m"^2 quad 1 "cm"^3=10^(-6) "m"^3 $
Power applies to the whole prefixed unit.
#v(1mm)
*Mass exception:* prefixes attach to gram, not kilogram: 1 mg = 10⁻⁶ kg. No stacked prefixes. Write 4.7 µF, not 4.7 µµF. Binary prefixes (Ki, Mi, Gi) are based on powers of 1024, not SI decimal prefixes.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
