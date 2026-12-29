#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Multivariable & vector calculus", "10.01", "Partial derivatives, geometry and integrals")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Partial derivatives", [$ f_x=lim_(h->0) ((f(x+h,y)-f(x,y))/h) $], [
  Hold other coordinates fixed. \
  If second partials continuous near point: $f_(x y)=f_(y x)$. \
  E.g. $f=x^2+y^2$: $f_x=2x$.
  ], image("../../../assets/chapters/10/10.01.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Sections of z = x² + y²]),
  card("02", "Gradient & directional derivative", [$ nabla f=(f_x,f_y,f_z), quad D_u f=nabla f dot u $], [
  $u$ unit direction; differentiability required. \
  Maximum slope is $norm(nabla f)$ along gradient. \
  Gradient normal to regular level surface.
  ], image("../../../assets/chapters/10/10.01.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Gradient field of (x²+y²)/2]),
  card("03", "Total differential & chain rule", [$ dif f=sum_i f_(x_i) dif x_i, quad (dif f)/(dif t)=nabla f dot r'(t) $], [
  Smooth composition $f(r(t))$. \
  Vector-valued map: $J_(i j)=(partial y_i)/(partial x_j)$. \
  Chain rule $J_(g compose f)=J_g J_f$.
  ], image("../../../assets/chapters/10/10.01.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Chain of coordinate dependencies]),
  card("04", "Hessian & stationary points", [$ H_(i j)=(partial^2 f)/(partial x_i partial x_j), quad nabla f=0 $], [
  At stationary point, positive definite $H$: min. \
  Negative definite: max; indefinite: saddle. \
  For 2D use $D=f_(x x) f_(y y)-f_(x y)^2$.
  ], image("../../../assets/chapters/10/10.01.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Contour lines of positive definite quadratic]),
  card("05", "Lagrange multipliers", [$ nabla f=lambda nabla g, quad g(x)=c $], [
  Constrained stationary extrema on smooth regular constraint. \
  Require $nabla g != 0$. For multiple constraints: \
  $nabla f=sum_i lambda_i nabla g_i$.
  ], image("../../../assets/chapters/10/10.01.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Level curve tangent to constraint]),
  card("06", "Double & triple integrals", [$ integral integral_D f dif A, quad integral integral integral_V f dif V $], [
  For continuous $f$ on bounded regions, use iterated integrals. \
  Reverse limits only after redefining region. \
  $f=1$ gives area or volume.
  ], image("../../../assets/chapters/10/10.01.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Integrate vertical slices of region D]),
  card("07", "Polar & cylindrical coordinates", [$ x=r cos theta, quad y=r sin theta, quad dif A=r dif r dif theta $], [
  Cylindrical: $z$ unchanged; $dif V=r dif r dif theta dif z$. \
  $r>=0$; angle range avoids double counting. \
  Jacobian magnitude gives scale factor.
  ], image("../../../assets/chapters/10/10.01.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Polar coordinates and projections]),
  card("08", "Spherical coordinates", [$ (x,y,z)=rho(sin phi cos theta,sin phi sin theta,cos phi) $], [
  $rho>=0$, $0<=phi<=pi$, $0<=theta<2pi$. \
  $dif V=rho^2 sin phi dif rho dif phi dif theta$. \
  $phi$ polar angle from positive z-axis.
  ], image("../../../assets/chapters/10/10.01.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Spherical coordinate convention]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
