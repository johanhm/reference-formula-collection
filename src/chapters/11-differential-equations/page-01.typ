#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Differential equations", "11.01", "Ordinary differential equations")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Initial-value problem", [$ y'=f(t,y), quad y(t_0)=y_0 $], [
  Continuous $f$ and locally Lipschitz in $y$: local unique solution. \
  Order = highest derivative; linear iff unknowns appear linearly. \
  Autonomous if no explicit $t$.
  ], image("../../../assets/chapters/11/11.01.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Exponential trajectories for different initial states]),
  card("02", "Separable ODE", [$ y'=g(t)h(y) => integral (dif y)/(h(y))=integral g(t) dif t $], [
  Valid where $h(y)!=0$; also check equilibrium roots. \
  Example logistic: $y'=r y(1-y/K)$. \
  $y=K/(1+A e^(-r t))$, $A=K/y_0-1$.
  ], image("../../../assets/chapters/11/11.01.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Logistic growth: r=1, K=1, y₀=.1]),
  card("03", "First-order linear ODE", [$ y'+p(t)y=q(t), quad mu=e^(integral p dif t) $], [
  Integrating factor: $(mu y)'=mu q$. \
  $y=mu^(-1) (integral mu q dif t+C)$. \
  Continuous $p,q$ on the interval.
  ], image("../../../assets/chapters/11/11.01.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [y′ + y = 1 approaches equilibrium]),
  card("04", "Exact equation", [$ M(x,y) dif x+N(x,y) dif y=0, quad M_y=N_x $], [
  On a simply connected region with continuous partials. \
  Find $U$ such that $U_x=M$, $U_y=N$. \
  Implicit solution is $U(x,y)=C$.
  ], image("../../../assets/chapters/11/11.01.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [U=x²+y²: solution curves]),
  card("05", "Homogeneous constant-coefficient", [$ a y''+b y'+c y=0, quad a r^2+b r+c=0 $], [
  Distinct real roots: $C_1 e^(r_1 t)+C_2 e^(r_2 t)$. \
  Repeated: $(C_1+C_2 t)e^(r t)$. \
  Complex $alpha plus.minus i beta$: $e^(alpha t) (A cos beta t+B sin beta t)$.
  ], image("../../../assets/chapters/11/11.01.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Examples of stable characteristic roots]),
  card("06", "Forced response & superposition", [$ L[y]=q, quad y=y_h+y_p $], [
  $L$ linear differential operator; $L[y_h]=0$. \
  For forcing $q=A e^(s t)$, try $y_p=B e^(s t)$. \
  If resonance, multiply ansatz by $t^m$ (root multiplicity).
  ], image("../../../assets/chapters/11/11.01.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Transient plus sinusoidal steady response]),
  card("07", "State-space linear dynamics", [$ x'=A x+B u, quad y=C x+D u $], [
  Constant $A$: $x(t)=e^(A t)x_0+integral_0^t e^(A(t-tau))B u(tau)dif tau$. \
  Continuous-time asymptotic stability iff all eigenvalues of $A$ have negative real part.
  ], image("../../../assets/chapters/11/11.01.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Input, state and output dynamics]),
  card("08", "Phase plane & local stability", [$ x'=f(x), quad f(x_*)=0, quad delta x'=J_f (x_*) delta x $], [
  Linearize near equilibrium. \
  All eigenvalue real parts negative: locally asymptotically stable. \
  Any positive real part: unstable; zeros inconclusive.
  ], image("../../../assets/chapters/11/11.01.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Stable node: x′=−x, y′=−2y]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
