#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/18/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Beams & structural strength", "18", "Deflections · buckling · strain energy")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Beam deflection equation",[$ E I (dif^2 y)/(dif x^2)=M(x) $],[Small deflections, constant E,I; sign convention consistent with upward y and sagging M. Also $(dif^2 M)/(dif x^2)=-w$.],"beams-01",[Qualitative symmetric sag shape; supports at zero.]),
 mc("02","Cantilever tip point load",[$ delta=P L^3/(3E I), quad theta=P L^2/(2E I) $],[Magnitudes at free tip of uniform cantilever; transverse end load, linear elastic, small deflections. Max root moment PL.],"beams-02",[Fixed-end displacement and rotation vanish.]),
 mc("03","Simply supported center load",[$ delta_max=P L^3/(48E I), quad M_max=P L/4 $],[Uniform beam, centered point load. Small deflection, simple supports. Peak deflection and moment at midspan.],"beams-03",[Center load produces symmetric sag.]),
 mc("04","Simply supported uniform load",[$ delta_max=5w L^4/(384E I), quad M_max=w L^2/8 $],[Uniform intensity $w$ [N/m] over entire span. Linear elastic slender beam; max sag at center.],"beams-04",[Uniform load and deflected beam.]),
 mc("05","Euler buckling",[$ P_c=pi^2 E I/(K L)^2 $],[Ideal slender column, centered axial load, elastic buckling; K=1 pinned–pinned, 2 cantilever, 0.5 fixed–fixed. Yield may govern.],"beams-05",[Buckling load drops with effective length squared.]),
 mc("06","Section modulus",[$ Z=I/c, quad abs(sigma_max)=abs(M)/Z $],[$c$ distance to extreme fiber; Z [m³]. Rectangle $Z=b h^2/6$; symmetric circular section $Z=pi d^3/32$.],"beams-06",[Extreme fiber distance sets section modulus.]),
 mc("07","Strain energy & compliance",[$ U=integral_0^L (N^2/(2 E A)+M^2/(2 E I)+T^2/(2 G J)) dif x $],[Linear elastic bar/beam, uncoupled axial, bending and torsional modes; shear omitted. Castigliano: $delta_i=(partial U)/(partial P_i)$.],"beams-07",[Strain energy increases quadratically with load.]),
 mc("08","Factor of safety",[$ n=S_l/sigma_e, quad sigma_a=S_l/n $],[Compare compatible strength and stress measure, same units. Choose limit for yielding, fracture, fatigue or buckling; codes may use partial factors.],"beams-08",[Increasing service stress reduces safety factor.]),
)
#page-footer([Beam formulas use uniform prismatic members and ideal supports; use sign-consistent curvature and displacement.])
