#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Numerical methods & optimization", "14.02", "Time stepping, systems and optimization")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Euler time integration", [$ y_(n+1)=y_n+h f(t_n,y_n) $], [
  Explicit first-order global accuracy for smooth Lipschitz RHS. \
  Test $y'=lambda y$: stable iff $abs(1+h lambda)<1$. \
  Local error $O(h^2)$; global $O(h)$.
  ], image("../../../assets/chapters/14/14.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Forward Euler for y′=−y]),
  card("02", "Runge–Kutta 4", [$ y_(n+1)=y_n+h(k_1+2k_2+2k_3+k_4)/6 $], [
  $k_1=f(t,y)$; $k_2=f(t+h/2,y+h k_1/2)$. \
  $k_3=f(t+h/2,y+h k_2/2)$; $k_4=f(t+h,y+h k_3)$. \
  Classical RK4: global error $O(h^4)$ for smooth problems.
  ], image("../../../assets/chapters/14/14.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Four slope evaluations across a step]),
  card("03", "Stiff ODE & implicit step", [$ y_(n+1)=y_n+h f(t_(n+1),y_(n+1)) $], [
  Backward Euler requires nonlinear solve each step. \
  A-stable for test equation $Re(lambda)<=0$. \
  First-order global error; appropriate for many stiff systems.
  ], image("../../../assets/chapters/14/14.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Stable implicit response to fast decay]),
  card("04", "Linear system: residual", [$ A x=b, quad r=b-A hat(x) $], [
  Use pivoted LU or QR instead of explicit inverse. \
  Error $x-hat(x)=A^(-1)r$ when nonsingular. \
  Small residual does not ensure small forward error if ill-conditioned.
  ], image("../../../assets/chapters/14/14.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Solve, then check residual and conditioning]),
  card("05", "Finite difference PDE", [$ u_i^(n+1)=u_i^n+r(u_(i-1)^n-2u_i^n+u_(i+1)^n) $], [
  1D heat equation; $r=(alpha Delta t)/(Delta x)^2$. \
  Explicit centered diffusion stable for $0<=r<=1/2$. \
  Apply boundary and initial values separately.
  ], image("../../../assets/chapters/14/14.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Explicit three-point diffusion stencil]),
  card("06", "Gradient descent", [$ x_(k+1)=x_k-eta nabla f(x_k) $], [
  Step size $eta>0$. For L-smooth convex $f$, $0<eta<2/L$ gives descent. \
  Stop on gradient, objective and step tolerances. \
  Nonconvex problems may reach local minima.
  ], image("../../../assets/chapters/14/14.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Gradient descent on f=x², η=.2]),
  card("07", "Newton optimization", [$ x_(k+1)=x_k-H(x_k)^(-1) nabla f(x_k) $], [
  Solve Hessian system; avoid explicit inverse. \
  Near smooth strict minimizer with positive definite Hessian, fast local convergence. \
  Use damping or trust region away from optimum.
  ], image("../../../assets/chapters/14/14.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Quadratic local model near x=1]),
  card("08", "Constraint & optimality checks", [$ nabla f+sum_i lambda_i nabla g_i+sum_j mu_j nabla h_j=0 $], [
  Minimize subject to $g_i=0$, $h_j<=0$. \
  KKT: primal feasibility, $mu_j>=0$, $mu_j h_j=0$. \
  Necessary with constraint qualification; suffices for convex problem.
  ], image("../../../assets/chapters/14/14.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Constrained minimum at active boundary]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
