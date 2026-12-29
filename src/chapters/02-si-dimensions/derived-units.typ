#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Derived SI Units", "02D", "The 22 units with special names · other units accepted with the SI")
#set text(size: 10.6pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.85mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
Derived units are products of powers of the seven base units. Twenty-two of them have their own name. The last column is the quickest way to check a formula: both sides must give the same base units.
#v(1.5mm)
#table(columns: (17mm, 32mm, 47mm, 45mm, 1fr),
  table.header([Symbol], [Name], [Quantity], [From other units], [In base units]),
  [rad], [radian], [plane angle], [arc length / radius], [m/m = 1],
  [sr], [steradian], [solid angle], [area / radius²], [m²/m² = 1],
  [Hz], [hertz], [frequency], [cycles per second], [s⁻¹],
  [N], [newton], [force], [mass × acceleration], [kg m s⁻²],
  [Pa], [pascal], [pressure, stress], [N/m²], [kg m⁻¹ s⁻²],
  [J], [joule], [energy, work, heat], [N m = W s], [kg m² s⁻²],
  [W], [watt], [power], [J/s = V A], [kg m² s⁻³],
  [C], [coulomb], [electric charge], [A s], [A s],
  [V], [volt], [voltage, potential], [W/A = J/C], [kg m² s⁻³ A⁻¹],
  [F], [farad], [capacitance], [C/V], [kg⁻¹ m⁻² s⁴ A²],
  [Ω], [ohm], [resistance, impedance], [V/A], [kg m² s⁻³ A⁻²],
  [S], [siemens], [conductance], [A/V = 1/Ω], [kg⁻¹ m⁻² s³ A²],
  [Wb], [weber], [magnetic flux], [V s = T m²], [kg m² s⁻² A⁻¹],
  [T], [tesla], [magnetic flux density], [Wb/m² = N/(A m)], [kg s⁻² A⁻¹],
  [H], [henry], [inductance], [Wb/A = V s/A], [kg m² s⁻² A⁻²],
  [°C], [degree Celsius], [Celsius temperature], [$t$/°C = $T$/K − 273.15], [K (for differences)],
  [lm], [lumen], [luminous flux], [cd sr], [cd],
  [lx], [lux], [illuminance], [lm/m²], [cd m⁻²],
  [Bq], [becquerel], [radioactive activity], [decays per second], [s⁻¹],
  [Gy], [gray], [absorbed dose], [J/kg], [m² s⁻²],
  [Sv], [sievert], [equivalent, effective dose], [J/kg, weighted by risk], [m² s⁻²],
  [kat], [katal], [catalytic activity], [mol/s], [mol s⁻¹],
)
#v(3mm)
#grid(columns: (1.12fr, 1fr), gutter: 6mm,
[
  #text(size: 11pt, weight: "bold")[Other units accepted for use with the SI]
  #v(1.2mm)
  #table(columns: (18mm, 30mm, 1fr), inset: (x: 1.5mm, y: 1.35mm),
    table.header([Symbol], [Name], [Value in SI units]),
    [min, h, d], [time], [60 s, 3600 s, 86 400 s],
    [°, ′, ″], [plane angle], [1° = 60′ = 3600″ = π/180 rad],
    [L], [liter], [10⁻³ m³ = 1 dm³],
    [t], [tonne], [1000 kg (metric ton)],
    [ha], [hectare], [10⁴ m²],
    [au], [astronomical unit], [149 597 870 700 m],
    [eV], [electronvolt], [1.602 176 634 × 10#super[−19] J],
  )
],
[
  #text(size: 11pt, weight: "bold")[From definition to base units: the pascal]
  #v(1.5mm)
  $ p = F/A: quad "Pa" = "N"/"m"^2 = ("kg" dot "m/s"^2)/"m"^2 = "kg"/("m" dot "s"^2) $
  #v(1.5mm)
  Example: 100 N spread evenly over 0.02 m² gives 5000 Pa = 5 kPa.
  #v(3mm)
  #text(size: 11pt, weight: "bold")[Same base units, different meaning]
  #v(1.2mm)
  Torque in N m is not energy in J. Hz counts regular cycles, Bq random decays. Gy measures the energy absorbed, Sv the biological risk. Always use the name that fits the quantity.
])
#v(3.5mm)
#text(size: 11pt, weight: "bold")[Common derived units without a special name]
#v(1.2mm)
#table(columns: (1.25fr, 0.8fr, 1fr, 1.25fr, 0.8fr, 1fr), inset: (x: 1.5mm, y: 1.35mm),
  table.header([Quantity], [Unit], [Base units], [Quantity], [Unit], [Base units]),
  [torque], [N m], [kg m² s⁻²], [electric field strength], [V/m = N/C], [kg m s⁻³ A⁻¹],
  [stiffness], [N/m], [kg s⁻²], [magnetic field strength], [A/m], [A m⁻¹],
  [dynamic viscosity], [Pa s], [kg m⁻¹ s⁻¹], [resistivity], [Ω m], [kg m³ s⁻³ A⁻²],
  [specific heat capacity], [J/(kg K)], [m² s⁻² K⁻¹], [permittivity], [F/m], [kg⁻¹ m⁻³ s⁴ A²],
  [thermal conductivity], [W/(m K)], [kg m s⁻³ K⁻¹], [permeability], [H/m], [kg m s⁻² A⁻²],
  [heat flux, irradiance], [W/m²], [kg s⁻³], [molar mass], [kg/mol], [kg mol⁻¹],
)
#v(1fr)
#page-footer([Source: BIPM, SI Brochure (9th edition). More conversion factors: see 59B. Electrical and mechanical relations between units: see 02A.])
