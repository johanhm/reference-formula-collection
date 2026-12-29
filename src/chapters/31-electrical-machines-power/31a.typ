#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/31/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Electrical machines", "31A", "Magnetic conversion · speed and torque")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("31A-01", "Mechanical power", [$ P_m=T omega_m, quad omega_m=2 pi n/60 $], [$T$ [N·m], $n$ [rpm], $omega_m$ [rad/s], $P$ [W]. Efficiency $eta=P_("out")/P_("in")$; include electrical/mechanical loss.], "31A-01", "Constant torque: mechanical power ∝ speed."),
  ec("31A-02", "Transformer ideal ratios", [$ V_1/V_2=N_1/N_2=I_2/I_1, quad Z_1=(N_1/N_2)^2 Z_2 $], [Sinusoidal ideal transformer, RMS magnitudes, polarity per dot convention. Neglect leakage, magnetizing current and losses.], "31A-02", "Common magnetic flux links primary and secondary."),
  ec("31A-03", "Transformer EMF & core", [$ V_("rms")=4.44 f N Phi_("max") $], [Sinusoidal core flux; $Phi_("max")$ [Wb]. Excess V/f causes saturation; hysteresis and eddy currents dissipate power.], "31A-03", "Illustrative single-valued saturation curve (not hysteresis)."),
  ec("31A-04", "DC machine", [$ E=k_e omega_m, quad T=k_t I_a, quad V=E+R_a I_a $], [Constant flux PM or separately excited motor; DC steady state, neglect brush loss. Coherent SI $k_e=k_t$ numerically.], "31A-04", "Fixed voltage, ideal linear torque-speed characteristic."),
  ec("31A-05", "Rotating magnetic field", [$ n_s=120 f/P, quad omega_s=2 pi f/p $], [$P$ poles, $p=P/2$ pole pairs; synchronous mechanical speed n [rpm], f [Hz]. Balanced sinusoidal stator currents.], "31A-05", "Idealized two-pole cross-section."),
  ec("31A-06", "Induction machine slip", [$ s=(n_s-n)/n_s, quad f_r=abs(s) f $], [Rotor frequency [Hz], motoring $0<s<1$, synchronous $s=0$, generating $s<0$. Air-gap power rotor loss $s P_g$ in motoring.], "31A-06", "Approximate torque-slip, peak at s=0.2."),
  ec("31A-07", "PMSM torque (dq frame)", [$ T_e=3/2 p[psi_f i_q+(L_d-L_q)i_d i_q] $], [Peak-valued dq currents, sinusoidal flux, rotor-oriented reference, p pole pairs; ψ [Wb], L [H]. Surface PM: $L_d approx L_q$.], "31A-07", "Current vector resolved into rotor d and q axes."),
  ec("31A-08", "Electrical drive limits", [$ J (dif omega_m)/(dif t)=T_e-T_L-B omega_m $], [Inertia [kg·m²], damping B [N·m·s/rad]. Current-limited constant torque; voltage-limited flux weakening often constant power.], "31A-08", "Ideal torque and power envelope."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
