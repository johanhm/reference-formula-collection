#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/15/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Dynamics", "15", "Newton–Euler laws · translation and rotation")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Newton's second law",[$ sum bold(F)=(dif bold(p))/(dif t)= m bold(a) $],[Net external force for constant mass in an inertial frame. Momentum $bold(p)=m bold(v)$. $m$ in kg, $F$ in N.],"dynamics-01",[Net force sets translational acceleration.]),
 mc("02","Gravity & weight",[$ F_g=G m_1 m_2/r^2, quad W=m g $],[Point masses, spherical symmetry outside body. $G=6.67430 times 10^(-11)$ N·m²/kg². Local weight uses local $g$.],"dynamics-02",[Force decays as inverse-square distance.]),
 mc("03","Inclined plane",[$ a=g(sin theta-mu_k cos theta) $],[Block sliding downhill, dry kinetic friction; $N=m g cos theta$. If stuck, static friction adjusts; see 16.],"dynamics-03",[Normal and friction resolve relative to slope.]),
 mc("04","Linear & quadratic drag",[$ bold(F)_d=-b bold(v), quad F_d=1/2 rho C_D A v^2 $],[$b$ kg/s; $rho$ fluid kg/m³; $A$ m². Quadratic drag magnitude opposes relative flow; $C_D$ depends on regime.],"dynamics-04",[Linear versus quadratic magnitude, normalized example.]),
 mc("05","Rigid-body rotation",[$ sum M_G=I_G alpha, quad I_G=integral r_perp^2 dif m $],[Planar rotation about mass center, inertia kg·m². About fixed axis same scalar law. In 3D $bold(M)=(dif bold(H))/(dif t)$.],"dynamics-05",[Torque about mass center changes angular speed.]),
 mc("06","Parallel-axis theorem",[$ I_O=I_G+m d^2 $],[Parallel axes through O and mass center G separated by $d$ [m]. For area moment use $I=I_c+A d^2$ [m⁴].],"dynamics-06",[Shift an axis parallel to centroidal axis.]),
 mc("07","Rolling without slip",[$ v_G=R omega, quad a_G=R alpha $],[Horizontal fixed surface, rolling disk, no slip at contact. Contact-point instantaneous speed zero; static friction need not vanish.],"dynamics-07",[Speed varies from zero at contact to 2vG at top.]),
 mc("08","Circular orbital motion",[$ v=sqrt(G M/r), quad T=2pi sqrt(r^3/(G M)) $],[Test mass orbiting central mass $M$ in circular orbit; Newtonian gravity, no drag or third bodies. $T$ in s.],"dynamics-08",[Gravity provides inward centripetal acceleration.]),
)
#page-footer([Use net external loads, consistent signs, SI units, and explicitly state contact assumptions.])
