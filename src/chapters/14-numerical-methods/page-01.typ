#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Numerical methods & optimization", "14.01", "Errors, roots, interpolation and quadrature")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Absolute & relative error", [$ e=hat(x)-x, quad e_(r e l)=abs(e)/abs(x) $], [
  Relative error only defined for nonzero reference. \
  Floating-point rounding: $op("fl")(x)=x(1+delta)$, $abs(delta)<=u$. \
  Normal range and round-to-nearest; $u=2^(-53)$ in binary64.
  ], image("../../../assets/chapters/14/14.01.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Illustrative rounding to nearest quarter]),
  card("02", "Conditioning", [$ kappa_f (x)=abs((x f'(x))/(f(x))) $], [
  Scalar relative local conditioning ($x,f(x)!=0$). \
  For nonsingular matrix: $kappa(A)=norm(A) norm(A^(-1))$. \
  Large κ amplifies input perturbations; distinct from algorithmic stability.
  ], image("../../../assets/chapters/14/14.01.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Large absolute sensitivity near a reciprocal pole]),
  card("03", "Bisection", [$ c=(a+b)/2, quad f(a) f(b)<0 $], [
  Continuous $f$: root bracket. Keep subinterval with sign change. \
  After $n$ halvings width $=(b-a)/2^n$. \
  Midpoint error ≤ half bracket width.
  ], image("../../../assets/chapters/14/14.01.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Sign change bracket for x²−2]),
  card("04", "Newton & secant", [$ x_(n+1)=x_n-(f(x_n))/(f'(x_n)) $], [
  Near simple root with smooth $f$, Newton quadratic. \
  Secant replaces derivative by two-point slope. \
  Requires nonzero slope; convergence not global.
  ], image("../../../assets/chapters/14/14.01.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Newton step from x₀=2]),
  card("05", "Linear interpolation", [$ p(x)=y_0+(y_1-y_0)(x-x_0)/(x_1-x_0) $], [
  Distinct nodes, extrapolation less reliable. \
  Error $f(x)-p(x)=f''(xi)(x-x_0)(x-x_1)/2$. \
  Splines use piecewise polynomials for smoothness.
  ], image("../../../assets/chapters/14/14.01.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Secant interpolation of quadratic]),
  card("06", "Finite differences", [$ f'(x) approx (f(x+h)-f(x-h))/(2h) $], [
  Central difference truncation $O(h^2)$ for smooth $f$. \
  Forward difference $O(h)$; second derivative \
  $(f(x+h)-2f(x)+f(x-h))/h^2$: $O(h^2)$.
  ], image("../../../assets/chapters/14/14.01.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Centered slope from two samples]),
  card("07", "Trapezoid & midpoint", [$ T_n=h[(f(a)+f(b))/2+sum_(k=1)^(n-1) f(a+k h)] $], [
  $h=(b-a)/n$; smooth $f$: global error $O(h^2)$. \
  Midpoint: $M_n=h sum f(a+(k+.5)h)$, $k=0,...,n-1$. \
  Errors depend on second derivative bounds.
  ], image("../../../assets/chapters/14/14.01.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Piecewise trapezoids approximate area]),
  card("08", "Simpson’s rule", [$ S=(h/3)[f_0+4 f_1+2 f_2+...+4 f_(n-1)+f_n] $], [
  Even $n$, h=(b−a)/n; equally spaced nodes. \
  Composite error $O(h^4)$ for continuous fourth derivative. \
  Exact for polynomials of degree at most 3.
  ], image("../../../assets/chapters/14/14.01.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Quadratic integrated exactly through three nodes]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
