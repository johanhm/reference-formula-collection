#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/17/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Work, energy & momentum", "17", "Translation · conservation · impulse")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Mechanical work",[$ W=integral_1^2 bold(F) dot dif bold(r) $],[Work [J] is energy transfer by force along a displacement; constant force $W=F s cos theta$. Area under signed force–position curve.],"energy-01",[Work from 0 to 4 m = 16 J.]),
 mc("02","Kinetic energy & work theorem",[$ T=1/2 m v^2, quad W_n=Delta T $],[Constant mass particle, inertial frame. Total net work includes all forces; energy in joules. Rotation adds $I omega^2/2$.],"energy-02",[Kinetic energy increases quadratically with speed.]),
 mc("03","Conservative force",[$ bold(F)=-nabla U, quad W_(1 -> 2)=-Delta U $],[Potential energy exists for path-independent force. Uniform gravity $U=m g h$; elastic spring $U=k x^2/2$.],"energy-03",[Spring potential has minimum at equilibrium.]),
 mc("04","Energy balance",[$ T_1+U_1+W_(n c)=T_2+U_2 $],[$W_(n c)$ work of nonconservative forces. Closed mechanical system conserved only if this work vanishes; otherwise account for losses.],"energy-04",[Ideal spring: kinetic and potential exchange.]),
 mc("05","Power & efficiency",[$ P=bold(F) dot bold(v)=M omega, quad eta=P_o/P_i $],[$P$ in W = J/s; $M$ in N·m; $omega$ in rad/s. Second expression for axial torque. $eta$ dimensionless, 0 to 1.],"energy-05",[Power rises linearly at constant torque.]),
 mc("06","Impulse and linear momentum",[$ bold(J)=integral_(t_1)^(t_2) bold(F) dif t=Delta bold(p) $],[$bold(p)=m bold(v)$ [kg·m/s]; impulse [N·s]. Net force impulse over collision equals momentum change.],"energy-06",[Area under pulse = 10 N·s.]),
 mc("07","Momentum conservation",[$ sum_i m_i bold(v)_(i,1)=sum_i m_i bold(v)_(i,2) $],[System with negligible external impulse. Internal forces exchange momentum, not total momentum. Kinetic energy may not be conserved.],"energy-07",[Before and after a perfectly inelastic impact.]),
 mc("08","Coefficient of restitution",[$ e=(v_2-v_1)/(u_1-u_2) $],[One-dimensional central impact, preimpact velocities $u$, postimpact $v$. Passive collision $0<=e<=1$; $e=0$ stick, $e=1$ elastic.],"energy-08",[Loss fraction of initial relative kinetic energy.]),
)
#page-footer([Use a clear system boundary and inertial frame; energy and momentum conservation have different conditions.])
