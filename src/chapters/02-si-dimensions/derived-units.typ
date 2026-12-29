#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Derived SI Units", "02D", "Complete named coherent units · dimensional construction")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "The base units combine multiplicatively. A derived unit can be built through other derived names, then recursively expanded until only the seven base units remain. Named units distinguish physical meanings even when dimensions coincide.")
#v(2mm)
#table(columns: (17mm, 63mm, 51mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Name and use"), text(weight: "bold", "From simpler units"), text(weight: "bold", "SI base-unit expansion")),
  text(size: 13pt, "rad"), text("radian · plane angle"), text("arc length / radius"), text("m/m = 1"),
  text(size: 13pt, "sr"), text("steradian · solid angle"), text("area / radius²"), text("m²/m² = 1"),
  text(size: 13pt, "Hz"), text("hertz · frequency"), text("cycles per second"), text("s⁻¹"),
  text(size: 13pt, "N"), text("newton · force"), text("mass × acceleration"), text("kg·m·s⁻²"),
  text(size: 13pt, "Pa"), text("pascal · pressure / stress"), text("N/m²"), text("kg·m⁻¹·s⁻²"),
  text(size: 13pt, "J"), text("joule · energy / work"), text("N·m"), text("kg·m²·s⁻²"),
  text(size: 13pt, "W"), text("watt · power"), text("J/s"), text("kg·m²·s⁻³"),
  text(size: 13pt, "C"), text("coulomb · electric charge"), text("A·s"), text("A·s"),
  text(size: 13pt, "V"), text("volt · potential difference"), text("W/A = J/C"), text("kg·m²·s⁻³·A⁻¹"),
  text(size: 13pt, "F"), text("farad · capacitance"), text("C/V"), text("kg⁻¹·m⁻²·s⁴·A²"),
  text(size: 13pt, "Ω"), text("ohm · resistance"), text("V/A"), text("kg·m²·s⁻³·A⁻²"),
  text(size: 13pt, "S"), text("siemens · conductance"), text("A/V = 1/Ω"), text("kg⁻¹·m⁻²·s³·A²"),
  text(size: 13pt, "Wb"), text("weber · magnetic flux"), text("V·s"), text("kg·m²·s⁻²·A⁻¹"),
  text(size: 13pt, "T"), text("tesla · flux density"), text("Wb/m²"), text("kg·s⁻²·A⁻¹"),
  text(size: 13pt, "H"), text("henry · inductance"), text("Wb/A"), text("kg·m²·s⁻²·A⁻²"),
  text(size: 13pt, "°C"), text("degree Celsius · temperature"), text("interval = K; zero offset 273.15 K"), text("K (interval; affine scale)"),
  text(size: 13pt, "lm"), text("lumen · luminous flux"), text("cd·sr"), text("cd"),
  text(size: 13pt, "lx"), text("lux · illuminance"), text("lm/m²"), text("cd·m⁻²"),
  text(size: 13pt, "Bq"), text("becquerel · activity"), text("nuclear decays per second"), text("s⁻¹"),
  text(size: 13pt, "Gy"), text("gray · absorbed dose"), text("J/kg"), text("m²·s⁻²"),
  text(size: 13pt, "Sv"), text("sievert · weighted dose"), text("J/kg (weighted)"), text("m²·s⁻²"),
  text(size: 13pt, "kat"), text("katal · catalytic activity"), text("mol/s"), text("mol·s⁻¹")
)

#v(2mm)
#text(weight: "bold")[Worked example: pascal from force and area]
$ p=F/A quad 1 "Pa"=1 "N"/"m"^2 $
$ 1 "Pa"=(1 "kg" dot "m"/"s"^2)/"m"^2=1 "kg" dot "m"^(-1) dot "s"^(-2) $
For a 100 N force uniformly normal to a 0.02 m² surface, pressure is 5000 Pa = 5 kPa. The dimensions follow from multiplying powers of kg, m and s.
#v(1mm)
#text(weight: "bold")[Same dimensions, different meanings:] Hz expresses periodic frequency, Bq stochastic nuclear activity; J and N·m may represent energy and torque respectively; Gy and Sv distinguish absorbed from weighted dose. Use the named unit appropriate to the quantity.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
