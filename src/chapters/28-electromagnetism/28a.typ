#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/28/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Electrostatics", "28A", "Static fields · charge, potential and energy")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("28A-01", "Coulomb's law", [$ bold(F)_(12)=1/(4 pi epsilon) (q_1 q_2)/(r^2) hat(bold(r)) $], [Point charges in infinite homogeneous medium; $hat(bold(r))$ from charge 1 to 2, force on 2. $epsilon$ [F/m], $q$ [C], $r$ [m]; repulsion for like signs. Superpose vectors.], "28A-01", "Positive source; radial direction."),
  ec("28A-02", "Electric field", [$ bold(E)=bold(F)/q, quad bold(E)=-nabla V $], [$E$ [V/m or N/C], $V$ [V]. Probe charge tends to zero; electrostatic $nabla times bold(E)=0$.], "28A-02", "Field directed from positive to negative charge."),
  ec("28A-03", "Gauss's law", [$ integral.cont_S bold(D) dot dif bold(A)=Q_("free") $], [$bold(D)=epsilon bold(E)$ in isotropic linear dielectric; $nabla dot bold(D)=rho_f$ [C/m³]. Closed outward surface.], "28A-03", "Outward flux of a positive point charge."),
  ec("28A-04", "Potential difference", [$ V_B-V_A=-integral_A^B bold(E) dot dif bold(l) $], [Path independent for static fields. $V(r)=q/(4 pi epsilon r)$ with zero at infinity. Work by field $W=q(V_A-V_B)$ [J].], "28A-04", "Point charge: V ∝ 1/r."),
  ec("28A-05", "Capacitance & energy", [$ C=Q/V=epsilon A/d, quad W=1/2 C V^2 $], [Parallel plates, negligible fringing; $C$ [F], $A$ [m²], $d$ [m]. Series $1/C=sum 1/C_i$; parallel $C=sum C_i$.], "28A-05", "Uniform parallel-plate field."),
  ec("28A-06", "Dielectric interface", [$ D_(2n)-D_(1n)=sigma_f, quad E_(2t)=E_(1t) $], [Static boundary; normal from 1 to 2. $sigma_f$ [C/m²]. $epsilon=epsilon_0 epsilon_r$ for linear isotropic material.], "28A-06", "Interface: normal D jump equals free surface charge."),
  ec("28A-07", "Field energy density", [$ u_E=1/2 bold(E) dot bold(D), quad W=integral u_E dif V $], [$u_E$ [J/m³]; linear nondispersive medium. Uniform vacuum pressure $p=epsilon_0 E^2/2$ [Pa] on a conductor.], "28A-07", "Linear dielectric; energy grows quadratically."),
  ec("28A-08", "Poisson & Laplace", [$ nabla^2 V=-rho_f/epsilon, quad nabla^2 V=0 $], [Constant $epsilon$; second form in charge-free region. Solve with prescribed potential or normal flux boundary conditions.], "28A-08", "Charge-free plate gap: linear potential."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
