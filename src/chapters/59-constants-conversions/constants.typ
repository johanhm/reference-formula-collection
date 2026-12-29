#import "/src/style/page.typ": page-header, page-footer, panel, sheet
#page-header("REFERENCE APPENDICES", "Physical Constants", "59A", "Exact values · measured values · scales of nature")
#set text(size: 8.6pt)
#let num(s) = box(s.split(" ").join(h(.17em)))
#let val(s, unit, e: none) = [#num(s)#if e != none [$thin times 10^#e$] #unit]
#let table-panel(id, title, note, ..cells) = block(width: 100%, breakable: false, inset: (x: 1.8mm, top: 1.6mm), below: 1.2mm)[
  #grid(columns: (1fr, auto), text(size: 10.1pt, weight: "bold", title), text(size: 7.1pt, fill: luma(90), id))
  #v(.65mm)
  #line(length: 100%, stroke: .5pt)
  #table(columns: (1fr, 10.5mm, auto), inset: (x: .8mm, y: .95mm), align: horizon, stroke: (x, y) => (bottom: .3pt + luma(150)), ..cells)
  #v(.9mm)
  #text(size: 8.15pt, note)
]
#v(.4mm)
#grid(columns: (1fr, 1fr), gutter: 2mm, [
  #table-panel("59A-01", "Seven defining constants of the SI (exact)",
    [Fixed by definition since 2019. Every SI unit follows from them: see 02B.],
    [Hyperfine transition of cesium-133], [$Delta nu_"Cs"$], val("9 192 631 770", "Hz"),
    [Speed of light in vacuum], [$c$], val("299 792 458", "m/s"),
    [Planck constant], [$h$], val("6.626 070 15", "J s", e: $-34$),
    [Elementary charge], [$e$], val("1.602 176 634", "C", e: $-19$),
    [Boltzmann constant], [$k_B$], val("1.380 649", "J/K", e: $-23$),
    [Avogadro constant], [$N_A$], val("6.022 140 76", "1/mol", e: $23$),
    [Luminous efficacy at 540 THz], [$K_"cd"$], val("683", "lm/W"))
  #table-panel("59A-02", "Exact constants derived from them",
    [Dots mean that more digits follow; there is no uncertainty. $ħ = h\/(2 pi)$; $sigma = 2 pi^5 k_B^4\/(15 h^3 c^2)$; $b$ gives the peak wavelength $lambda_"max" = b\/T$ of a black body. The last two rows are handy products.],
    [Reduced Planck constant], [$ħ$], val("1.054 571 817…", "J s", e: $-34$),
    [Molar gas constant $N_A k_B$], [$R$], val("8.314 462 618…", "J/(mol K)"),
    [Faraday constant $N_A e$], [$F$], val("96 485.332 12…", "C/mol"),
    [Stefan–Boltzmann constant], [$sigma$], val("5.670 374 419…", "W/(m² K⁴)", e: $-8$),
    [Wien displacement constant], [$b$], val("2.897 771 955…", "m K", e: $-3$),
    [Flux quantum $h\/(2 e)$], [$Phi_0$], val("2.067 833 848…", "Wb", e: $-15$),
    [Josephson constant $2 e\/h$], [$K_J$], val("483 597.848 4…", "GHz/V"),
    [Von Klitzing constant $h\/e^2$], [$R_K$], val("25 812.807 45…", "Ω"),
    [Photon energy × wavelength], [$h c$], val("1239.841 984…", "eV nm"),
    [Thermal voltage at 300 K], [$k_B T\/e$], val("25.852", "mV"))
], [
  #table-panel("59A-03", "Measured constants (CODATA 2022)",
    [Digits in parentheses: standard uncertainty in the last digits, so $G = (6.67430 plus.minus 0.00015) times 10^(-11)$. $G$ is known to only 22 parts per million. Rest energies $m c^2$: electron 0.510 999 MeV, proton 938.272 MeV, neutron 939.565 MeV, 1 u = 931.494 MeV. $epsilon_0 mu_0 c^2 = 1$ and $Z_0 = mu_0 c$; $mu_0$ is very close to $4 pi times 10^(-7)$ N\/A², but no longer exact.],
    [Constant of gravitation], [$G$], val("6.674 30(15)", "m³/(kg s²)", e: $-11$),
    [Vacuum permeability], [$mu_0$], val("1.256 637 061 27(20)", "N/A²", e: $-6$),
    [Vacuum permittivity], [$epsilon_0$], val("8.854 187 8188(14)", "F/m", e: $-12$),
    [Wave impedance of vacuum], [$Z_0$], val("376.730 313 412(59)", "Ω"),
    [Fine-structure constant], [$alpha$], val("7.297 352 5643(11)", "", e: $-3$),
    [Inverse fine-structure constant], [$1\/alpha$], val("137.035 999 177(21)", ""),
    [Electron mass], [$m_e$], val("9.109 383 7139(28)", "kg", e: $-31$),
    [Proton mass], [$m_p$], val("1.672 621 925 95(52)", "kg", e: $-27$),
    [Neutron mass], [$m_n$], val("1.674 927 500 56(85)", "kg", e: $-27$),
    [Atomic mass constant, 1 u], [$m_u$], val("1.660 539 068 92(52)", "kg", e: $-27$),
    [Bohr radius], [$a_0$], val("5.291 772 105 44(82)", "m", e: $-11$),
    [Rydberg constant], [$R_oo$], val("10 973 731.568 157(12)", "1/m"),
    [Bohr magneton], [$mu_B$], val("9.274 010 0657(29)", "J/T", e: $-24$))
  #table-panel("59A-04", "Agreed reference values (exact)",
    [Molar volume of an ideal gas $V_m = R T\/p$ at 0 °C: 22.711 L\/mol at 100 kPa, 22.414 L\/mol at 101.325 kPa. "Standard conditions" differ between fields; always state temperature and pressure.],
    [Standard acceleration of gravity], [$g_n$], val("9.806 65", "m/s²"),
    [Standard atmosphere], [atm], val("101 325", "Pa"),
    [Standard-state pressure], [$p^∘$], val("100 000", "Pa"),
    [Zero of the Celsius scale], [], val("273.15", "K"))
])
#v(1fr)
#sheet(panel("59A-05", "From the smallest to the largest",
  [Logarithmic rulers: each field is a factor of 1000 (temperature: 10). Rounded values, good for a quick check of a result.]))
#v(1fr)
#page-footer([Sources: BIPM, _The International System of Units (SI)_, 9th edition; NIST, CODATA recommended values 2022, physics.nist.gov\/constants.])
