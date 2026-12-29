#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Fourier, Laplace & Z transforms", "12.02", "Operational transforms and discrete systems")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Unilateral Laplace transform", [$ F(s)=integral_0^infinity f(t)e^(-s t)dif t $], [
  $s=sigma+i omega$; region of convergence matters. \
  $f$ piecewise continuous of exponential order suffices. \
  Causal step $u(t)$: $cal(L){u}=1/s$ for $Re(s)>0$.
  ], image("../../../assets/chapters/12/12.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Real exponential weighting]),
  card("02", "Common Laplace pairs", [$ 1 -> 1/s, quad t^n -> n!/s^(n+1), quad e^(a t) -> 1/(s-a) $], [
  Causal $t>=0$; $n$ nonnegative integer. \
  $sin(omega t) -> omega/(s^2+omega^2)$. \
  $cos(omega t) -> s/(s^2+omega^2)$.
  ], image("../../../assets/chapters/12/12.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Step and exponential-decay transforms along real s]),
  card("03", "Laplace derivative rules", [#text(size: 10.5pt)[$ cal(L){f'}=s F-f(0^+), quad cal(L){f''}=s^2 F-s f(0^+)-f'(0^+) $]], [
  For ordinary causal functions with suitable smoothness. \
  Integral from zero: $cal(L){integral_0^t f}=F/s$. \
  Thus differential equations become algebraic.
  ], image("../../../assets/chapters/12/12.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Transform, solve, invert]),
  card("04", "Inverse & transfer function", [$ G(s)=Y(s)/U(s), quad y=h*u, quad h=cal(L)^(-1){G} $], [
  Zero initial state; linear time-invariant system. \
  Rational partial fractions recover time-domain modes. \
  Continuous stable causal rational LTI: poles strictly left half-plane.
  ], image("../../../assets/chapters/12/12.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Stable poles to left of imaginary axis]),
  card("05", "Initial & final value theorems", [$ f(0^+)=lim_(s->infinity) s F(s), quad f(infinity)=lim_(s->0) s F(s) $], [
  Initial theorem assumes finite initial value, no impulses. \
  Final theorem requires all poles of $s F(s)$ in open left half-plane. \
  Do not use for sustained oscillation or instability.
  ], image("../../../assets/chapters/12/12.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [First-order step tends to finite final value]),
  card("06", "Z transform & ROC", [$ X(z)=sum_(n=-infinity)^infinity x[n] z^(-n) $], [
  Causal sequence: sum from $n=0$. \
  $a^n u[n] -> z/(z-a)$; ROC $abs(z)>abs(a)$. \
  DTFT exists on unit circle if included in ROC.
  ], image("../../../assets/chapters/12/12.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Pole within unit circle for |a| below 1]),
  card("07", "Difference equations", [$ y[n]-a y[n-1]=b x[n], quad H(z)=b/(1-a z^(-1)) $], [
  Zero initial conditions, causal response: $h[n]=b a^n u[n]$. \
  Unit delay: multiplication by $z^(-1)$. \
  Stability iff $abs(a)<1$ in this first-order case.
  ], image("../../../assets/chapters/12/12.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [First-order discrete decaying impulse response]),
  card("08", "Continuous to discrete mapping", [$ z=e^(s T), quad s=(2/T)(1-z^(-1))/(1+z^(-1)) $], [
  First relation maps sampled exponential modes. \
  Second is bilinear transform, not identical mapping. \
  Stable half-plane maps inside unit circle; frequency warping.
  ], image("../../../assets/chapters/12/12.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Left half-plane maps inside unit disk]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
