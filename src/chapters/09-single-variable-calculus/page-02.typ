#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Single-variable calculus", "09.02", "Integration and integral applications")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Fundamental theorem", [$ dif/(dif x) integral_a^x f(t) dif t=f(x) $], [
  $f$ continuous; definite integral is signed. \
  If upper/lower bounds depend on $x$: \
  $dif/(dif x) integral_(u(x))^(v(x)) f(t) dif t=f(v)v'-f(u)u'$.
  ], image("../../../assets/chapters/09/09.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Accumulated area of x² from 0]),
  card("02", "Substitution rule", [$ integral f(g(x))g'(x) dif x=integral f(u) dif u $], [
  $u=g(x)$ differentiable; change bounds $g(a),g(b)$. \
  E.g. $integral 2x e^(x^2) dif x=e^(x^2)+C$. \
  Chain rule in reverse.
  ], image("../../../assets/chapters/09/09.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Exponential substitution]),
  card("03", "Integration by parts", [$ integral u dif v=u v-integral v dif u $], [
  $u,v$ continuously differentiable. \
  Definite form: evaluate $u v$ at bounds. \
  E.g. $integral x e^x dif x=(x-1)e^x+C$.
  ], image("../../../assets/chapters/09/09.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Product rule reversed]),
  card("04", "Partial fractions", [$ 1/((x-a)(x-b))=(1/(a-b))(1/(x-a)-1/(x-b)) $], [
  Distinct real poles $a != b$; split proper rationals. \
  Repeated factor: terms $A_j/(x-a)^j$. \
  Irreducible quadratic: linear numerator.
  ], image("../../../assets/chapters/09/09.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Poles at x = 1 and x = 2]),
  card("05", "Improper integral", [$ integral_1^infinity x^(-p) dif x=1/(p-1), quad p>1 $], [
  Define unbounded integrals by one-sided limits. \
  At a finite singularity split the interval. \
  Each side must converge; cancellation is not enough.
  ], image("../../../assets/chapters/09/09.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Convergent and divergent tail areas]),
  card("06", "Area between curves", [$ A=integral_a^b abs(f(x)-g(x)) dif x $], [
  Split at intersections; do not cancel signed areas. \
  With cross section $S(x)$: $V=integral S(x) dif x$. \
  Rotate about x-axis: $S=pi(R^2-r^2)$.
  ], image("../../../assets/chapters/09/09.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Vertical strips between functions]),
  card("07", "Arc length & surface", [$ L=integral_a^b sqrt(1+y'^2) dif x $], [
  Smooth graph; parametric length $integral norm(r'(t)) dif t$. \
  Surface of revolution about x-axis: \
  $S=2pi integral_a^b abs(y) sqrt(1+y'^2) dif x$.
  ], image("../../../assets/chapters/09/09.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Infinitesimal arc element ds]),
  card("08", "Average & RMS", [$ overline(f)=1/(b-a) integral_a^b f dif x, quad f_(r m s)=sqrt(overline(f^2)) $], [
  Periodic signals: average over one period $T$. \
  For $f=A sin(omega t)$, $overline(f)=0$, $f_(r m s)=abs(A)/sqrt(2)$. \
  RMS has the same units as $f$.
  ], image("../../../assets/chapters/09/09.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Sine with ±RMS levels]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
