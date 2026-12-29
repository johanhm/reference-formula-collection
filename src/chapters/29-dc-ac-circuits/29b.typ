#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/29/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "AC circuits & power", "29B", "Sinusoidal steady state · RMS phasors")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("29B-01", "Sinusoid and RMS", [$ v(t)=sqrt(2) V_("rms") cos(omega t+phi), quad omega=2 pi f $], [$f$ [Hz], $omega$ [rad/s]. General RMS: $sqrt(1/T integral_0^T v^2 dif t)$; sinusoidal peak = √2 RMS.], "29B-01", "Peak-normalized sine; RMS = 0.707 peak."),
  ec("29B-02", "Complex impedance", [$ Z_R=R, quad Z_L=j omega L, quad Z_C=1/(j omega C) $], [$j^2=-1$; $Z=V/I$ [Ω] with common frequency and linear time-invariant elements. Admittance $Y=1/Z$ [S].], "29B-02", "Series impedance: real R, imaginary X."),
  ec("29B-03", "Phasors & phase", [$ Z=R+j X=abs(Z) e^(j theta), quad theta=arg V-arg I $], [RMS complex amplitudes with $e^(j omega t)$ convention. Inductive load $X>0$ (I lags); capacitive $X<0$ (I leads).], "29B-03", "Example: leading current (capacitive)."),
  ec("29B-04", "Series resonance", [$ omega_0=1/sqrt(L C), quad Q=omega_0 L/R $], [$Z=R+j(omega L-1/(omega C))$. Resonance cancels reactance; half-power bandwidth $Delta omega=R/L$ for series RLC.], "29B-04", "Example: Q=2; current peaks at resonance."),
  ec("29B-05", "Complex power", [$ cal(S)=V I^*=P+j Q, quad abs(cal(S))=V_("rms") I_("rms") $], [$P$ [W], $Q$ [var], $abs(cal(S))$ [VA]; $P=V I cos theta$, $Q=V I sin theta$. Passive sign convention.], "29B-05", "Inductive complex power triangle."),
  ec("29B-06", "Power factor correction", [$ Q_C=P(tan theta_1-tan theta_2), quad C=Q_C/(omega V^2) $], [Single-phase shunt capacitor, sinusoidal RMS V; $Q_C$ is positive magnitude. Unity power factor target $theta_2=0$.], "29B-06", "Shunt capacitor supplies leading current."),
  ec("29B-07", "Balanced three-phase", [$ P=sqrt(3) V_L I_L cos theta, quad Q=sqrt(3) V_L I_L sin theta $], [RMS line voltage/current; Y: $V_L=sqrt(3)V_p$, $I_L=I_p$; Δ: $V_L=V_p$, $I_L=sqrt(3) I_p$.], "29B-07", "Balanced phase voltages spaced 120°."),
  ec("29B-08", "Frequency response: RC", [$ H(j omega)=1/(1+j omega R C), quad f_c=1/(2 pi R C) $], [Unloaded RC low-pass; gain $20 log_10 abs(H)$ [dB], cutoff −3.01 dB; phase $-arctan(omega R C)$.], "29B-08", "First-order low-pass magnitude."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
