#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Single-variable calculus", "09.01", "Differentiation and local models")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Differentiation rules", [$ (u/v)'=(u'v-u v')/v^2, quad (f compose g)'=f'(g)g' $], [
  $v != 0$; all functions differentiable. \
  Log rule: $(ln u)'=u'/u$ for $u>0$. \
  $(a^x)'=a^x ln a$, $a>0$.
  ], image("../../../assets/chapters/09/09.01.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Derivative of square]),
  card("02", "Inverse & implicit derivatives", [$ (f^(-1))'(y)=1/(f'(x)), quad y'=-F_x/F_y $], [
  Inverse rule: $y=f(x)$, $f'(x) != 0$. \
  Implicit curve: $F(x,y)=0$, $F_y != 0$. \
  E.g. $x^2+y^2=1$: $y'=-x/y$.
  ], image("../../../assets/chapters/09/09.01.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Implicit unit circle]),
  card("03", "Mean value theorem", [$ f'(c)=(f(b)-f(a))/(b-a), quad a<c<b $], [
  Continuous on $[a,b]$ and differentiable on $(a,b)$. \
  Rolle: equal endpoints imply $f'(c)=0$. \
  Consequence: $f'>0$ implies increasing.
  ], image("../../../assets/chapters/09/09.01.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Parabolic secant and parallel tangent]),
  card("04", "Extrema & curvature", [$ f'(x_*)=0, quad f''(x_*)>0 => min $], [
  Interior smooth extrema require stationarity; not sufficient. \
  $f''<0$ implies local maximum at stationary point. \
  Check endpoints and nondifferentiable points.
  ], image("../../../assets/chapters/09/09.01.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Second derivative test at stationary points]),
  card("05", "Taylor approximation", [$ f(a+h)=sum_(k=0)^n f^((k))(a) h^k/k!+R_n $], [
  If $f$ is $n+1$ times differentiable: \
  $R_n=f^((n+1))(xi)h^(n+1)/(n+1)!$. \
  $xi$ lies between $a$ and $a+h$.
  ], image("../../../assets/chapters/09/09.01.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Local expansion of exponential]),
  card("06", "Linearization & differentials", [$ Delta f approx dif f=f'(a) Delta x $], [
  For small input increment $Delta x$. \
  Relative sensitivity: $S=(x f'(x))/(f(x))$, $f != 0$. \
  Then $Delta f/f approx S Delta x/x$.
  ], image("../../../assets/chapters/09/09.01.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Linearization at x = 1]),
  card("07", "L’Hôpital theorem", [$ lim f(x)/g(x)=lim (f'(x))/(g'(x)) $], [
  Only $0/0$ or $infinity/infinity$ forms; differentiable punctured neighborhood. \
  $g' != 0$ and derivative-ratio limit exists. \
  Not a rule for arbitrary quotients.
  ], image("../../../assets/chapters/09/09.01.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Removable limit: sin x / x → 1]),
  card("08", "Arc curvature", [$ kappa=abs(y'')/(1+y'^2)^(3/2), quad R=1/kappa $], [
  Graph $y(x)$ twice differentiable; $x$ is regular. \
  Curvature is inverse local radius. \
  Dimension $[kappa]=L^(-1)$; straight line has zero.
  ], image("../../../assets/chapters/09/09.01.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Parabola and magnitude of curvature]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
