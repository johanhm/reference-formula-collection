#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/30/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Semiconductor devices", "30A", "Device equations · low-frequency bias models")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("30A-01", "Carrier conductivity", [$ sigma=q(n mu_n+p mu_p), quad rho=1/sigma $], [$sigma$ [S/m], $q=1.602176634 times 10^(-19)$ C, concentrations [m⁻³], mobility [m²/(V·s)]. Low-field drift.], "30A-01", "One carrier dominates; mobility constant."),
  ec("30A-02", "Intrinsic and doped material", [$ n p=n_i^2, quad n-p=N_D^+-N_A^- $], [Thermal equilibrium, nondegenerate material, charge neutrality. $n,p,n_i$ [m⁻³]; donor/acceptor ion densities.], "30A-02", "Doping sets majority-carrier type."),
  ec("30A-03", "PN junction diode", [$ I=I_S dot (e^(V/(eta V_T))-1), quad V_T=(k T)/q $], [Ideal Shockley equation, $V_T approx 25.9$ mV at 300 K. $eta$ ideality factor; neglect breakdown/series resistance.], "30A-03", "Ideal diode forward exponential and reverse saturation."),
  ec("30A-04", "Diode small-signal model", [$ r_d=eta V_T/(I_D+I_S) approx eta V_T/I_D $], [$r_d$ [Ω], forward-biased with $I_D >> I_S$. Differential—not static V/I. Include series resistance at high current.], "30A-04", "Anode to cathode; forward current."),
  ec("30A-05", "BJT bias and gain", [$ I_C approx I_S e^(V_(B E)/V_T), quad I_C approx beta I_B $], [NPN forward active, reverse-biased BC junction. $g_m=I_C/V_T$ [S], $r_pi=beta/g_m$ [Ω]. β varies with device and bias.], "30A-05", "NPN symbol: emitter arrow out."),
  ec("30A-06", "MOSFET regions", [$ I_D=k[(V_(G S)-V_(T H))V_(D S)-V_(D S)^2/2] $], [Long-channel NMOS, triode when $0<=V_(D S)<V_(G S)-V_(T H)$. $k=mu_n C_("ox") W/L$ [A/V²]; cutoff below threshold.], "30A-06", "Ideal triode to saturation output curves."),
  ec("30A-07", "MOSFET saturation", [$ I_D=1/2 k (V_(G S)-V_(T H))^2, quad g_m=k V_("ov") $], [Long-channel NMOS, $V_(D S)>=V_("ov")>0$. Neglect channel-length modulation; practical finite $r_o approx 1/(lambda I_D)$.], "30A-07", "Insulated gate controls channel conduction."),
  ec("30A-08", "Bias, gain and thermal", [$ A_v approx -g_m (R_D parallel r_o), quad T_j=T_a+P_D R_(theta J A) $], [Common-source, source AC grounded, small-signal. Steady thermal model; resistance [K/W], dissipation [W].], "30A-08", "Linearize around quiescent operating point."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
