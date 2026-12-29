#import "/src/style/page.typ": page-header, page-footer, panel, sheet
#page-header("REFERENCE APPENDICES", "Unit Conversions", "59B", "Exact factors · rounded factors · offset scales · everyday magnitudes")
#set text(size: 8.6pt)
#let table-panel(id, title, note, ..cells) = block(width: 100%, breakable: false, inset: (x: 1.8mm, top: 1.4mm), below: 1mm)[
  #grid(columns: (1fr, auto), text(size: 10.1pt, weight: "bold", title), text(size: 7.1pt, fill: luma(90), id))
  #v(.65mm)
  #line(length: 100%, stroke: .5pt)
  #table(columns: (auto, 1fr, auto, 1fr), inset: (x: .8mm, y: .9mm), align: horizon, stroke: (x, y) => (bottom: .3pt + luma(150)), ..cells)
  #v(.7mm)
  #text(size: 8.15pt, note)
]
#v(.4mm)
#grid(columns: (1fr, 1fr), gutter: 2mm, [
  #table-panel("59B-01", "Length & area",
    [Inch and foot are exact; for areas and volumes raise the whole factor to the power: 1 in² = 645.16 mm².],
    [1 inch (in)], [25.4 mm], [1 mil (0.001 in)], [25.4 µm],
    [1 foot (ft)], [0.3048 m], [1 yard (yd)], [0.9144 m],
    [1 mile (mi)], [1609.344 m], [1 nautical mile], [1852 m],
    [1 ångström (Å)], [0.1 nm], [1 light-year], [≈ 9.461 $times 10^15$ m],
    [1 hectare (ha)], [10 000 m²], [1 acre], [≈ 4046.86 m²])
  #table-panel("59B-02", "Volume & flow",
    [Gas volume flow has a meaning only together with the reference temperature and pressure.],
    [1 liter (L)], [0.001 m³], [1 mL], [1 cm³],
    [1 US gallon], [3.785 411 784 L], [1 imperial gallon], [4.546 09 L],
    [1 ft³], [≈ 28.3168 L], [1 oil barrel], [≈ 158.987 L],
    [1 L\/min], [≈ 16.667 cm³\/s], [1 ft³\/min (cfm)], [≈ 1.6990 m³\/h])
  #table-panel("59B-03", "Mass, force & torque",
    [lbf and kgf use the standard gravity $g_n$, not the local one. Torque in N m and energy in J are different quantities.],
    [1 tonne (t)], [1000 kg], [1 pound (lb)], [0.453 592 37 kg],
    [1 ounce (oz)], [≈ 28.3495 g], [1 US ton (short)], [≈ 907.185 kg],
    [1 kgf], [9.806 65 N], [1 lbf], [≈ 4.448 22 N],
    [1 lbf ft], [≈ 1.355 82 N m], [1 lbf in], [≈ 0.112 985 N m])
  #table-panel("59B-04", "Pressure & stress",
    [Gauge pressure is measured from the surrounding air, absolute pressure from vacuum: $p_g = p_"abs" - p_"ambient"$. Always write which one.],
    [1 bar], [100 kPa], [1 mbar], [1 hPa = 100 Pa],
    [1 atm], [101.325 kPa], [1 Torr = 1\/760 atm], [≈ 133.322 Pa],
    [1 psi], [≈ 6.894 76 kPa], [1 bar], [≈ 14.5038 psi],
    [1 N\/mm²], [1 MPa], [1 mm water], [≈ 9.806 65 Pa])
  #table-panel("59B-05", "Viscosity & heat transfer",
    [Dynamic viscosity $mu$, kinematic viscosity $nu = mu\/rho$. Per kelvin and per degree Celsius are the same.],
    [1 centipoise (cP)], [1 mPa s], [1 centistokes (cSt)], [1 mm²\/s],
    [1 g\/cm³], [1000 kg\/m³], [1 Btu\/(h ft °F)], [≈ 1.7307 W\/(m K)])
], [
  #table-panel("59B-06", "Energy & heat",
    [1 aJ = $10^(-18)$ J; exact value of 1 eV: see $e$ in 59A-01. "1 eV each": energy of 1 mol of particles. IT: International Table. The food "Calorie" is 1 kcal = 4.184 kJ.],
    [1 kWh], [3.6 MJ], [1 t of TNT], [4.184 GJ],
    [1 calorie (cal)], [4.184 J], [1 Btu (IT)], [≈ 1055.06 J],
    [1 ft lbf], [≈ 1.355 82 J], [1 therm (US)], [≈ 105.48 MJ],
    [1 eV], [≈ 0.160 218 aJ], [1 eV each], [≈ 96.485 kJ\/mol])
  #table-panel("59B-07", "Power & rotation",
    [Shaft power from torque and speed: $P = M omega$, or $P["kW"] = M["N m"] dot n["rpm"] \/ 9549.3$.],
    [1 hp (mechanical)], [≈ 745.700 W], [1 PS (metric hp)], [735.498 75 W],
    [1 rpm], [$2 pi\/60$ rad\/s], [1 Btu\/h], [≈ 0.293 07 W],
    [1 ton of cooling], [≈ 3.516 85 kW], [0 dBm], [1 mW])
  #table-panel("59B-08", "Speed, time & angle",
    [Fuel use: L\/100 km = 235.21 divided by miles per US gallon.],
    [1 km\/h], [1\/3.6 m\/s], [1 mph], [0.447 04 m\/s],
    [1 knot], [1.852 km\/h], [1 year (365.25 d)], [31 557 600 s],
    [1 degree], [$pi\/180$ rad], [1 rad], [≈ 57.2958°],
    [1 arc second], [≈ 4.848 µrad], [1 revolution], [$2 pi$ rad])
  #table-panel("59B-09", "Temperature",
    [Differences need no offset: $Delta T = 1 "K" = 1 "°C" = 1.8 "°F"$. Use kelvin for ratios, gas laws and radiation; 40 °C is not twice as hot as 20 °C.],
    table.cell(colspan: 2)[$T["K"] = t["°C"] + 273.15$], table.cell(colspan: 2)[$t["°F"] = 1.8 t["°C"] + 32$],
    table.cell(colspan: 2)[$t["°C"] = (t["°F"] - 32)\/1.8$], table.cell(colspan: 2)[$T["K"] = (t["°F"] + 459.67)\/1.8$],
    table.cell(colspan: 2)[−40 °C = −40 °F], table.cell(colspan: 2)[37 °C = 98.6 °F])
  #table-panel("59B-10", "Electricity, magnetism & wire",
    [Ah is a charge; the energy is $integral V dif Q$, so 3 Ah at 3.7 V is 11.1 Wh. Diameter of wire AWG $n$: $d = 0.127 "mm" dot 92^((36 - n)\/39)$; three gauge numbers more halve the area.],
    [1 Ah], [3600 C], [1 mAh], [3.6 C],
    [1 gauss (G)], [0.1 mT], [1 oersted (Oe)], [≈ 79.577 A\/m],
    [AWG 10, 18, 24], table.cell(colspan: 3)[≈ 5.26, 0.823, 0.205 mm² (⌀ 2.588, 1.024, 0.511 mm)],
    [1 oz\/ft² copper], [≈ 34 µm], [1 siemens (S)], [1\/Ω])
])
#v(1fr)
#block(inset: (x: 1.8mm))[*Rule.* To go from the first unit to the second, multiply by the factor; to go back, divide. Values without ≈ are exact by definition; ≈ marks a rounded factor. Temperature and gauge pressure also have an offset.]
#v(1fr)
#sheet(panel("59B-11", "Magnitudes an engineer should know",
  [Logarithmic rulers: each field is a factor of 1000. Typical rounded values.]))
#v(1fr)
#page-footer([Sources: NIST Special Publication 811, _Guide for the Use of the International System of Units (SI)_; BIPM, _The International System of Units (SI)_, 9th edition.])
