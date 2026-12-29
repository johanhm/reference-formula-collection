#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/16/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Statics: structural analysis", "16", "Centroids · internal forces · trusses")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Centroid of an area",[$ overline(x)=(integral_A x dif A)/A, quad overline(y)=(integral_A y dif A)/A $],[Uniform thickness and density: centroid = center of mass. Composite area: $overline(x)=(sum_i A_i dot x_i)/(sum_i A_i)$; holes negative.],"statics-advanced-01",[Divide section into signed elementary areas.]),
 mc("02","Area second moments",[$ I_x=integral_A y^2 dif A, quad I_y=integral_A x^2 dif A $],[Units m⁴; rectangular $I_x=b h^3/12$ about centroid; $J=I_x+I_y$ polar area moment, not mass inertia.],"statics-advanced-02",[Centroidal axes of rectangular beam section.]),
 mc("03","Resultant of triangular load",[$ W=1/2 w_0 L, quad overline(x)=2L/3 $],[Linear load growing from zero at left to $w_0$ at right. Units N/m; force direction follows load arrows.],"statics-advanced-03",[Resultant acts at centroid of triangle.]),
 mc("04","Internal force cuts",[$ sum F_x=0, quad sum F_y=0, quad sum M=0 $],[Cut at chosen section; solve for axial $N$, shear $V$ and moment $M$. Match opposite signs on other cut face.],"statics-advanced-04",[Internal resultants on isolated left segment.]),
 mc("05","Shear & bending relations",[$ (dif V)/(dif x)=-w(x), quad (dif M)/(dif x)=V $],[For downward-positive $w$ with positive sagging bending moment. Point loads jump $V$; point couples jump $M$.],"statics-advanced-05",[Simple beam under uniform load; normalized signs.]),
 mc("06","Truss: method of joints",[$ sum F_x=0, quad sum F_y=0 $],[Ideal pin joints; straight two-force members, loads at nodes. Assume tension away; negative result means compression.],"statics-advanced-06",[Free body of a loaded pin joint.]),
 mc("07","Truss: method of sections",[$ sum M_O=0, quad sum bold(F)=0 $],[Cut through at most three unknown planar member forces; select moment point to eliminate two where possible.],"statics-advanced-07",[Cut exposes up to three axial unknowns.]),
 mc("08","Static friction angle & tipping",[$ phi=arctan mu_s, quad e=M/N $],[Resultant contact eccentricity $e$ from center; unilateral flat contact requires resultant inside base. Slip when $F_t>mu_s N$.],"statics-advanced-08",[Eccentricity increases toward tipping edge.]),
)
#page-footer([Equilibrium is necessary but does not establish stability; rigid-body, ideal-support models.])
