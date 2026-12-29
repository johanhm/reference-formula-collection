#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MECHANICS", "Beams & Columns", "18B", "Bending stress · deflection table · buckling · strain energy")
#sheet(
  fig-card("18B-01", "Bending stress",
    [$ sigma=-(M y)/I, quad abs(sigma)_"max"=abs(M)/Z, quad kappa=1/rho=M/(E I) $],
    [$M$ positive when the beam sags, $y$ upward from the neutral axis, where stress and strain are zero. $Z=I\/c$ is the section modulus (table 16B-03). A board on edge with $h=4 b$ is 4 times as strong and 16 times as stiff as lying flat.],
    [Compression on one side, tension on the other.]),
  fig-card("18B-02", "Shear stress in beams",
    [$ tau=(V Q)/(I b), quad "rectangle:" tau_"max"=(3 V)/(2 A) $],
    [$Q$ is the first moment [m³] of the area beyond the level considered, $b$ the width there. The stress is zero at free surfaces and highest near the neutral axis; in an I-beam the web carries most of $V$. Important for short beams.],
    [Rectangle and I-section with the same shear force and height.]),
  wide-card("18B-03", "Deflection of standard beams", rows: 2,
    [$ E I (dif^2 y)/(dif x^2)=M(x), quad "stiffness" k=P/delta prop (E I)/L^3 $],
    [$E I$ is the flexural rigidity [N·m²]. Slender, uniform, linear elastic beams with small deflection. Doubling the length makes a beam bend eight times as much under a point load and sixteen times under a uniform one. Load cases can be added (superposition).],
    [Dashed: deflected shape, enlarged. Gray: bending moment, sagging positive and drawn upward. $a + b = L$, $a >= b$.]),
  fig-card("18B-04", "Euler buckling",
    [$ P_"cr"=(pi^2 E I)/(K L)^2, quad sigma_"cr"=(pi^2 E)/lambda^2, quad lambda=(K L)/i $],
    [A slender bar under pressure bends sideways suddenly, long before the material yields; stronger steel does not help, a larger $I$ does. $i=sqrt(I\/A)$ is the radius of gyration for the weakest axis. Use buckling codes for real columns.],
    [End conditions with factor $K$; curve for steel, $E$ = 210 GPa.]),
  fig-card("18B-05", "Strain energy & Castigliano's theorem",
    [$ U=integral_0^L M^2/(2 E I) dif x, quad delta_i=(partial U)/(partial P_i) $],
    [Work of a slowly applied load is stored as elastic energy; add $N^2\/(2 E A)$ and $T^2\/(2 G J)$ for tension and torsion. The derivative by a force gives the deflection at that force. A sudden load causes twice the static deflection.],
    [Cantilever with tip load: $U=P^2 L^3\/(6 E I)$, so $delta=P L^3\/(3 E I)$.]),
)
#page-footer([Uniform section, ideal supports, shear deflection neglected. Diagrams of shear force and moment: see 16B. Combined stresses: see 19A.])
