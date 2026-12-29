#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/28/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Magnetism & Maxwell", "28B", "Magnetostatic and time-varying fields")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("28B-01", "Lorentz force", [$ bold(F)=q (bold(E)+bold(v) times bold(B)) $], [$B$ [T], $v$ [m/s]. Magnetic force does no work; straight conductor $bold(F)=I bold(l) times bold(B)$.], "28B-01", "Positive charge, B into page; force upward."),
  ec("28B-02", "Magnetic field of currents", [$ B=mu I/(2 pi r), quad B=mu n I $], [First: infinite straight wire; second: long solenoid, $n=N/l$ [m⁻¹]. $B$ [T], $H=B/mu$ [A/m] for linear medium.], "28B-02", "Circular field around a straight wire."),
  ec("28B-03", "Magnetic flux", [$ Phi=integral_S bold(B) dot dif bold(A), quad nabla dot bold(B)=0 $], [$Phi$ [Wb]; uniform field $Phi=B A cos theta$. Closed surface net zero; no magnetic monopoles in classical EM.], "28B-03", "Closed magnetic flux paths."),
  ec("28B-04", "Faraday–Lenz law", [$ e=-N (dif Phi)/(dif t) $], [$e$ [V], linkage $lambda=N Phi$ [Wb-turn]. Minus sign: induced response opposes flux change under right-hand orientation.], "28B-04", "Sinusoidal flux → induced voltage in quadrature."),
  ec("28B-05", "Inductance & energy", [$ lambda=L I, quad W=1/2 L I^2, quad u_B=B^2/(2 mu) $], [Linear magnetic circuit, no saturation; $L$ [H]. Long solenoid $L=mu N^2 A/l$. Energy density [J/m³].], "28B-05", "Ideal coil links flux with N turns."),
  ec("28B-06", "Maxwell differential laws", [$ nabla times bold(E)=-partial_t bold(B), quad nabla times bold(H)=bold(J)+partial_t bold(D) $], [Together with $nabla dot bold(D)=rho_f$, $nabla dot bold(B)=0$. $J$ [A/m²]; displacement current preserves charge continuity.], "28B-06", "Ampère–Maxwell: displacement current in gap."),
  ec("28B-07", "Magnetic circuit", [$ cal(R)=l/(mu A), quad Phi=N I/cal(R) $], [Reluctance [A/Wb]; ideal uniform cross section, linear material, negligible leakage/fringing. Series reluctances add.], "28B-07", "Closed high-permeability core."),
  ec("28B-08", "EM propagation & power", [$ c=1/sqrt(mu epsilon), quad bold(S)=bold(E) times bold(H) $], [Uniform lossless medium, plane wave: $E/H=sqrt(mu/epsilon)$ [Ω], $S$ [W/m²]; vacuum $c=299792458$ m/s.], "28B-08", "In phase; fields mutually orthogonal in space."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
