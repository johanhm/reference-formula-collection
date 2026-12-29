#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/17/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Momentum & impact", "17", "Center of mass · rotational energy · impact")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Center of mass",[$ bold(r)_G=(sum m_i bold(r)_i)/(sum m_i) $],[Continuous distribution: $bold(r)_G=(integral bold(r) dif m)/m$. External force accelerates G; internal forces cancel in isolated system.],"impact-01",[Mass center lies closer to heavier mass.]),
 mc("02","Elastic head-on collision",[$ v_1=((m_1-m_2)u_1+2m_2 u_2)/(m_1+m_2) $],[$v_2=((m_2-m_1)u_2+2m_1 u_1)/(m_1+m_2)$. Central 1D impact; both momentum and kinetic energy conserved.],"impact-02",[Example: two equal masses, one initially stationary.]),
 mc("03","Angular momentum",[$ bold(H)_O=bold(r) times bold(p), quad sum bold(M)_O=(dif bold(H)_O)/(dif t) $],[Particle about fixed inertial O; body about fixed principal axis $H=I omega$. Angular momentum [kg·m²/s].],"impact-03",[Angular momentum points normal to r–p plane.]),
 mc("04","Rotational kinetic energy",[$ T=1/2 m v_G^2+1/2 I_G omega^2 $],[Rigid body planar motion. Disk $I_G=m R^2/2$, solid sphere $2m R^2/5$, thin hoop $m R^2$.],"impact-04",[Rotation about stationary mass center.]),
 mc("05","Angular impulse",[$ integral_(t_1)^(t_2) M_O dif t=H_(O,2)-H_(O,1) $],[Fixed inertial point O or mass center; torque in N·m. Zero external angular impulse conserves angular momentum.],"impact-05",[Integral of torque over time yields angular impulse.]),
 mc("06","Energy in impact",[$ Delta T=-1/2 m_r (1-e^2)(u_1-u_2)^2 $],[Reduced mass $m_r=m_1 m_2/(m_1+m_2)$. Central, passive 1D impact with no external impulse; negative change denotes loss.],"impact-06",[Kinetic energy loss vanishes at restitution one.]),
 mc("07","Mass–spring energy",[$ E=1/2 m dot(x)^2+1/2 k x^2=1/2 k A^2 $],[Undamped linear oscillator, amplitude A; $omega=sqrt(k/m)$. Energy constant; at turning point speed zero.],"impact-07",[Energy partition versus normalized displacement.]),
 mc("08","Inelastic stick velocity",[$ v=(m_1 u_1+m_2 u_2)/(m_1+m_2) $],[Common final velocity after perfectly inelastic central impact. Momentum conserved, kinetic energy dissipated.],"impact-08",[A larger stationary target lowers final speed.]),
)
#page-footer([Impact formulas assume one-dimensional central contact unless specified; do not assume energy conservation.])
