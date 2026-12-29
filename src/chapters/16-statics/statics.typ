#import "../../style/page.typ": page-header, page-footer, card
#let mechanics-card(n, title, formula, facts, diagram, caption) = card(n,title,formula,facts,image("../../../assets/diagrams/statics/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Statics & Equilibrium", "16", "Planar rigid bodies · SI units · idealized supports")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mechanics-card("01","Free-body & equilibrium",[$ sum bold(F)=bold(0), quad sum bold(M)_O=bold(0) $],[
   Isolate the body; show external forces and couples. \
   Planar equilibrium: $sum F_x=0$, $sum F_y=0$, $sum M_O=0$. \
   Force: N. Moment: N·m.
 ],"free-body",[External forces acting on an isolated body]),
 mechanics-card("02","Force components",[$ F_x=F cos theta, quad F_y=F sin theta $],[
   $F=sqrt(F_x^2+F_y^2)$. \
   $theta$ measured counter-clockwise from the positive $x$ axis. \
   Use signed components and quadrant-aware angle.
 ],"resolve",[Resolution of a planar force]),
 mechanics-card("03","Moment of a force",[$ bold(M)_O=bold(r) times bold(F), quad abs(M_O)=F d_perp $],[
   $bold(r)$ points from reference point $O$ to the force application point. \
   $d_perp$ is the perpendicular distance to the line of action. \
   Convention: counter-clockwise positive.
 ],"moment",[Perpendicular lever arm]),
 mechanics-card("04","Couple",[$ abs(M)=F d $],[
   Two equal and opposite parallel forces, separated by $d$. \
   Resultant force is zero; moment is independent of reference point. \
   The direction follows the right-hand rule.
 ],"couple",[Pure couple: clockwise in this example]),
 mechanics-card("05","Ideal support reactions",[$ "pin:" (R_x,R_y), quad "roller:" R, quad "fixed:" (R_x,R_y,M) $],[
   Pin restrains translations; roller restrains normal displacement; \
   fixed support restrains translations and rotation. \
   Idealized planar reaction components.
 ],"supports",[Common planar support idealizations]),
 mechanics-card("06","Simply supported beam",[$ R_A=P(L-a)/L, quad R_B=P a/L $],[
   Point load $P$ downward at distance $a$ from A. Span $L$. \
   $0<=a<=L$; neglect beam self-weight unless included. \
   Derived from force and moment equilibrium.
 ],"beam",[Single point load with upward reactions]),
 mechanics-card("07","Distributed load",[$ W=integral_0^L w(x) dif x, quad overline(x)= (integral_0^L x w(x) dif x)/W $],[
   $w$: load intensity in N/m; $W$: resultant in N. \
   Uniform load $w$: $W=w L$ and centroid $overline(x)=L/2$. \
   Centroid formula requires $W!=0$.
 ],"distributed",[Uniform distributed load across length L]),
 mechanics-card("08","Dry friction",[$ abs(F_f)<=mu_s N, quad abs(F_k)=mu_k N $],[
   Static friction opposes impending slip, up to $mu_s N$. \
   During sliding, kinetic friction opposes relative motion. \
   Ideal Coulomb model; $mu_s$, $mu_k$ dimensionless.
 ],"friction",[Horizontal force and opposing friction]),
)
#page-footer([Assumptions: quasistatic planar mechanics; rigid body; ideal contact and supports unless stated.])
