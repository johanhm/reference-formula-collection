#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/33/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Feedback control", "33A", "Dynamic systems · feedback and stability")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("33A-01", "State-space model", [$ dot(bold(x))=A bold(x)+B bold(u), quad bold(y)=C bold(x)+D bold(u) $], [Continuous LTI model; states/inputs/outputs with physical units. $G(s)=C(s I-A)^(-1)B+D$ for zero initial state.], "33A-01", "State dynamics and measured output map."),
  ec("33A-02", "Feedback sensitivity", [$ T=G C/(1+G C), quad S=1/(1+G C), quad S+T=1 $], [SISO unity negative feedback; C controller, G plant. Closed-loop characteristic $1+G C=0$. Stable interconnection required.], "33A-02", "Reference r, tracking error, control, output y."),
  ec("33A-03", "First-order step", [$ G(s)=K/(tau s+1), quad y(t)=K(1-e^(-t/tau)) $], [Unit step, zero initial state, $tau>0$ [s]. 63.2% at τ; 2% settling about 4τ. DC gain K.], "33A-03", "Stable first-order unit-step response."),
  ec("33A-04", "Second-order response", [$ G(s)=omega_n^2/(s^2+2 zeta omega_n s+omega_n^2) $], [Canonical no-zero normalized system. For $0<zeta<1$: $M_p=e^(-pi zeta/sqrt(1-zeta^2))$; $t_s approx 4/(zeta omega_n)$ (2%).], "33A-04", "Unit step: underdamped vs critically damped."),
  ec("33A-05", "Stability and poles", [$ "continuous:" Re(s_i)<0, quad "discrete:" abs(z_i)<1 $], [Finite-dimensional asymptotic stability requires all system eigenvalues strictly in indicated region; transfer poles alone may hide internal modes.], "33A-05", "Stable continuous left-half-plane poles."),
  ec("33A-06", "PID control", [$ u=K_p e+K_i integral e dif t+K_d (dif e)/(dif t) $], [Parallel ideal form. Use filtered derivative, anti-windup for saturation, sample-aware discrete implementation. Gains depend on physical units.], "33A-06", "PID as controller C(s) in unity feedback."),
  ec("33A-07", "Gain & phase margins", [$ P M=180 degree+arg L(j omega_c), quad G M=1/abs(L(j omega_p)) $], [$L=C G$ open loop; $abs(L(j omega_c))=1$, phase −180° at $omega_p$. Multiple crossings require full Nyquist analysis.], "33A-07", "Gain crossover where curve meets 0 dB."),
  ec("33A-08", "Controllability/observability", [$ op("rank")([B, A B, dots, A^(n-1)B])=n $], [Observable iff $op("rank")([C; C A; dots; C A^(n-1)])=n$ (vertical stack). Finite-dimensional LTI with state dimension n.], "33A-08", "Input influences state; output reveals state."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
