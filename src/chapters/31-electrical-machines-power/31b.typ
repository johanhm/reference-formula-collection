#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/31/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Power systems", "31B", "AC networks · energy · transmission")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("31B-01", "Power and energy", [$ E=integral P dif t, quad 1 "kWh"=3.6 "MJ" $], [Power [W]; energy [J]. Mean power = energy divided by duration. Meter energy use in kWh; peak demand distinct.], "31B-01", "Area under load profile gives kWh."),
  ec("31B-02", "Balanced system bases", [$ I_b=S_b/(sqrt(3) V_b), quad Z_b=V_b^2/S_b $], [Three-phase aggregate apparent power base and line-line voltage base. Per unit $x_("pu")=x/x_b$; bases must be consistent across transformer.], "31B-02", "Balanced 120° voltage phasors."),
  ec("31B-03", "Line transfer & losses", [$ Delta V approx I(R cos theta+X sin theta), quad P_("loss")=3 I^2 R $], [Per-phase impedance, balanced load, small voltage drop; line-line drop ≈√3 per-phase drop. I RMS [A], R,X [Ω].], "31B-03", "Short-line equivalent per phase."),
  ec("31B-04", "Lossless power-angle", [$ P_("3ph")=3 V_s V_r/X sin delta $], [Per-phase RMS magnitudes, pure series reactance, balanced steady state; $delta=angle V_s-angle V_r$. Peak at 90° in ideal model.], "31B-04", "Lossless line steady transfer characteristic."),
  ec("31B-05", "Power flow nodal equation", [$ I_i=sum_j Y_(i j) V_j, quad S_i=V_i I_i^* $], [Complex bus injections; network Y matrix in siemens, per-phase or consistent per-unit conventions. PQ/PV/slack buses.], "31B-05", "Two interconnected buses and injections."),
  ec("31B-06", "Symmetrical components", [$ V_0=(V_a+V_b+V_c)/3, quad V_1=(V_a+a V_b+a^2 V_c)/3 $], [$a=e^(j 2pi/3)$; $V_2=(V_a+a^2 V_b+a V_c)/3$. Decompose any unbalanced phasor set into zero/positive/negative sequence.], "31B-06", "Positive-sequence balanced set."),
  ec("31B-07", "Fault current estimate", [$ I_("sc")=V_("th")/Z_("th"), quad S_("sc")=sqrt(3)V_L abs(I_("sc")) $], [Balanced bolted 3-phase fault, per-phase pre-fault Thévenin voltage and impedance. RMS symmetrical current; DC offset not included.], "31B-07", "Simplified symmetrical fault equivalent."),
  ec("31B-08", "Power electronics in grid", [$ eta=P_("out")/P_("in"), quad P_("loss")=P_("in")-P_("out") $], [Measure real power at terminals, use steady-state averaged values. Energy balance includes stored energy during transients.], "31B-08", "Back-to-back AC/DC/AC power conversion."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
