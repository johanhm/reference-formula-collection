#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "SI Prefixes", "02C", "All 24 decimal prefixes · binary prefixes · common mistakes")
#set text(size: 10.6pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.95mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
A prefix is a power of ten in front of a unit. Upper and lower case matter: 1 mW is a laser pointer, 1 MW a wind turbine. The four outermost prefixes (Q, R, r, q) were added in 2022.
#v(1.5mm)
#table(columns: (16mm, 19mm, 71mm, 14mm, 1fr),
  table.header([Symbol], [Name], [Factor], [Power], [Example of this size]),
  [Q], [quetta], [1 000 000 000 000 000 000 000 000 000 000], [$10^30$], [mass of Jupiter: 1.9 Qg],
  [R], [ronna], [1 000 000 000 000 000 000 000 000 000], [$10^27$], [mass of the Earth: 6.0 Rg],
  [Y], [yotta], [1 000 000 000 000 000 000 000 000], [$10^24$], [water in all oceans: 1.4 Yg],
  [Z], [zetta], [1 000 000 000 000 000 000 000], [$10^21$], [world energy use in a year: 0.6 ZJ],
  [E], [exa], [1 000 000 000 000 000 000], [$10^18$], [age of the universe: 0.44 Es],
  [P], [peta], [1 000 000 000 000 000], [$10^15$], [sunlight reaching the Earth: 170 PW],
  [T], [tera], [1 000 000 000 000], [$10^12$], [hard disk: 10 TB],
  [G], [giga], [1 000 000 000], [$10^9$], [processor clock: 3 GHz],
  [M], [mega], [1 000 000], [$10^6$], [FM radio: 100 MHz],
  [k], [kilo], [1 000], [$10^3$], [electric kettle: 2 kW],
  [h], [hecto], [100], [$10^2$], [air pressure: 1013 hPa],
  [da], [deca], [10], [$10^1$], [weight of 1 kg: about 1 daN],
  [—], [no prefix], [1], [$10^0$], [the unit itself],
  [d], [deci], [0.1], [$10^(-1)$], [glass of water: 2 dL],
  [c], [centi], [0.01], [$10^(-2)$], [width of a finger: 2 cm],
  [m], [milli], [0.001], [$10^(-3)$], [grain of sand: 0.5 mm],
  [µ], [micro], [0.000 001], [$10^(-6)$], [human hair: 70 µm],
  [n], [nano], [0.000 000 001], [$10^(-9)$], [visible light: 400–700 nm],
  [p], [pico], [0.000 000 000 001], [$10^(-12)$], [oscilloscope probe: 10 pF],
  [f], [femto], [0.000 000 000 000 001], [$10^(-15)$], [radius of the proton: 0.84 fm],
  [a], [atto], [0.000 000 000 000 000 001], [$10^(-18)$], [shortest light pulses: 50 as],
  [z], [zepto], [0.000 000 000 000 000 000 001], [$10^(-21)$], [charge of the electron: 160 zC],
  [y], [yocto], [0.000 000 000 000 000 000 000 001], [$10^(-24)$], [mass of the proton: 1.7 yg],
  [r], [ronto], [0.000 000 000 000 000 000 000 000 001], [$10^(-27)$], [mass of the electron: 0.91 rg],
  [q], [quecto], [0.000 000 000 000 000 000 000 000 000 001], [$10^(-30)$], [photon of a 1 kHz radio wave: 0.66 qJ],
)
#v(3mm)
#grid(columns: (1fr, 1fr), gutter: 6mm,
[
  #text(size: 11pt, weight: "bold")[Rules and common mistakes]
  #v(1.2mm)
  #set par(spacing: 1.6mm)
  *Powers include the prefix:* 1 mm² = (10⁻³ m)² = 10⁻⁶ m², and 1 cm³ = 10⁻⁶ m³ = 1 mL.

  *Mass starts from the gram:* 1 mg = 10⁻⁶ kg, never “1 µkg”.

  *One prefix only:* write 4.7 pF, not 4.7 µµF. Never use a prefix alone: 5 µm, not 5 µ.

  *No space* between prefix and unit, but a space after the number: 4.7 kΩ.
],
[
  #text(size: 11pt, weight: "bold")[Binary prefixes for computer memory]
  #v(1.2mm)
  #table(columns: (17mm, 14mm, 1fr, 19mm), inset: (x: 1.5mm, y: 1.35mm),
    table.header([Symbol], [Name], [Factor], [vs. SI]),
    [Ki], [kibi], [$2^10$ = 1 024], [+2.4%],
    [Mi], [mebi], [$2^20$ = 1 048 576], [+4.9%],
    [Gi], [gibi], [$2^30$ = 1 073 741 824], [+7.4%],
    [Ti], [tebi], [$2^40$ = 1 099 511 627 776], [+10.0%],
  )
  #v(1mm)
  Not SI prefixes. A “1 TB” disk holds 0.91 TiB.
])
#v(3.5mm)
#text(size: 11pt, weight: "bold")[Prefixes in component markings]
#v(1.2mm)
#table(columns: (22mm, 1fr, 1fr, 1fr, 1fr, 1fr, 1.25fr), inset: (x: 1.5mm, y: 1.6mm),
  table.header([Marking], [R010], [4R7], [4k7], [1M0], [2n2], [104 (capacitor)]),
  [Value], [10 mΩ], [4.7 Ω], [4.7 kΩ], [1.0 MΩ], [2.2 nF], [10 × 10⁴ pF = 100 nF],
)
#v(1.2mm)
The letter takes the place of the decimal point; R stands for ohm without prefix. In three-digit codes the last digit is the number of zeros, counted in ohms for resistors and in picofarads for capacitors.
#v(1fr)
#page-footer([BIPM, SI Brochure (9th edition). IEC 80000-13, Quantities and units — Part 13: Information science and technology. IEC 60062, Marking codes for resistors and capacitors.])
