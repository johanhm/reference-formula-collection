#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "The Seven SI Base Units", "02B", "Modern definitions · metrology · historical trivia")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "The modern SI fixes seven exact constants (effective 20 May 2019). Units are derived by solving these constant–unit relationships. Definitions are exact; practical realizations have measurement uncertainty.")
#v(2mm)
#table(columns: (11mm, 28mm, 73mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Unit"), text(weight: "bold", "Quantity"), text(weight: "bold", "Modern defining constant and interpretation"), text(weight: "bold", "Previous definition / discovery")),
  text(size: 13pt, "s"), text("Second · time"), text("Exact ΔνCs = 9 192 631 770 Hz; one second contains that many periods of the unperturbed ground-state hyperfine transition in caesium-133."), text("Once 1/86 400 of a mean solar day, then based on an ephemeris year. The 1967 atomic definition avoids dependence on variable Earth rotation."),
  text(size: 13pt, "m"), text("Metre · length"), text("Exact c = 299 792 458 m/s; light in vacuum travels one metre in 1/299 792 458 s."), text("Originally motivated by one ten-millionth of the equator-to-pole meridian; platinum–iridium bar (1889), krypton-86 wavelength (1960), light speed (1983)."),
  text(size: 13pt, "kg"), text("Kilogram · mass"), text("Exact h = 6.626 070 15 × 10⁻³⁴ J·s = kg·m²·s⁻¹. Once metre and second are fixed, this defines mass."), text("1889–2019: platinum–iridium International Prototype at BIPM near Paris. Now Planck constant; a Kibble balance or a highly enriched silicon-28 sphere can realize it. Atom counting is a realization, not the definition."),
  text(size: 13pt, "A"), text("Ampere · electric current"), text("Exact e = 1.602 176 634 × 10⁻¹⁹ C = A·s. 1 A is about 6.24 × 10¹⁸ elementary charges per second."), text("Previously defined via force between ideal parallel current-carrying conductors. In 2019 the elementary charge replaced that definition."),
  text(size: 13pt, "K"), text("Kelvin · thermodynamic temperature"), text("Exact k = 1.380 649 × 10⁻²³ J/K. This fixes the relation between temperature and thermal energy."), text("Previously 1/273.16 of the triple-point temperature of water; 2019 changed to Boltzmann constant. No degree sign: 273.15 K = 0 °C."),
  text(size: 13pt, "mol"), text("Mole · amount of substance"), text("Exact Nₐ = 6.022 140 76 × 10²³ mol⁻¹. One mole contains exactly that many specified elementary entities."), text("Until 2019 linked to the number of atoms in 0.012 kg of carbon-12. State the entity: atoms, molecules, electrons, etc. A mole is a count scale, not a mass."),
  text(size: 13pt, "cd"), text("Candela · luminous intensity"), text("Exact Kcd = 683 lm/W for monochromatic radiation at 540 × 10¹² Hz. 1 cd corresponds to radiant intensity 1/683 W per steradian in that direction at that frequency."), text("Early standards used flames, then a platinum-temperature blackbody. A 1979 definition linked light to radiant power; 2019 fixed numerical wording.")
)

#v(2mm)
#text(weight: "bold")[Why this is not seven independent objects:] $c$ links length to time; $h$ links mass to length and time; $e$ links current to time; $k$ links temperature to energy. $N_A$ sets the count per mole, and $K_"cd"$ connects light perception to radiant power at the specified frequency. The exact numerical values define units, not readings of experimental instruments.
#v(2mm)
#text(weight: "bold")[Dependency map: how the fixed constants determine units]
#table(columns: (1fr, 1fr, 1fr), inset: 2mm, stroke: .4pt,
  [*ΔνCs* → second],[*c + s* → metre],[*h + m + s* → kilogram],
  [*e + s* → ampere],[*k + kg + m + s* → kelvin],[*Nₐ* → mole],
  table.cell(colspan:3)[*Kcd + kg + m + s* → candela (at the specified optical frequency).])
#v(1mm)
$ 1 "kg"=h/(6.62607015 times 10^(-34) "m"^2 "s"^(-1)) $
The equation is exact because h has a fixed numerical value when expressed in these units. Silicon isotope atom counts are one route to a practical realization.
#v(1mm)
Source: BIPM, SI Brochure (9th edition), §2 and historical perspectives; see REFERENCES.md.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
