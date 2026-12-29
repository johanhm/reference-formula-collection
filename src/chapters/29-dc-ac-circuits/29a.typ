#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/29/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "DC circuits & transients", "29A", "Lumped elements · passive sign convention")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("29A-01", "Ohm & resistance", [$ V=R I, quad R=rho l/A $], [$R$ [Ω], $rho$ [Ω·m], $l$ [m], $A$ [m²]. Ohmic conductor, uniform temperature; power absorption $P=V I$ [W].], "29A-01", "Example: R = 2 Ω."),
  ec("29A-02", "KCL and KVL", [$ sum I_k=0, quad sum V_k=0 $], [Node currents signed entering; loop rises/drops signed consistently. Lumped quasi-static circuit; time-varying linked flux requires EMF included.], "29A-02", "KCL at top node; KVL around each loop."),
  ec("29A-03", "Series & parallel", [$ R_s=sum_i R_i, quad 1/R_p=sum_i 1/R_i $], [Series current common; parallel voltage common. Divider $V_2=V R_2/(R_1+R_2)$ only unloaded.], "29A-03", "Series divider; one current."),
  ec("29A-04", "Thévenin & Norton", [$ V_("th")=V_("oc"), quad I_("N")=I_("sc"), quad R_("th")=V_("oc")/I_("sc") $], [Linear two-terminal network; determine resistance with independent sources disabled and test source if dependent sources remain.], "29A-04", "Equivalent source with internal resistance."),
  ec("29A-05", "DC power transfer", [$ P_L=V_("th")^2 R_L/(R_("th")+R_L)^2 $], [Maximum at $R_L=R_("th")>0$; efficiency $R_L/(R_("th")+R_L)$. Matching maximizes power, not efficiency.], "29A-05", "Peak at load equal to source resistance."),
  ec("29A-06", "RC charging", [$ v_C (t)=V_f+(V_0-V_f)e^(-t/(R C)) $], [$i_C=C (dif v_C)/(dif t)$; time constant $tau=R C$ [s]. DC step, constant R,C; capacitor voltage continuous unless impulse current.], "29A-06", "Charging from zero; current decays."),
  ec("29A-07", "RL transient", [$ i_L (t)=I_f+(I_0-I_f)e^(-t R/L) $], [$v_L=L (dif i_L)/(dif t)$; $tau=L/R$ [s]. DC step, constant R,L; inductor current continuous absent impulse voltage.], "29A-07", "Current rises; inductor voltage decays."),
  ec("29A-08", "RLC natural response", [$ s^2+R/L s+1/(L C)=0, quad omega_0=1/sqrt(L C) $], [Series RLC; $alpha=R/(2L)$ [s⁻¹], $zeta=alpha/omega_0$. Under/critical/overdamped when $zeta<,=,>1$.], "29A-08", "Illustrative initial-state decay."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
