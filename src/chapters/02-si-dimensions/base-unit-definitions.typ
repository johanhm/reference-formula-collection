#import "../../style/page.typ": page-header, page-footer, card
#page-header("FOUNDATIONS","The Seven SI Base Units","02B","Exact definitions since 20 May 2019 · realizations and history")
#let unit(n,title,formula,facts,fig,caption)=card(n,title,formula,facts,image("../../../assets/chapters/02/base-unit-"+fig+".svg",width:100%,height:32mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 unit("s", "Second · time", [$ Delta nu_"Cs"=9 192 631 770 "Hz" $],
 [Caesium-133 ground-state hyperfine transition, unperturbed. $1 "s"=9192631770/(Delta nu_"Cs")$: count that many reference periods. Hz = s⁻¹. Not a mechanical oscillation of the atom.],
 "second", [Once 1/86 400 of a mean solar day, then ephemeris time; atomic since 1967.]),
 unit("m", "Metre · length", [$ c=299792458 "m/s" $],
 [With the second already defined, $1 "m"=c dot (1 "s")/299792458$. The fixed speed of light determines the length; its numerical value is exact in SI, not a measured metre standard.],
 "metre", [1/10⁷ equator–pole meridian → bar (1889) → Kr-86 (1960) → light (1983).]),
 unit("kg", "Kilogram · mass", [$ h=6.62607015 times 10^(-34) "J" dot "s" $],
 [Since J·s = kg·m²·s⁻¹, $1 "kg"=h/(6.62607015 times 10^(-34) "m"^2 "s"^(-1))$. Kibble balance compares electrical and mechanical power; silicon-28 counting is another realization.],
 "kilogram", [The platinum–iridium prototype defined the kg from 1889 to 2019.]),
 unit("A", "Ampere · electric current", [$ e=1.602176634 times 10^(-19) "C" $],
 [C = A·s. $1 "A"=e/(1.602176634 times 10^(-19) "s")$. Current is charge crossing a section per unit time; 1 A ≈ 6.24 × 10¹⁸ elementary charges/s.],
 "ampere",[The previous definition used force between parallel conductors.]),
 unit("K", "Kelvin · thermodynamic temperature", [$ k_B=1.380649 times 10^(-23) "J/K" $],
 [$1 "K"=(1.380649 times 10^(-23) "J")/k_B$. A change of 1 K changes the energy scale $k_B T$ by that exact energy. Kelvin is not itself energy. No degree sign; 0 °C = 273.15 K.],
 "kelvin",[Formerly tied to 1/273.16 of water's triple-point temperature.]),
 unit("mol", "Mole · amount of substance", [$ N_A=6.02214076 times 10^23 "mol"^(-1) $],
 [$1 "mol"=(6.02214076 times 10^23)/N_A$. A mole is a count scale: exactly that many specified entities, independent of mass. Amount $n=N/N_A$. Specify the entity.],
 "mole",[Formerly linked to atoms in 0.012 kg of carbon-12.]),
 unit("cd", "Candela · luminous intensity", [$ K_"cd"=683 "lm/W" quad (540 times 10^12 "Hz") $],
 [lm = cd·sr, W = kg·m²·s⁻³. At the specified frequency, $1 "cd"=K_"cd" dot (1 "W/sr")/683$: luminous intensity in a given direction, not total light output.],
 "candela",[Flame and blackbody standards preceded the radiant-power definition.]),
 unit("SI", "Why the definitions are not circular", [$ c = 299792458 (1 "m")/(1 "s") $],
 [The symbols m and s name unit scales, not unknown measurements. First fix s by $Delta nu_"Cs"$; then solve for m from fixed $c$. Similarly h defines kg using m and s. Constants are exact; realizations have uncertainty.],
 "dependency",[The seven SI defining constants jointly set every coherent unit; see 43A.])
)
#page-footer([Source: BIPM SI Brochure (9th edition), §2 and historical perspectives; NIST SI Base Units.])
