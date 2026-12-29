#import "../../style/page.typ": page-header, page-footer
#page-header("REFERENCE", "Physical Constants", "43A", "BIPM SI · NIST CODATA 2022")
#set text(size:10.4pt)
#let tablehead(a,b,c,d)=table.header([*#a*],[*#b*],[*#c*],[*#d*])
#let group(title,body)=block(width:100%,breakable:false,below:4.5mm)[
  #text(size:12pt,weight:"bold",title)
  #v(1.2mm)
  #body
]
#group("43.01   The seven SI defining constants (exact)",[
 #table(columns:(2.5fr,.65fr,2.1fr,1.3fr),inset:1.5mm,stroke:.4pt,
 tablehead("Quantity","Symbol","Value","Unit"),
 [Caesium-133 ground-state hyperfine transition frequency],[$Delta nu_"Cs"$],[9 192 631 770],[Hz],
 [Speed of light in vacuum],[$c$],[299 792 458],[m/s],
 [Planck constant],[$h$],[$6.626 070 15 times 10^(-34)$],[J s],
 [Elementary charge],[$e$],[$1.602 176 634 times 10^(-19)$],[C],
 [Boltzmann constant],[$k_B$],[$1.380 649 times 10^(-23)$],[J/K],
 [Avogadro constant],[$N_A$],[$6.022 140 76 times 10^23$],[mol⁻¹],
 [Luminous efficacy at 540 THz],[$K_"cd"$],[683],[lm/W])
])
#group("43.02   Derived constants from exact defining values",[
 #table(columns:(2.5fr,.65fr,2.1fr,1.3fr),inset:1.5mm,stroke:.4pt,
 tablehead("Quantity / relation","Symbol","Value","Unit"),
 [Reduced Planck constant $h/(2pi)$],[$ħ$],[$1.054 571 817 dots times 10^(-34)$],[J s],
 [Molar gas constant $N_A k_B$],[$R$],[8.314 462 618…],[J/(mol K)],
 [Faraday constant $N_A e$],[$F$],[96 485.332 12…],[C/mol],
 [Stefan–Boltzmann $2 pi^5 k_B^4/(15h^3 c^2)$],[$sigma$],[$5.670 374 419 dots times 10^(-8)$],[W/(m² K⁴)],
 [Magnetic flux quantum $h/(2e)$],[$Phi_0$],[$2.067 833 848 dots times 10^(-15)$],[Wb],
 [Von Klitzing constant $h/e^2$],[$R_K$],[25 812.807 45…],[$Omega$])
 #v(1.2mm)
 Ellipses indicate a truncated decimal expansion of an exactly defined quantity, not measurement uncertainty. Use the defining equation if more digits are needed.
])
#group("43.03   Selected measured or experimentally determined constants",[
 #table(columns:(2.5fr,.65fr,2.1fr,1.3fr),inset:1.5mm,stroke:.4pt,
 tablehead("Quantity","Symbol","CODATA 2022 value","Unit"),
 [Newtonian gravitational constant],[$G$],[$6.674 30(15) times 10^(-11)$],[m³/(kg s²)],
 [Vacuum magnetic permeability],[$mu_0$],[$1.256 637 061 27(20) times 10^(-6)$],[N/A²],
 [Vacuum electric permittivity],[$epsilon_0$],[$8.854 187 8188(14) times 10^(-12)$],[F/m],
 [Fine-structure constant],[$alpha$],[$7.297 352 5643(11) times 10^(-3)$],[1],
 [Electron mass],[$m_e$],[$9.109 383 7139(28) times 10^(-31)$],[kg],
 [Proton mass],[$m_p$],[$1.672 621 925 95(52) times 10^(-27)$],[kg],
 [Neutron mass],[$m_n$],[$1.674 927 500 56(85) times 10^(-27)$],[kg],
 [Atomic mass constant (1 u)],[$m_u$],[$1.660 539 068 92(52) times 10^(-27)$],[kg])
 #v(1.2mm)
 Parentheses give one standard uncertainty in the last displayed digits; e.g. $G=(6.67430 plus.minus 0.00015) times 10^(-11)$ m³/(kg s²). Since the 2019 SI revision, $mu_0$ and $epsilon_0$ are no longer exact; $epsilon_0=1/(mu_0 c^2)$.
])
#group("43.04   Conventional reference values (not local measured conditions)",[
 #table(columns:(2.5fr,.65fr,2.1fr,1.3fr),inset:1.5mm,stroke:.4pt,
 tablehead("Quantity","Symbol","Defined reference","Unit"),
 [Standard acceleration of gravity],[$g_n$],[9.806 65],[m/s²],
 [Standard atmosphere],[$p_"atm"$],[101 325],[Pa],
 [Standard-state pressure],[$p^∘$],[100 000],[Pa])
 #v(1.2mm)
 Ideal-gas molar volume $V_m=R T/p$: at 273.15 K and 100 kPa, $V_m approx 22.711$ L/mol; at 101.325 kPa, $V_m approx 22.414$ L/mol. State both temperature and pressure.
])
#v(1fr)
#page-footer([Sources: BIPM SI defining constants; NIST CODATA 2022, physics.nist.gov/constants.])
