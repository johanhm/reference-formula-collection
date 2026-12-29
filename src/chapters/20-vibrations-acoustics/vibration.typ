#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/20/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Vibrations & resonance", "20", "Free, forced and coupled linear oscillators")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Simple harmonic motion",[$ x=A cos(omega t+phi), quad a=-omega^2 x $],[$A$ amplitude m; $omega=2 pi f$ rad/s; phase $phi$ rad. Linear oscillator, no damping or forcing.],"vibration-01",[Displacement and velocity are in quadrature.]),
 mc("02","Spring–mass oscillator",[$ omega_n=sqrt(k/m), quad T=2 pi/omega_n $],[Mass kg; spring stiffness N/m; natural frequency rad/s and period s. Single degree of freedom, undamped linear spring.],"vibration-02",[Linear restoring force opposes x.]),
 mc("03","Viscous damping ratio",[$ m dot.double(x)+c dot(x)+k x=0, quad zeta=c/(2 sqrt(k m)) $],[Viscous damping $c$ N·s/m. $zeta<1$ underdamped, =1 critical, >1 overdamped. Linear viscous model.],"vibration-03",[All curves start at rest; critical damping avoids oscillation.]),
 mc("04","Underdamped response",[$ x=e^(-zeta omega_n t) A cos(omega_d t+phi), quad omega_d=omega_n sqrt(1-zeta^2) $],[Applicable to $0<=zeta<1$; initial displacement and velocity determine amplitude/phase. Envelope decays exponentially.],"vibration-04",[Loss of amplitude due to dissipation.]),
 mc("05","Harmonic force response",[$ M=1/sqrt((1-r^2)^2+(2 zeta r)^2), quad r=omega/omega_n $],[For $F=F_0 cos(omega t)$, steady displacement amplitude $X=M F_0/k$. Neglect initial transient. $M$ dimensionless.],"vibration-05",[Small damping amplifies response near resonance.]),
 mc("06","Phase lag",[$ theta="atan2"(2 zeta r, 1-r^2) $],[Steady displacement is $X cos(omega t-theta)$. Phase moves from zero to $pi$ through resonance at $pi/2$.],"vibration-06",[Force-to-displacement phase lag.]),
 mc("07","Base-excitation isolation",[$ T_x=sqrt((1+(2 zeta r)^2)/((1-r^2)^2+(2 zeta r)^2)) $],[Absolute displacement ratio $X/Y$ for harmonic base displacement Y. Isolation $T_x<1$ when $r>sqrt(2)$.],"vibration-07",[Isolation above √2; damping limits resonance.]),
 mc("08","Multiple-degree modes",[$ (bold(K)-omega_i^2 bold(M)) bold(phi)_i=bold(0) $],[Linear undamped system; mass matrix M kg and stiffness matrix K N/m. Eigenpairs determine modal shapes and frequencies.],"vibration-08",[Coupled masses have distinct mode shapes.]),
)
#page-footer([Use consistent angular frequencies; resonance and isolation formulas assume linear behavior.])
