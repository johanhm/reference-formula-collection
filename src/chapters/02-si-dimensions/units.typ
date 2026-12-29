#import "../../style/page.typ": page-header, page-footer, card
#page-header("FOUNDATIONS", "SI Units & Dimensions", "02A", "Quantity calculus · unit conversion · scaling")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("02.01","Scientific notation",[$ x=a times 10^n, quad 1<=abs(a)<10 $],
[For nonzero real $x$, integer $n$. Engineering notation uses an exponent divisible by three.],
[Prefix examples: $4.7 times 10^(-6)$ F = 4.7 µF; $2.3 times 10^6$ Pa = 2.3 MPa. Zero requires no normalized exponent.\
A logarithmic scale uses equal distances for equal ratios, not equal differences.]),
c("02.02","SI base quantities",[$ [Q]=L^a M^b T^c I^d Theta^e N^f J^g $],
[Here square brackets mean dimensions. Uppercase symbols in this panel denote dimensions, not unit symbols.],
[#table(columns:(1.6fr,1fr,1fr),inset:0.65mm,stroke:.35pt,
[Length],[L],[m], [Mass],[M],[kg], [Time],[T],[s], [Current],[I],[A], [Temperature],[$Theta$],[K], [Amount],[N],[mol], [Luminous intensity],[J],[cd])]),
c("02.03","SI derived mechanical units",[$ "N"="kg" dot "m"/"s"^2 $],
[Named units simplify products and ratios of coherent SI base units.],
[#table(columns:(1fr,1.3fr,1.3fr),inset:0.65mm,stroke:.35pt,
[Force],[N],[kg m/s²], [Pressure],[Pa],[N/m²], [Energy],[J],[N m], [Power],[W],[J/s], [Frequency],[Hz],[1/s])]),
c("02.04","SI derived electrical units",[$ "W"="V" dot "A" $],
[The ampere is a base unit; voltage, flux and resistance are derived.],
[#table(columns:(1.15fr,1fr,1.35fr),inset:0.65mm,stroke:.35pt,
[Charge],[C],[A s], [Voltage],[V],[W/A], [Resistance],[$Omega$],[V/A], [Capacitance],[F],[C/V], [Inductance],[H],[V s/A], [Magnetic flux],[Wb],[V s], [Flux density],[T],[Wb/m²])]),
c("02.05","Decimal prefixes",[$ 1 "km"=10^3 "m" $],
[Prefixes multiply units only; when a prefixed unit is squared or cubed, apply the power to its full multiplier.],
[#table(columns:(1fr,1.3fr,1fr,1.3fr),inset:.45mm,stroke:.35pt,[q/r],[−30, −27],[R/Q],[27, 30],
[y/z],[−24, −21],[Z/Y],[21, 24],[a/f],[−18, −15],[P/E],[15, 18],
[p/n],[−12, −9],[G/T],[9, 12],[µ/m],[−6, −3],[k/M],[3, 6],
[c/d],[−2, −1],[da/h],[1, 2])
#v(1mm)
$1 "cm"^3=10^(-6) "m"^3$.]),
c("02.06","Quantity conversion",[$ q=x u=x' u'; quad x'=x u/u' $],
[Multiply by conversion ratios equal to one. Affine scales require offsets, not just multipliers.],
[$90 "km/h"=25 "m/s"$.\
$1 "bar"=100 "kPa"$; $1 "L"=10^(-3) "m"^3$.\
$T / "K" = t / "°C" + 273.15$.\
Temperature intervals: 1 K and 1 °C have equal magnitude.]),
c("02.07","Dimensional homogeneity",[$ [a+b]=[a]=[b] $],
[Only like dimensions may be added, equated or compared. Arguments of elementary transcendental functions must be dimensionless.],
[$s=u t+(1/2)a t^2$: both terms are length.\
If $a$ is acceleration, $[a]=L T^(-2)$.\
A consistent dimension is necessary, not sufficient, for a correct physical formula (it cannot identify numerical factors).]),
c("02.08","Dimensionless groups",[$ F/(rho U^2 D^2), quad (rho U D)/mu $],
[Buckingham Pi theorem: $n$ variables whose dimension matrix has rank $r$ yield $n-r$ independent dimensionless products.],
[For drag $F$ depending only on density $rho$, speed $U$, length $D$ and viscosity $mu$, rank is three (M,L,T). Thus two groups: dimensionless force and Reynolds number. Geometry stays fixed. Different regimes need separate empirical relations.])
)
#page-footer([Source: BIPM SI Brochure (9th edition); see physical constants and conversions in chapter 43.])
