#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Differential equations", "11.02", "Boundary-value problems and PDEs")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Boundary-value problem", [$ y''+lambda y=0, quad y(0)=y(L)=0 $], [
  Nontrivial solutions for $lambda_n=(n pi/L)^2$. \
  Modes $sin(n pi x/L)$, $n=1,2,...$. \
  Boundary conditions constrain whole domain.
  ], image("../../../assets/chapters/11/11.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Dirichlet eigenmodes on unit interval]),
  card("02", "Sturm–Liouville problem", [$ -(p y')'+q y=lambda w y $], [
  $p,w>0$; self-adjoint homogeneous boundary conditions. \
  Eigenfunctions for distinct eigenvalues orthogonal: \
  $integral_a^b w y_m y_n dif x=0$ for $m!=n$.
  ], image("../../../assets/chapters/11/11.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Weighted inner product cancels for distinct sine modes]),
  card("03", "PDE classification", [$ A u_(x x)+2B u_(x y)+C u_(y y)+...=0 $], [
  Second-order linear PDE: classify by $B^2-A C$. \
  Negative: elliptic; zero: parabolic; positive: hyperbolic. \
  May change type with location.
  ], image("../../../assets/chapters/11/11.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Discriminant analog: conic types]),
  card("04", "Heat / diffusion equation", [$ u_t=alpha nabla^2 u, quad alpha>0 $], [
  Diffusivity $alpha$ has dimension $L^2/T$. \
  1D mode $sin(k x)e^(-alpha k^2 t)$. \
  Initial field + suitable boundary conditions.
  ], image("../../../assets/chapters/11/11.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Decay of a fixed-end heat mode]),
  card("05", "Wave equation", [$ u_(t t)=c^2 nabla^2 u, quad u=F(x-c t)+G(x+c t) $], [
  D’Alembert solution in 1D homogeneous infinite domain. \
  Wave speed $c>0$; initial displacement and velocity. \
  Fixed-end modes have $omega_n=c n pi/L$.
  ], image("../../../assets/chapters/11/11.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Right-traveling Gaussian pulse]),
  card("06", "Laplace & Poisson equations", [$ nabla^2 u=0, quad nabla^2 u=s(x) $], [
  Elliptic steady-field models with boundary conditions. \
  Laplace: source-free; Poisson: prescribed source. \
  Harmonic $u$ attains extrema on boundary (bounded domain).
  ], image("../../../assets/chapters/11/11.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Linear harmonic potential between plates]),
  card("07", "Separation of variables", [$ u(x,t)=X(x)T(t), quad X''+lambda X=0 $], [
  Heat equation: $T'=-alpha lambda T$. \
  Apply boundary conditions to spatial eigenfunctions. \
  Sum modes to fit the initial field (Fourier expansion).
  ], image("../../../assets/chapters/11/11.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Modal superposition reconstructs initial field]),
  card("08", "Boundary condition types", [$ u|_S=g, quad (partial u)/(partial n)|_S=h, quad a u+b u_n=g $], [
  Dirichlet: prescribed value; Neumann: normal derivative. \
  Robin: linear relation between value and derivative. \
  Initial conditions specify time-dependent state.
  ], image("../../../assets/chapters/11/11.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Three common PDE boundary specifications]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
