#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/15/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Kinematics", "15", "Particle motion · inertial and rotating coordinates")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Position, velocity, acceleration",[$ bold(v)=(dif bold(r))/(dif t), quad bold(a)=(dif bold(v))/(dif t) $],[$bold(r)$ in m, $bold(v)$ in m/s, $bold(a)$ in m/s². Derivatives use an inertial Cartesian frame; speed $abs(bold(v))$.],"kinematics-01",[Slope is velocity; curvature is acceleration.]),
 mc("02","Constant acceleration",[$ x=x_0+v_0 t+1/2 a t^2, quad v=v_0+a t $],[One coordinate, constant $a$. Also $v^2=v_0^2+2a(x-x_0)$. Signed variables; $t$ in s, $a$ in m/s².],"kinematics-02",[Velocity slope = 2 m/s²; area gives displacement.]),
 mc("03","Projectile motion",[$ x=v_0 cos theta t, quad y=v_0 sin theta t-g t^2/2 $],[Launch at origin; constant $g=9.81$ m/s² vertically downward; no drag. Level range $R=v_0^2 sin(2theta)/g$.],"kinematics-03",[Parabolic trajectory, level launch and landing.]),
 mc("04","Tangential & normal acceleration",[$ a_t=(dif v)/(dif t), quad a_n=v^2/rho $],[$rho$ local radius of curvature [m]; $a_n$ inward, $a_t$ along tangent. Valid for smooth path and nonzero speed.],"kinematics-04",[Velocity tangent; normal acceleration toward center.]),
 mc("05","Polar kinematics",[$ bold(v)=dot(r) bold(e)_r+r dot(theta) bold(e)_theta $],[$a_r=dot(dot(r))-r dot(theta)^2$; $a_theta=r dot(dot(theta))+2dot(r)dot(theta)$. Planar polar coordinates, radians.],"kinematics-05",[Moving local radial and transverse basis.]),
 mc("06","Relative motion",[$ bold(v)_B=bold(v)_A+bold(v)_r $],[Translating reference frame; coordinate axes parallel and nonrotating. For rotating frame add $bold(omega) times bold(r)$.],"kinematics-06",[Velocity addition is a vector triangle.]),
 mc("07","Angular kinematics",[$ omega=(dif theta)/(dif t), quad alpha=(dif omega)/(dif t) $],[Fixed axis; $s=r theta$, $v=r omega$, $a_t=r alpha$. Use radians, rad/s, rad/s²; $a_n=r omega^2$.],"kinematics-07",[Linear motion on a rigid rotating disk.]),
 mc("08","Moving frame acceleration",[$ bold(a)=bold(a)_O+bold(a)_r+bold(a)_R $],[$bold(a)_R=dot(bold(omega)) times bold(r)+bold(omega) times (bold(omega) times bold(r))+2bold(omega) times bold(v)_r$. Rotating axes.],"kinematics-08",[Euler, centripetal and Coriolis transport terms.]),
)
#page-footer([Vectors are physical; differentiation is with respect to time. Gravity and drag models are conditional.])
