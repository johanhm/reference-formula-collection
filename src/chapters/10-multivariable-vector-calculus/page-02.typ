#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Multivariable & vector calculus", "10.02", "Vector fields and integral theorems")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Divergence", [$ nabla dot F=(partial F_x)/(partial x)+(partial F_y)/(partial y)+(partial F_z)/(partial z) $], [
  Local net outward flux per volume. \
  Positive divergence is a source; negative a sink. \
  Incompressible flow: $nabla dot v=0$.
  ], image("../../../assets/chapters/10/10.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Radial source, positive divergence]),
  card("02", "Curl", [$ nabla times F=(F_(z,y)-F_(y,z),F_(x,z)-F_(z,x),F_(y,x)-F_(x,y)) $], [
  In Cartesian coordinates; comma denotes derivative. \
  Measures local circulation per unit oriented area. \
  $nabla times nabla f=0$ for smooth $f$.
  ], image("../../../assets/chapters/10/10.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Rotation field F = (−y,x)]),
  card("03", "Laplacian & identities", [$ nabla^2 f=nabla dot nabla f=f_(x x)+f_(y y)+f_(z z) $], [
  Cartesian scalar Laplacian. \
  $nabla dot (nabla times F)=0$ for smooth $F$. \
  $nabla times(nabla times F)=nabla(nabla dot F)-nabla^2 F$.
  ], image("../../../assets/chapters/10/10.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Second derivative in one-dimensional case]),
  card("04", "Line integral", [$ integral_C F dot dif r=integral_a^b F(r(t)) dot r'(t) dif t $], [
  Oriented piecewise smooth curve. \
  Scalar line integral: $integral_C f dif s$. \
  Work integral uses tangential field component.
  ], image("../../../assets/chapters/10/10.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Integrate along oriented curve C]),
  card("05", "Conservative field", [$ F=nabla phi => integral_C F dot dif r=phi(B)-phi(A) $], [
  Path independent on connected domain. \
  Curl-free suffices on simply connected domain. \
  Closed loop then has zero circulation.
  ], image("../../../assets/chapters/10/10.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Two paths sharing endpoints]),
  card("06", "Surface integral & flux", [$ Phi=integral integral_S F dot n dif S $], [
  $n$ oriented unit normal. For parametric surface: \
  $n dif S=(r_u times r_v)dif u dif v$ (orientation). \
  Normal component contributes to flux.
  ], image("../../../assets/chapters/10/10.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Oriented surface normal]),
  card("07", "Green’s & Stokes’ theorems", [$ integral.cont_C F dot dif r=integral integral_S (nabla times F) dot n dif S $], [
  Stokes: oriented smooth surface, positive boundary. \
  Planar Green: $integral.cont_C P dif x+Q dif y$ \
  $=integral integral_D (Q_x-P_y)dif A$.
  ], image("../../../assets/chapters/10/10.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Right-hand boundary orientation]),
  card("08", "Divergence theorem", [$ ∯_(partial V) F dot n dif S=integral integral integral_V nabla dot F dif V $], [
  Bounded region, piecewise smooth closed boundary. \
  $F$ continuously differentiable on region. \
  Normals point outward; total flux equals total sources.
  ], image("../../../assets/chapters/10/10.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Outward normals of closed volume]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
