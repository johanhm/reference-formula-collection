#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/34/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("CHEMISTRY","Chemistry & Electrochemistry","34","Stoichiometry · solutions · electrochemical cells")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("01", "Stoichiometry", [$ n_i=n_(i,0)+nu_i xi $], [Signed stoichiometric number $nu_i$: negative for a reactant, positive for a product. Reaction extent $xi$ in mol. Atom and charge balances must hold.], "stoichiometry", [Balanced example: hydrogen and oxygen to water]),
 fcard("02", "Molar concentration", [$ c=n/V, quad n=m/M $], [Amount $n$ in mol, mass $m$, molar mass $M$. SI concentration mol/m³; mol/L is common. Dilution: $c_1 V_1=c_2 V_2$ if solute is conserved.], "concentration", [One mole diluted into different volumes]),
 fcard("03", "Gibbs reaction energy", [$ Delta G=Delta H-T Delta S $], [At constant temperature and pressure, a spontaneous direction lowers system Gibbs energy. Quantities must refer to the same amount of reaction.], "gibbs", [Illustration: fixed enthalpy, varying entropy term]),
 fcard("04", "Chemical equilibrium", [$ Delta_r G=R T ln(Q/K) $], [Reaction quotient $Q$ uses dimensionless activities; $K$ is equilibrium value at temperature $T$. Forward reaction favored if $Q<K$.], "equilibrium", [Change of reaction energy about equilibrium]),
 fcard("05", "Acid–base chemistry", [$ "pH"=-log_10 a_("H"^+) $], [Hydrogen-ion activity is dimensionless. In dilute ideal solutions activity approximates concentration relative to standard state. At 25 °C pure water is near pH 7.], "ph", [Hydrogen-ion activity from 10⁻¹⁰ to 1]),
 fcard("06", "First-order kinetics", [$ c(t)=c_0 e^(-k t), quad t_(1/2)=(ln 2)/k $], [First-order rate law $(dif c)/(dif t)=-k c$ with constant $k$ [s⁻¹]. For chemical reaction rate constants, temperature and mechanism matter.], "kinetics", [Concentration decay for a first-order reaction]),
 fcard("07", "Nernst equation", [$ E=E^circle-(R T)/(z F) ln Q $], [Reversible cell potential; $z$ electrons transferred, $F$ Faraday constant, $Q$ dimensionless. Use balanced overall reaction; activities, not raw concentrations.], "nernst", [Example: 298.15 K, one electron transferred]),
 fcard("08", "Faraday's law", [$ n_e=Q_e/F, quad m=(M I t)/(z F) $], [Charge $Q_e=I t$ for constant current. Mass formula assumes 100% current efficiency and a single $z$-electron process. $F=N_A e$.], "faraday", [Electron amount at a constant 1 A]),
)
#page-footer([See chapter conditions and reference index; plotted examples are explanatory, not engineering design data.])
