"""Reproduce the vector diagrams, pages, and glossary for chapters 28–33.
No dependencies outside Python stdlib; run in repository root.
"""
from pathlib import Path
import math as m
import json
from html import escape

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'chapters'
CH=ROOT/'src'/'chapters'
MAN=ROOT/'build'/'manifests'/'28-33.json'
PART="ELECTRICAL & SYSTEMS ENGINEERING"
W,H=300,110
def line(x1,y1,x2,y2,dash=False,arrow=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="1.25"'+(' stroke-dasharray="4 3"' if dash else '')+(' marker-end="url(#a)"' if arrow else '')+'/>'
def txt(x,y,s,anchor="middle",size=11):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans" font-size="{size}" fill="black">{escape(s)}</text>'
def rect(x,y,w,h,label="",dash=False):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="black"'+(' stroke-dasharray="4 3"' if dash else '')+'/>'+txt(x+w/2,y+h/2+4,label)
def circle(x,y,r,label=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="black"/>'+txt(x,y+4,label)
def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L6 3 L0 6 Z" fill="black"/></marker><clipPath id="p"><rect x="45" y="12" width="240" height="75"/></clipPath></defs>{body}</svg>'
def plot(fs, xr, yr, xlabel, ylabel, labels=None):
    """Numerical curves; displayed tick values are exact axis limits and zero."""
    x0,x1=xr;y0,y1=yr
    X=lambda x:45+(x-x0)/(x1-x0)*240
    Y=lambda y:87-(y-y0)/(y1-y0)*75
    b=line(45,87,285,87)+line(45,87,45,12)
    for v in [x0,x1]+([0] if x0<0<x1 else []):
        b+=line(X(v),87,X(v),91)+txt(X(v),101,f"{v:g}",size=9)
    for v in [y0,y1]+([0] if y0<0<y1 and min(-y0,y1)/(y1-y0)>.10 else []):
        b+=line(41,Y(v),45,Y(v))+txt(39,Y(v)+3,f"{v:g}",anchor="end",size=9)
    if y0<0<y1: b+=line(45,Y(0),285,Y(0),True)
    if x0<0<x1: b+=line(X(0),12,X(0),87,True)
    b+=txt(165,107,xlabel,size=9)+txt(45,9,ylabel,anchor="start",size=10)
    for j,f in enumerate(fs):
        pts=[]
        for i in range(241):
            x=x0+(x1-x0)*i/240
            try:y=f(x)
            except (ZeroDivisionError,ValueError,OverflowError):y=float("nan")
            if m.isfinite(y):pts.append(f"{X(x):.2f},{Y(y):.2f}")
        b+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="1.6" clip-path="url(#p)"'+(' stroke-dasharray="5 3"' if j==1 else (' stroke-dasharray="1 3"' if j==2 else ''))+'/>'
    if labels: b+=txt(285,9,labels,anchor="end",size=9)
    return b
def flow(labels):
    n=len(labels);w= (280-16*(n-1))/n;b=""
    for i,label in enumerate(labels):
        x=10+i*(w+16)
        b+=rect(x,36,w,34,label)
        if i<n-1:b+=line(x+w,53,x+w+16,53,arrow=True)
    return b
def series(labels,source="V"):
    b=circle(25,55,14,source)+line(25,41,25,20)+line(25,69,25,90)+line(25,90,275,90)+line(275,90,275,20)
    n=len(labels);w=45;dx=200/n;x=45
    b+=line(25,20,x,20)
    for i,l in enumerate(labels):
        b+=rect(x,10,w,20,l)+line(x+w,20,x+dx,20)
        x+=dx
    b+=line(x,20,275,20)+line(140,90,85,90,arrow=True)+txt(115,106,"I")
    return b
def parallel(labels,source="V"):
    b=circle(25,55,14,source)+line(25,41,25,15)+line(25,69,25,95)+line(25,15,275,15)+line(25,95,275,95)
    for i,l in enumerate(labels):
        x=85+165*i/max(1,len(labels)-1)
        b+=line(x,15,x,40)+rect(x-19,40,38,30,l)+line(x,70,x,95)+line(x-26,33,x-26,66,arrow=True)
    return b
def dipole():
    b=circle(85,55,11,"+")+circle(215,55,11,"−")
    for d in [0,20,40]:
        for s in [-1,1]:
            if d==0 and s==1:continue
            y=55+s*d
            b+=f'<path d="M96 55 Q150 {y*2-55} 204 55" stroke="black" fill="none" marker-end="url(#a)"/>'
    return b+txt(150,103,"electric field lines")
def radial():
    b=circle(150,55,12,"+")
    for a in range(0,360,45):
        t=m.radians(a);b+=line(150+14*m.cos(t),55+14*m.sin(t),150+45*m.cos(t),55+45*m.sin(t),arrow=True)
    return b+txt(208,61,"E")
def plates():
    b=line(84,13,84,95)+line(216,13,216,95)+txt(71,12,"+")+txt(229,12,"−")
    for y in range(27,90,14):b+=line(91,y,209,y,arrow=True)
    return b+txt(150,108,"gap d; uniform E away from edges")
def wirefield():
    b=circle(150,55,9,"⊙")
    for r in [20,32,44]:b+=f'<circle cx="150" cy="55" r="{r}" fill="none" stroke="black"/>'+line(150+r,55,150+r-1,48,arrow=True)
    return b+txt(215,52,"B")+txt(150,106,"current out of page")
def magnet():
    b=rect(95,40,110,30)+txt(119,59,"N")+txt(181,59,"S")+line(150,40,150,70)
    for y in [12,25,85,98]:b+=f'<path d="M95 55 Q88 {y} 150 {y} Q215 {y} 205 55" fill="none" stroke="black" marker-end="url(#a)"/>'
    return b
def coil():
    b=line(20,60,55,60)+line(245,60,280,60)
    for i in range(5):b+=f'<path d="M{55+38*i} 60 Q{74+38*i} 10 {93+38*i} 60" fill="none" stroke="black" stroke-width="1.4"/>'
    return b+line(65,75,235,75,arrow=True)+txt(150,91,"flux Φ, N turns")
def vector_pair():
    b=line(45,86,280,86)+line(45,86,45,8)
    b+=line(45,86,225,86,arrow=True)+txt(235,99,"V")+line(45,86,175,25,arrow=True)+txt(184,20,"I")
    b+=f'<path d="M80 86 A35 35 0 0 0 77 71" fill="none" stroke="black"/>'+txt(91,74,"φ")
    return b
def impedance_triangle():
    return line(55,88,235,88)+line(235,88,235,15)+line(55,88,235,15)+txt(145,104,"R")+txt(251,51,"X")+txt(136,40,"|Z|")
def feedback():
    return circle(55,40,13,"Σ")+line(5,40,42,40,arrow=True)+txt(15,27,"r")+line(68,40,86,40,arrow=True)+rect(86,24,76,32,"C(s)")+line(162,40,181,40,arrow=True)+rect(181,24,76,32,"G(s)")+line(257,40,295,40,arrow=True)+txt(277,27,"y")+line(280,40,280,90)+line(280,90,55,90)+line(55,90,55,53,arrow=True)+txt(66,66,"−")
def card(title,formula,facts,body,caption,term,symbol,definition):
    return dict(title=title,formula=formula,facts=facts,body=body,caption=caption,term=term,symbol=symbol,definition=definition)
C=card
chapters={}
def add(n,slug,pages,sources):chapters[n]=(slug,pages,sources)
def p(title,subtitle,cards):return (title,subtitle,cards)
add(28,"electromagnetism",[
p("Electrostatics", "Static fields · charge, potential and energy",[
C("Coulomb's law",r"$ bold(F)_(12)=1/(4 pi epsilon) (q_1 q_2)/(r^2) hat(bold(r)) $",r"Point charges in infinite homogeneous medium; $hat(bold(r))$ from charge 1 to 2, force on 2. $epsilon$ [F/m], $q$ [C], $r$ [m]; repulsion for like signs. Superpose vectors.",radial(),"Positive source; radial direction.","Coulomb force","F","Electrostatic interaction force between point charges."),
C("Electric field",r"$ bold(E)=bold(F)/q, quad bold(E)=-nabla V $",r"$E$ [V/m or N/C], $V$ [V]. Probe charge tends to zero; electrostatic $curl bold(E)=0$.",dipole(),"Field directed from positive to negative charge.","Electric field","E","Force per unit positive test charge; static field equals negative potential gradient."),
C("Gauss's law",r"$ integral.cont_S bold(D) dot dif bold(A)=Q_('free') $",r"$bold(D)=epsilon bold(E)$ in isotropic linear dielectric; $nabla dot bold(D)=rho_f$ [C/m³]. Closed outward surface.",radial(),"Outward flux of a positive point charge.","Electric displacement","D","Electric flux density whose divergence equals free-charge density."),
C("Potential difference",r"$ V_B-V_A=-integral_A^B bold(E) dot dif bold(l) $",r"Path independent for static fields. $V(r)=q/(4 pi epsilon r)$ with zero at infinity. Work by field $W=q(V_A-V_B)$ [J].",plot([lambda x:1/x],(.3,4),(0,3.5),"r/r₀","V (normalized)"),"Point charge: V ∝ 1/r.","Electric potential","V","Potential energy per unit positive charge, relative to a reference."),
C("Capacitance & energy",r"$ C=Q/V=epsilon A/d, quad W=1/2 C V^2 $",r"Parallel plates, negligible fringing; $C$ [F], $A$ [m²], $d$ [m]. Series $1/C=sum 1/C_i$; parallel $C=sum C_i$.",plates(),"Uniform parallel-plate field.","Capacitance","C","Charge stored per potential difference, under specified geometry and dielectric conditions."),
C("Dielectric interface",r"$ D_(2n)-D_(1n)=sigma_f, quad E_(2t)=E_(1t) $",r"Static boundary; normal from 1 to 2. $sigma_f$ [C/m²]. $epsilon=epsilon_0 epsilon_r$ for linear isotropic material.",rect(137,15,24,75,"")+line(20,55,130,55,arrow=True)+line(170,55,280,55,arrow=True)+txt(80,34,"ε₁")+txt(220,34,"ε₂"),"Interface: normal D jump equals free surface charge.","Permittivity","ε","Material proportionality between electric displacement and electric field in a linear isotropic dielectric."),
C("Field energy density",r"$ u_E=1/2 bold(E) dot bold(D), quad W=integral u_E dif V $",r"$u_E$ [J/m³]; linear nondispersive medium. Uniform vacuum pressure $p=epsilon_0 E^2/2$ [Pa] on a conductor.",plot([lambda x:x*x/2],(0,2),(0,2),"E (normalized)","u (normalized)"),"Linear dielectric; energy grows quadratically.","Electric energy density","u_E","Stored electrostatic energy per unit volume."),
C("Poisson & Laplace",r"$ nabla^2 V=-rho_f/epsilon, quad nabla^2 V=0 $",r"Constant $epsilon$; second form in charge-free region. Solve with prescribed potential or normal flux boundary conditions.",plot([lambda x:x],(0,1),(0,1),"x/d","V/V₀"),"Charge-free plate gap: linear potential.","Poisson equation","∇²V","Potential equation with charge density as source under constant permittivity.")
]),
p("Magnetism & Maxwell", "Magnetostatic and time-varying fields",[
C("Lorentz force",r"$ bold(F)=q (bold(E)+bold(v) times bold(B)) $",r"$B$ [T], $v$ [m/s]. Magnetic force does no work; straight conductor $bold(F)=I bold(l) times bold(B)$.",line(45,85,245,85,arrow=True)+txt(250,102,"v")+line(45,85,45,13,arrow=True)+txt(34,12,"F")+circle(150,45,10,"⊗")+txt(170,49,"B"),"Positive charge, B into page; force upward.","Lorentz force","F","Force on a charge due to electric and magnetic fields."),
C("Magnetic field of currents",r"$ B=mu I/(2 pi r), quad B=mu n I $",r"First: infinite straight wire; second: long solenoid, $n=N/l$ [m⁻¹]. $B$ [T], $H=B/mu$ [A/m] for linear medium.",wirefield(),"Circular field around a straight wire.","Magnetic permeability","μ","Ratio of magnetic flux density to field strength for a linear isotropic material."),
C("Magnetic flux",r"$ Phi=integral_S bold(B) dot dif bold(A), quad nabla dot bold(B)=0 $",r"$Phi$ [Wb]; uniform field $Phi=B A cos theta$. Closed surface net zero; no magnetic monopoles in classical EM.",magnet(),"Closed magnetic flux paths.","Magnetic flux","Φ","Surface integral of normal magnetic flux density."),
C("Faraday–Lenz law",r"$ e=-N (dif Phi)/(dif t) $",r"$e$ [V], linkage $lambda=N Phi$ [Wb-turn]. Minus sign: induced response opposes flux change under right-hand orientation.",plot([lambda t:m.sin(t),lambda t:-m.cos(t)],(0,6.28),(-1,1),"ωt (rad)","normalized","Φ solid; e dashed"),"Sinusoidal flux → induced voltage in quadrature.","Induced EMF","e","Voltage generated by rate of change of magnetic flux linkage."),
C("Inductance & energy",r"$ lambda=L I, quad W=1/2 L I^2, quad u_B=B^2/(2 mu) $",r"Linear magnetic circuit, no saturation; $L$ [H]. Long solenoid $L=mu N^2 A/l$. Energy density [J/m³].",coil(),"Ideal coil links flux with N turns.","Inductance","L","Flux linkage per current in a linear magnetic circuit."),
C("Maxwell differential laws",r"$ curl bold(E)=-partial_t bold(B), quad curl bold(H)=bold(J)+partial_t bold(D) $",r"Together with $nabla dot bold(D)=rho_f$, $nabla dot bold(B)=0$. $J$ [A/m²]; displacement current preserves charge continuity.",plates(),"Ampère–Maxwell: displacement current in gap.","Displacement current density","∂D/∂t","Time derivative of electric displacement; source of magnetic curl."),
C("Magnetic circuit",r"$ cal(R)=l/(mu A), quad Phi=N I/cal(R) $",r"Reluctance [A/Wb]; ideal uniform cross section, linear material, negligible leakage/fringing. Series reluctances add.",rect(58,12,184,80,"")+rect(90,31,120,42,"")+txt(150,26,"core A, μ")+txt(150,57,"Φ →")+txt(33,53,"NI"),"Closed high-permeability core.","Reluctance","ℛ","Resistance of a magnetic circuit to magnetic flux, for a linear material."),
C("EM propagation & power",r"$ c=1/sqrt(mu epsilon), quad bold(S)=bold(E) times bold(H) $",r"Uniform lossless medium, plane wave: $E/H=sqrt(mu/epsilon)$ [Ω], $S$ [W/m²]; vacuum $c=299792458$ m/s.",plot([lambda x:m.sin(x),lambda x:.6*m.sin(x)],(0,6.28),(-1,1),"kz−ωt (rad)","normalized","E solid; H dashed"),"In phase; fields mutually orthogonal in space.","Poynting vector","S","Instantaneous electromagnetic energy flux per area.")
])],["https://openstax.org/details/books/university-physics-volume-2"])
add(29,"dc-ac-circuits",[
p("DC circuits & transients","Lumped elements · passive sign convention",[
C("Ohm & resistance",r"$ V=R I, quad R=rho l/A $",r"$R$ [Ω], $rho$ [Ω·m], $l$ [m], $A$ [m²]. Ohmic conductor, uniform temperature; power absorption $P=V I$ [W].",plot([lambda i:2*i],(0,3),(0,6),"I (A)","V (V)"),"Example: R = 2 Ω.","Electrical resistance","R","Voltage-to-current ratio of a linear dissipative circuit element."),
C("KCL and KVL",r"$ sum I_k=0, quad sum V_k=0 $",r"Node currents signed entering; loop rises/drops signed consistently. Lumped quasi-static circuit; time-varying linked flux requires EMF included.",parallel(["R₁","R₂","R₃"]),"KCL at top node; KVL around each loop.","Kirchhoff laws","KCL/KVL","Conservation of charge at a lumped node and signed loop-voltage balance."),
C("Series & parallel",r"$ R_s=sum_i R_i, quad 1/R_p=sum_i 1/R_i $",r"Series current common; parallel voltage common. Divider $V_2=V R_2/(R_1+R_2)$ only unloaded.",series(["R₁","R₂"]),"Series divider; one current.","Voltage divider","V₂","Output voltage allocated by series resistance ratio under unloaded conditions."),
C("Thévenin & Norton",r"$ V_('th')=V_('oc'), quad I_('N')=I_('sc'), quad R_('th')=V_('oc')/I_('sc') $",r"Linear two-terminal network; determine resistance with independent sources disabled and test source if dependent sources remain.",series(["Rth","RL"],"Vth"),"Equivalent source with internal resistance.","Thévenin equivalent","Vth, Rth","Linear one-port equivalent voltage source and series resistance."),
C("DC power transfer",r"$ P_L=V_('th')^2 R_L/(R_('th')+R_L)^2 $",r"Maximum at $R_L=R_('th')>0$; efficiency $R_L/(R_('th')+R_L)$. Matching maximizes power, not efficiency.",plot([lambda x:4*x/(1+x)**2],(0,5),(0,1),"RL/Rth","PL/Pmax"),"Peak at load equal to source resistance.","Maximum power transfer","Pmax","Largest power delivered to a variable resistive load by matching source resistance."),
C("RC charging",r"$ v_C (t)=V_f+(V_0-V_f)e^(-t/(R C)) $",r"$i_C=C (dif v_C)/(dif t)$; time constant $tau=R C$ [s]. DC step, constant R,C; capacitor voltage continuous unless impulse current.",plot([lambda x:1-m.exp(-x),lambda x:m.exp(-x)],(0,5),(0,1),"t/τ","normalized","vC solid; iC dashed"),"Charging from zero; current decays.","RC time constant","τ=RC","Characteristic time of first-order resistance-capacitance transient."),
C("RL transient",r"$ i_L (t)=I_f+(I_0-I_f)e^(-t R/L) $",r"$v_L=L (dif i_L)/(dif t)$; $tau=L/R$ [s]. DC step, constant R,L; inductor current continuous absent impulse voltage.",plot([lambda x:1-m.exp(-x),lambda x:m.exp(-x)],(0,5),(0,1),"t/τ","normalized","iL solid; vL dashed"),"Current rises; inductor voltage decays.","RL time constant","τ=L/R","Characteristic time of first-order resistance-inductance transient."),
C("RLC natural response",r"$ s^2+R/L s+1/(L C)=0, quad omega_0=1/sqrt(L C) $",r"Series RLC; $alpha=R/(2L)$ [s⁻¹], $zeta=alpha/omega_0$. Under/critical/overdamped when $zeta<,=,>1$.",plot([lambda x:m.exp(-.2*x)*m.cos(x),lambda x:(1+x)*m.exp(-x)],(0,8),(-1,1),"ω₀t","normalized","under solid; critical dashed"),"Illustrative initial-state decay.","Damping ratio","ζ","Dimensionless damping relative to critical damping of a second-order system.")
]),
p("AC circuits & power","Sinusoidal steady state · RMS phasors",[
C("Sinusoid and RMS",r"$ v(t)=sqrt(2) V_('rms') cos(omega t+phi), quad omega=2 pi f $",r"$f$ [Hz], $omega$ [rad/s]. General RMS: $sqrt(1/T integral_0^T v^2 dif t)$; sinusoidal peak = √2 RMS.",plot([lambda x:m.cos(x)],(0,6.28),(-1,1),"ωt (rad)","v/Vpeak"),"Peak-normalized sine; RMS = 0.707 peak.","Root mean square","RMS","Square root of mean squared signal over the specified interval."),
C("Complex impedance",r"$ Z_R=R, quad Z_L=j omega L, quad Z_C=1/(j omega C) $",r"$j^2=-1$; $Z=V/I$ [Ω] with common frequency and linear time-invariant elements. Admittance $Y=1/Z$ [S].",impedance_triangle(),"Series impedance: real R, imaginary X.","Impedance","Z","Complex phasor voltage/current ratio at a specified frequency."),
C("Phasors & phase",r"$ Z=R+j X=abs(Z) e^(j theta), quad theta=arg V-arg I $",r"RMS complex amplitudes with $e^(j omega t)$ convention. Inductive load $X>0$ (I lags); capacitive $X<0$ (I leads).",vector_pair(),"Example: leading current (capacitive).","Phasor","V, I","Complex sinusoidal amplitude encoding RMS magnitude and phase."),
C("Series resonance",r"$ omega_0=1/sqrt(L C), quad Q=omega_0 L/R $",r"$Z=R+j(omega L-1/(omega C))$. Resonance cancels reactance; half-power bandwidth $Delta omega=R/L$ for series RLC.",plot([lambda x:1/m.sqrt(1+(2*(x-1/x))**2)],(.15,3),(0,1),"ω/ω₀","|I|/Imax"),"Example: Q=2; current peaks at resonance.","Quality factor","Q","Ratio of resonance frequency to half-power bandwidth for a simple resonator."),
C("Complex power",r"$ cal(S)=V I^*=P+j Q, quad abs(cal(S))=V_('rms') I_('rms') $",r"$P$ [W], $Q$ [var], $abs(cal(S))$ [VA]; $P=V I cos theta$, $Q=V I sin theta$. Passive sign convention.",line(50,87,240,87,arrow=True)+line(240,87,240,19,arrow=True)+line(50,87,240,19,arrow=True)+txt(145,103,"P (W)")+txt(266,52,"Q (var)")+txt(142,43,"|S| (VA)"),"Inductive complex power triangle.","Reactive power","Q","Imaginary part of complex sinusoidal power, representing periodic energy exchange."),
C("Power factor correction",r"$ Q_C=P(tan theta_1-tan theta_2), quad C=Q_C/(omega V^2) $",r"Single-phase shunt capacitor, sinusoidal RMS V; $Q_C$ is positive magnitude. Unity power factor target $theta_2=0$.",parallel(["R+jX","C"]),"Shunt capacitor supplies leading current.","Power factor","PF","Ratio of real power to apparent power; equals cosine of phase angle for sinusoidal waveforms."),
C("Balanced three-phase",r"$ P=sqrt(3) V_L I_L cos theta, quad Q=sqrt(3) V_L I_L sin theta $",r"RMS line voltage/current; Y: $V_L=sqrt(3)V_p$, $I_L=I_p$; Δ: $V_L=V_p$, $I_L=sqrt(3) I_p$.",plot([lambda x:m.cos(x),lambda x:m.cos(x-2*m.pi/3),lambda x:m.cos(x+2*m.pi/3)],(0,6.28),(-1,1),"ωt (rad)","phase voltages"),"Balanced phase voltages spaced 120°.","Three-phase power","P₃φ","Total real power of a balanced three-phase sinusoidal system."),
C("Frequency response: RC",r"$ H(j omega)=1/(1+j omega R C), quad f_c=1/(2 pi R C) $",r"Unloaded RC low-pass; gain $20 log_10 abs(H)$ [dB], cutoff −3.01 dB; phase $-arctan(omega R C)$.",plot([lambda x:1/m.sqrt(1+x*x)],(0,5),(0,1),"ωRC","|H|"),"First-order low-pass magnitude.","Cutoff frequency","fc","Frequency where first-order low-pass amplitude equals 1/√2 of DC gain.")
])],["https://openstax.org/details/books/university-physics-volume-2","https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/"])

def emit():
    manifest=[]
    for n,(slug,pages,sources) in sorted(chapters.items()):
        folder=CH/f"{n:02d}-{slug}";folder.mkdir(parents=True,exist_ok=True)
        assets=OUT/f"{n:02d}";assets.mkdir(parents=True,exist_ok=True)
        paths=[];terms=[]
        for i,(title,subtitle,cards) in enumerate(pages):
            ident=f"{n:02d}{chr(65+i)}"
            path=folder/f"{ident.lower()}.typ";paths.append(str(path.relative_to(ROOT)))
            parts=['#import "../../style/page.typ": page-header, page-footer, card',
                   '#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/'+f"{n:02d}/"+'" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)',
                   f'#page-header("{PART}", "{title}", "{ident}", "{subtitle}")',
                   '#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,']
            for j,c in enumerate(cards,1):
                key=f"{ident}-{j:02d}"
                file=assets/f"{key}.svg"
                file.write_text(svg(c["body"]),encoding="utf-8")
                import re
                formula=re.sub(r"_\('([A-Za-z0-9]+)'\)",r'_("\1")',c["formula"]).replace('curl ', 'nabla times ').replace('rank(', 'op("rank")(')
                facts=re.sub(r"_\('([A-Za-z0-9]+)'\)",r'_("\1")',c["facts"]).replace('curl ', 'nabla times ').replace('rank(', 'op("rank")(')
                # Source content uses Typst math; labels are escaped string literals.
                parts.append(f'  ec("{key}", {json.dumps(c["title"],ensure_ascii=False)}, [{formula}], [{facts}], "{key}", {json.dumps(c["caption"],ensure_ascii=False)}),')
                terms.append({"term":c["term"],"symbol":c["symbol"],"definition":c["definition"],"ref":key})
            parts.extend([')', '#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])'])
            if __import__("os").environ.get("FORMULA_WRITE_SOURCES")=="1": path.write_text("\n".join(parts)+"\n",encoding="utf-8")
        manifest.append({"number":n,"pages":paths,"terms":terms,"sources":sources})
    MAN.parent.mkdir(parents=True,exist_ok=True)
    MAN.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def diode():
    return line(20,54,102,54)+f'<polygon points="102,33 102,75 153,54" fill="white" stroke="black" stroke-width="1.5"/>'+line(153,30,153,77)+line(153,54,280,54)+txt(80,40,"A")+txt(205,40,"K")+line(65,91,224,91,arrow=True)+txt(145,105,"forward I")
def transistor():
    return line(50,55,120,55)+line(120,25,120,85)+line(120,40,200,15)+line(120,70,200,95,arrow=True)+txt(30,58,"B")+txt(218,18,"C")+txt(218,99,"E")
def mosfet():
    return line(75,26,75,84)+line(75,55,25,55)+line(97,26,97,84)+line(97,26,180,26)+line(97,84,180,84)+txt(15,58,"G")+txt(198,30,"D")+txt(198,88,"S")+line(118,44,118,66,arrow=True)+txt(152,56,"channel")
def opamp():
    return f'<polygon points="92,22 92,88 195,55" fill="white" stroke="black" stroke-width="1.5"/>'+line(20,38,92,38)+line(20,72,92,72)+line(195,55,270,55,arrow=True)+txt(105,41,"+")+txt(105,75,"−")+txt(30,29,"v+")+txt(30,90,"v−")+txt(270,43,"vo")
def switch():
    return line(10,55,85,55)+circle(85,55,4)+line(90,52,153,25)+circle(160,55,4)+line(164,55,290,55)+txt(124,15,"gate control")
def bridge():
    b=rect(115,24,70,60,"bridge")+line(10,42,115,42)+line(10,68,115,68)+txt(32,30,"AC")+line(185,42,290,42)+line(185,68,290,68)+txt(263,30,"+")+txt(263,83,"−")
    return b+txt(150,101,"four diode full-wave rectifier")
def samplehold():
    return plot([lambda x:m.sin(x),lambda x:m.sin(m.floor(x/.7)*.7)],(0,6.28),(-1,1),"ωt (rad)","normalized","input solid; hold dashed")
add(30,"electronics-semiconductors",[
p("Semiconductor devices","Device equations · low-frequency bias models",[
C("Carrier conductivity",r"$ sigma=q(n mu_n+p mu_p), quad rho=1/sigma $",r"$sigma$ [S/m], $q=1.602176634 times 10^(-19)$ C, concentrations [m⁻³], mobility [m²/(V·s)]. Low-field drift.",plot([lambda x:x],(0,3),(0,3),"carrier density (norm.)","σ (norm.)"),"One carrier dominates; mobility constant.","Carrier mobility","μ","Ratio of carrier drift speed to applied electric field in the low-field regime."),
C("Intrinsic and doped material",r"$ n p=n_i^2, quad n-p=N_D^+-N_A^- $",r"Thermal equilibrium, nondegenerate material, charge neutrality. $n,p,n_i$ [m⁻³]; donor/acceptor ion densities.",rect(22,25,122,60,"n-type: e⁻")+rect(156,25,122,60,"p-type: holes"),"Doping sets majority-carrier type.","Intrinsic carrier density","nᵢ","Equilibrium electron and hole density of undoped semiconductor."),
C("PN junction diode",r"$ I=I_S dot (e^(V/(eta V_T))-1), quad V_T=(k T)/q $",r"Ideal Shockley equation, $V_T approx 25.9$ mV at 300 K. $eta$ ideality factor; neglect breakdown/series resistance.",plot([lambda x:m.exp(x)-1],(-3,3),(-1,20),"V/(ηVT)","I/IS"),"Ideal diode forward exponential and reverse saturation.","Diode ideality factor","η","Dimensionless coefficient in the Shockley junction current relation."),
C("Diode small-signal model",r"$ r_d=eta V_T/(I_D+I_S) approx eta V_T/I_D $",r"$r_d$ [Ω], forward-biased with $I_D >> I_S$. Differential—not static V/I. Include series resistance at high current.",diode(),"Anode to cathode; forward current.","Differential resistance","r_d","Local derivative of voltage with respect to current at operating point."),
C("BJT bias and gain",r"$ I_C approx I_S e^(V_(B E)/V_T), quad I_C approx beta I_B $",r"NPN forward active, reverse-biased BC junction. $g_m=I_C/V_T$ [S], $r_pi=beta/g_m$ [Ω]. β varies with device and bias.",transistor(),"NPN symbol: emitter arrow out.","Transconductance","g_m","Small-signal derivative of output current with respect to control voltage."),
C("MOSFET regions",r"$ I_D=k[(V_(G S)-V_(T H))V_(D S)-V_(D S)^2/2] $",r"Long-channel NMOS, triode when $0<=V_(D S)<V_(G S)-V_(T H)$. $k=mu_n C_('ox') W/L$ [A/V²]; cutoff below threshold.",plot([lambda x:(x-x*x/2) if x<=1 else .5,lambda x:(2*x-x*x/2) if x<=2 else 2],(0,3),(0,2.1),"VDS (V)","ID/k (V²)","Vov=1, 2 V"),"Ideal triode to saturation output curves.","MOSFET overdrive","Vov","Gate-source voltage minus threshold voltage in enhancement MOSFET."),
C("MOSFET saturation",r"$ I_D=1/2 k (V_(G S)-V_(T H))^2, quad g_m=k V_('ov') $",r"Long-channel NMOS, $V_(D S)>=V_('ov')>0$. Neglect channel-length modulation; practical finite $r_o approx 1/(lambda I_D)$.",mosfet(),"Insulated gate controls channel conduction.","MOSFET saturation","I_D","Region of long-channel MOSFET operation where current is nearly independent of drain voltage."),
C("Bias, gain and thermal",r"$ A_v approx -g_m (R_D parallel r_o), quad T_j=T_a+P_D R_(theta J A) $",r"Common-source, source AC grounded, small-signal. Steady thermal model; resistance [K/W], dissipation [W].",flow(["signal","gm stage","load"]), "Linearize around quiescent operating point.","Thermal resistance","RθJA","Steady temperature rise per unit device dissipation from junction to ambient.")
]),
p("Analog & power electronics","Idealized amplifiers · conversion · logic",[
C("Ideal operational amplifier",r"$ v_o=A_('OL')(v_+-v_-), quad v_+ approx v_- $",r"Negative feedback, unsaturated, high open-loop gain; input current ≈0. Finite bandwidth, slew and output voltage limits.",opamp(),"Differential input and single output.","Virtual short","v+≈v−","Near-equality of ideal op-amp input voltages under stable negative feedback."),
C("Inverting / noninverting gain",r"$ A_('inv')=-R_f/R_i, quad A_('non')=1+R_f/R_g $",r"Ideal negative feedback, output not clipped. Input impedance for inverting stage $approx R_i$; noninverting ideally infinite.",plot([lambda x:-2*x,lambda x:2*x],(-1,1),(-2,2),"vi (V)","vo (V)","inv solid; noninv dashed"),"Example gains −2 and +2.","Closed-loop gain","A_v","Output-to-input voltage ratio with feedback connected."),
C("Rectifiers and smoothing",r"$ V_('DC') approx V_p-2 V_D, quad Delta V approx I_L/(2 f C) $",r"Full-wave bridge with reservoir capacitor, light ripple and near-constant load current; $f$ line frequency, ripple peak-to-peak.",plot([lambda x:abs(m.sin(x)),lambda x:1-.13*((x-m.pi/2)%m.pi)/m.pi],(0,6.28),(0,1.1),"ωt (rad)","v/Vp","rectified solid; envelope dashed"),"Idealized rectification with capacitor droop.","Ripple voltage","ΔV","Peak-to-peak periodic variation superposed on DC output."),
C("PWM buck converter",r"$ V_o=D V_i, quad Delta I_L=(V_i-V_o)D/(L f_s) $",r"Ideal steady continuous-conduction mode (CCM). $D=t_('on')/T_s$; ripple peak-to-peak; $0<D<1$.",plot([lambda x:1 if x%1<.4 else 0],(0,3),(0,1.1),"t/Ts","switch state"),"Duty D=0.4; ideal average = 0.4 Vi.","Duty cycle","D","Fraction of switching period during which a switch conducts."),
C("Boost converter",r"$ V_o=V_i/(1-D), quad Delta I_L=V_i D/(L f_s) $",r"Ideal CCM, periodic steady state, $0<=D<1$. Real voltage gain and efficiency limited by resistance, losses, duty.",plot([lambda x:1/(1-x)],(0,.8),(0,5),"D","Vo/Vi"),"Ideal gain diverges as duty approaches one.","Boost converter","V_o/V_i","Step-up switching converter; ideal CCM gain is reciprocal of off-duty fraction."),
C("Switch losses",r"$ P_('cond')=I_('rms')^2 R_('on'), quad P_('sw') approx 1/2 V I (t_r+t_f) f_s $",r"MOSFET resistive conduction; switching formula triangular overlap estimate; additional gate, capacitance, diode recovery losses.",switch(),"Ideal switch controlled by gate signal.","Switching loss","Psw","Mean power dissipated during finite voltage/current transitions."),
C("Digital logic & noise margins",r"$ N M_H=V_(O H)-V_(I H), quad N M_L=V_(I L)-V_(O L) $",r"Logical input/output thresholds in volts. Stable design positive margins; propagation delay measured between 50% transitions.",plot([lambda x:1 if x<.5 else 0],(0,1),(0,1),"Vin/VDD","Vout/VDD"),"Ideal inverter transfer characteristic.","Noise margin","NM","Voltage tolerance between guaranteed drive levels and receiver thresholds."),
C("ADC resolution & sampling",r"$ Delta=V_('FS')/2^N, quad S N R_('ideal') approx 6.02 N+1.76 $",r"Uniform N-bit ADC; Δ [V]. Ideal quantization noise $Delta/sqrt(12)$ RMS; SNR [dB] for full-scale sine, no distortion.",samplehold(),"Analog input and illustrative zero-order hold.","Quantization step","Δ","Nominal voltage interval between adjacent quantizer levels.")
])],["https://openstax.org/details/books/university-physics-volume-2","https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/","https://www.analog.com/en/resources/technical-articles/mt-001-taking-the-mystery-out-of-the-infamous-formula-snr-6-02n-1-76db-and-why-you-should-care.html"])
def transformer():
    b=""
    for x in [80,220]:
        for y in range(20,80,12):
            b+=f'<path d="M{x} {y} Q{x+(12 if x<150 else -12)} {y+6} {x} {y+12}" fill="none" stroke="black"/>'
    return b+line(135,12,135,94)+line(165,12,165,94)+txt(50,55,"N₁")+txt(250,55,"N₂")+txt(150,107,"mutual flux Φ")
def motor():
    return circle(150,54,47)+circle(150,54,22)+rect(80,32,28,44,"N")+rect(192,32,28,44,"S")+line(130,54,170,54,arrow=True)+txt(150,42,"rotor")+txt(150,109,"air gap and stator field",size=9)
def phasors3():
    b=""
    for i in range(3):
        t=-i*2*m.pi/3; x=150+40*m.cos(t);y=54-40*m.sin(t)
        b+=line(150,54,x,y,arrow=True)+txt(x+(10 if i==0 else -9),y+(-7 if i==0 else (12 if i==1 else -5)),("Va","Vb","Vc")[i])
    return b+circle(150,54,3)
add(31,"electrical-machines-power",[
p("Electrical machines","Magnetic conversion · speed and torque",[
C("Mechanical power",r"$ P_m=T omega_m, quad omega_m=2 pi n/60 $",r"$T$ [N·m], $n$ [rpm], $omega_m$ [rad/s], $P$ [W]. Efficiency $eta=P_('out')/P_('in')$; include electrical/mechanical loss.",plot([lambda x:x],(0,4),(0,4),"speed (norm.)","power (norm.)"),"Constant torque: mechanical power ∝ speed.","Shaft power","P_m","Mechanical energy transfer rate as torque times angular speed."),
C("Transformer ideal ratios",r"$ V_1/V_2=N_1/N_2=I_2/I_1, quad Z_1=(N_1/N_2)^2 Z_2 $",r"Sinusoidal ideal transformer, RMS magnitudes, polarity per dot convention. Neglect leakage, magnetizing current and losses.",transformer(),"Common magnetic flux links primary and secondary.","Turns ratio","a=N₁/N₂","Ratio of transformer primary to secondary turns governing ideal voltage and reflected impedance."),
C("Transformer EMF & core",r"$ V_('rms')=4.44 f N Phi_('max') $",r"Sinusoidal core flux; $Phi_('max')$ [Wb]. Excess V/f causes saturation; hysteresis and eddy currents dissipate power.",plot([lambda x:1.1*m.tanh(2*x)],(-2,2),(-1.2,1.2),"H (norm.)","B (norm.)"),"Illustrative single-valued saturation curve (not hysteresis).","Magnetic saturation","Bsat","Region where increasing magnetizing field yields little increase in magnetic flux density."),
C("DC machine",r"$ E=k_e omega_m, quad T=k_t I_a, quad V=E+R_a I_a $",r"Constant flux PM or separately excited motor; DC steady state, neglect brush loss. Coherent SI $k_e=k_t$ numerically.",plot([lambda x:1-x],(0,1),(0,1),"speed/no-load speed","torque/stall torque"),"Fixed voltage, ideal linear torque-speed characteristic.","Back EMF","E","Voltage induced by motor rotation, opposing applied voltage in motor operation."),
C("Rotating magnetic field",r"$ n_s=120 f/P, quad omega_s=2 pi f/p $",r"$P$ poles, $p=P/2$ pole pairs; synchronous mechanical speed n [rpm], f [Hz]. Balanced sinusoidal stator currents.",motor(),"Idealized two-pole cross-section.","Synchronous speed","n_s","Mechanical rotation speed of stator magnetic field at specified electrical frequency and pole count."),
C("Induction machine slip",r"$ s=(n_s-n)/n_s, quad f_r=abs(s) f $",r"Rotor frequency [Hz], motoring $0<s<1$, synchronous $s=0$, generating $s<0$. Air-gap power rotor loss $s P_g$ in motoring.",plot([lambda x:2*x*.2/(x*x+.2*.2)],(0,1),(0,1),"slip s","T/Tmax"),"Approximate torque-slip, peak at s=0.2.","Slip","s","Fractional difference between synchronous and rotor mechanical speed."),
C("PMSM torque (dq frame)",r"$ T_e=3/2 p[psi_f i_q+(L_d-L_q)i_d i_q] $",r"Peak-valued dq currents, sinusoidal flux, rotor-oriented reference, p pole pairs; ψ [Wb], L [H]. Surface PM: $L_d approx L_q$.",line(48,85,265,85,arrow=True)+line(48,85,48,13,arrow=True)+line(48,85,196,45,arrow=True)+txt(275,103,"d")+txt(36,12,"q")+txt(205,34,"i"),"Current vector resolved into rotor d and q axes.","dq reference frame","d,q","Rotating orthogonal axes aligned with rotor magnetic flux and quadrature direction."),
C("Electrical drive limits",r"$ J (dif omega_m)/(dif t)=T_e-T_L-B omega_m $",r"Inertia [kg·m²], damping B [N·m·s/rad]. Current-limited constant torque; voltage-limited flux weakening often constant power.",plot([lambda x:1 if x<=1 else 1/x,lambda x:x if x<=1 else 1],(0,3),(0,1.1),"speed/base speed","normalized","torque solid; power dashed"),"Ideal torque and power envelope.","Flux weakening","ψ","Reduction of effective machine flux to permit operation above base speed under voltage constraint.")
]),
p("Power systems","AC networks · energy · transmission",[
C("Power and energy",r'$ E=integral P dif t, quad 1 "kWh"=3.6 "MJ" $',r"Power [W]; energy [J]. Mean power = energy divided by duration. Meter energy use in kWh; peak demand distinct.",plot([lambda x:2 if x<1 else (1 if x<3 else 3)],(0,4),(0,3.2),"t (h)","P (kW)"),"Area under load profile gives kWh.","Electrical energy","E","Time integral of electrical power."),
C("Balanced system bases",r"$ I_b=S_b/(sqrt(3) V_b), quad Z_b=V_b^2/S_b $",r"Three-phase aggregate apparent power base and line-line voltage base. Per unit $x_('pu')=x/x_b$; bases must be consistent across transformer.",phasors3(),"Balanced 120° voltage phasors.","Per-unit system","pu","Dimensionless normalization of electrical quantities to selected base values."),
C("Line transfer & losses",r"$ Delta V approx I(R cos theta+X sin theta), quad P_('loss')=3 I^2 R $",r"Per-phase impedance, balanced load, small voltage drop; line-line drop ≈√3 per-phase drop. I RMS [A], R,X [Ω].",series(["R","jX","load"],"Vs"),"Short-line equivalent per phase.","Line loss","P_loss","Real power dissipated by resistive transmission conductors."),
C("Lossless power-angle",r"$ P_('3ph')=3 V_s V_r/X sin delta $",r"Per-phase RMS magnitudes, pure series reactance, balanced steady state; $delta=angle V_s-angle V_r$. Peak at 90° in ideal model.",plot([lambda x:m.sin(x)],(0,3.14),(0,1),"δ (rad)","P/Pmax"),"Lossless line steady transfer characteristic.","Power angle","δ","Phase-angle difference between sending and receiving bus voltages."),
C("Power flow nodal equation",r"$ I_i=sum_j Y_(i j) V_j, quad S_i=V_i I_i^* $",r"Complex bus injections; network Y matrix in siemens, per-phase or consistent per-unit conventions. PQ/PV/slack buses.",circle(70,55,12,"1")+circle(230,55,12,"2")+line(82,55,218,55)+txt(150,45,"Y₁₂")+line(70,67,70,98)+line(230,67,230,98)+txt(70,109,"load")+txt(230,109,"source"),"Two interconnected buses and injections.","Bus admittance matrix","Ybus","Matrix mapping complex bus voltages to injected currents in an AC network."),
C("Symmetrical components",r"$ V_0=(V_a+V_b+V_c)/3, quad V_1=(V_a+a V_b+a^2 V_c)/3 $",r"$a=e^(j 2pi/3)$; $V_2=(V_a+a^2 V_b+a V_c)/3$. Decompose any unbalanced phasor set into zero/positive/negative sequence.",phasors3(),"Positive-sequence balanced set.","Symmetrical components","V₀,V₁,V₂","Zero-, positive-, and negative-sequence phasor components of an unbalanced three-phase system."),
C("Fault current estimate",r"$ I_('sc')=V_('th')/Z_('th'), quad S_('sc')=sqrt(3)V_L abs(I_('sc')) $",r"Balanced bolted 3-phase fault, per-phase pre-fault Thévenin voltage and impedance. RMS symmetrical current; DC offset not included.",series(["Zth","short"],"Vth"),"Simplified symmetrical fault equivalent.","Short-circuit apparent power","Ssc","Three-phase apparent power associated with a specified symmetrical short-circuit current."),
C("Power electronics in grid",r"$ eta=P_('out')/P_('in'), quad P_('loss')=P_('in')-P_('out') $",r"Measure real power at terminals, use steady-state averaged values. Energy balance includes stored energy during transients.",flow(["AC","rectifier","DC link","inverter","AC"]), "Back-to-back AC/DC/AC power conversion.","Conversion efficiency","η","Ratio of useful real output power to input power in steady operation.")
])],["https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/","https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/"])

def stems(values,xlabels=None):
    n=len(values);b=line(18,84,290,84)
    hi=max(1,max(abs(v) for v in values))
    for i,v in enumerate(values):
        x=30+i*245/max(1,n-1);y=84-64*v/hi
        b+=line(x,84,x,y)+circle(x,y,2.4)
        b+=txt(x,100,str(xlabels[i] if xlabels else i),size=9)
    return b+txt(15,13,"amplitude",anchor="start",size=9)+txt(285,109,"n",size=9)
def spectrum():
    b=line(30,85,285,85)+line(155,13,155,90)
    for x in [80,230]:
        b+=line(x,85,x,25)+circle(x,25,3)
    return b+txt(80,100,"−f₀")+txt(155,100,"0")+txt(230,100,"+f₀")+txt(282,100,"f (Hz)")+txt(155,15,"|X(f)|")
def polezero(poles,zeros=(),label="s plane"):
    b=line(20,54,280,54,arrow=True)+line(150,103,150,6,arrow=True)+txt(280,68,"Re")+txt(164,13,"Im")
    for x,y in poles:
        xx=150+x*45;yy=54-y*30
        b+=line(xx-4,yy-4,xx+4,yy+4)+line(xx-4,yy+4,xx+4,yy-4)
    for x,y in zeros:
        b+=circle(150+x*45,54-y*30,5)
    return b+txt(55,105,label)
def unitcircle():
    b=line(15,55,285,55)+line(150,105,150,5)+f'<circle cx="150" cy="55" r="44" fill="none" stroke="black" stroke-width="1.2"/>'+txt(199,50,"1")+txt(282,68,"Re")+txt(165,12,"Im")
    for t in [-.8,.8]:
        x=150+30*m.cos(t);y=55+30*m.sin(t)
        b+=line(x-4,y-4,x+4,y+4)+line(x-4,y+4,x+4,y-4)
    return b
def blocksum():
    return rect(18,20,78,26,"x[n]")+rect(18,67,78,26,"h[n]")+line(96,33,133,53,arrow=True)+line(96,80,133,53,arrow=True)+circle(150,53,16,"*")+line(166,53,205,53,arrow=True)+rect(205,40,76,26,"y[n]")
def sampled():
    b=plot([lambda x:m.sin(x)],(0,6.28),(-1,1),"ωt (rad)","x")
    for n in range(10):
        x=n*6.28/9;y=m.sin(x);xx=45+x/6.28*240;yy=87-(y+1)/2*75
        b+=line(xx,49.5,xx,yy)+circle(xx,yy,2.8)
    return b
add(32,"signals-dsp",[
p("Signals & sampling","Continuous and discrete · spectra and convolution",[
C("Signal energy and power",r"$ E=integral_(-infinity)^infinity abs(x(t))^2 dif t, quad P=lim_(T->infinity) 1/T integral_(-T/2)^(T/2) abs(x)^2 dif t $",r"Signal-energy units amplitude²·s; mean-square power amplitude² (physical watts only with impedance normalization). Discrete use sums.",plot([lambda x:m.exp(-x*x)],(-3,3),(0,1.1),"time (norm.)","|x|²"),"Finite-energy pulse (area under curve).","Signal energy","E","Integral or sum of squared signal magnitude over all time."),
C("Sampling theorem",r"$ x[n]=x(n T_s), quad f_s=1/T_s, quad f_s>2 B $",r"Uniform samples, bandlimited baseband signal |f|≤B [Hz]. Ideal reconstruction by sinc; anti-alias filtering before ADC.",sampled(),"Samples at equal time spacing.","Nyquist rate","2B","Twice highest baseband frequency, the ideal minimum sampling rate for reconstruction."),
C("Aliasing",r"$ f_('alias')=abs(f-k f_s), quad f_('alias')<=f_s/2 $",r"Choose integer k folding real-tone frequency into Nyquist band. Frequencies separated by integer $f_s$ share samples.",plot([lambda x:m.cos(x),lambda x:m.cos(3*x)],(0,6.28),(-1,1),"normalized time","amplitude","two analog tones"),"At ωt = 0, π/2, π, 3π/2, 2π, samples coincide.","Aliasing","f_alias","Irreversible ambiguity of frequencies producing identical sampled values."),
C("LTI convolution",r"$ y[n]=sum_(k=-infinity)^infinity x[k] h[n-k] $",r"Linear time-invariant discrete system; h impulse response. Continuous analog uses convolution integral. Output superposition of shifted impulses.",blocksum(),"Convolution combines input with impulse response.","Impulse response","h[n]","Response of a linear time-invariant system to a unit impulse."),
C("Fourier transform",r"$ X(f)=integral_(-infinity)^infinity x(t)e^(-j 2 pi f t) dif t $",r"Inverse uses $+j 2 pi f t$ and integration over f. Real signal: $X(-f)=X(f)^*$. Transform units amplitude·s.",spectrum(),"Real cosine: symmetric spectral lines.","Fourier spectrum","X(f)","Complex frequency representation of a time-domain signal."),
C("DFT and inverse",r"$ X[k]=sum_(n=0)^(N-1) x[n] e^(-j 2pi k n/N) $",r"$x[n]=1/N sum_k X[k]e^(j 2pi k n/N)$. Bin spacing $Delta f=f_s/N$; bins above N/2 map to negative frequencies.",stems([0,4,0,0,0,0,0,4]),"N=8, real one-bin cosine gives conjugate pair.","Discrete Fourier transform","DFT","Finite complex sinusoidal decomposition of a sampled sequence."),
C("Parseval & correlation",r"$ sum_n abs(x[n])^2=1/N sum_k abs(X[k])^2 $",r"N-point DFT convention above. Cross-correlation $r_(x y) [l]=sum_n x[n+l] y[n]^*$; autocorrelation $y=x$.",stems([1,2,3,2,1],[-2,-1,0,1,2]),"Autocorrelation of a length-three unit pulse.","Autocorrelation","rxx","Similarity of a signal with its shifted complex conjugate."),
C("Spectral leakage & windowing",r"$ x_w [n]=x[n]w[n], quad w_('Hann')[n]=1/2(1-cos(2pi n/(N-1))) $",r"Symmetric Hann, N>1. Reduces sidelobes at cost of mainlobe width; correct coherent gain for tone amplitude. Zero-padding interpolates bins.",plot([lambda x:1,lambda x:(1-m.cos(2*m.pi*x))/2],(0,1),(0,1.1),"n/(N−1)","w[n]","rect solid; Hann dashed"),"Time-domain windows.","Spectral leakage","w[n]","Spreading of spectral energy across DFT bins caused by finite observation/window.")
]),
p("Digital filters & spectra","Transfer functions · stability · frequency response",[
C("Z transform and transfer",r"$ X(z)=sum_n x[n]z^(-n), quad H(z)=Y(z)/X(z) $",r"Specify region of convergence; DTFT on $z=e^(j Omega)$ only if unit circle included. Rational H under zero initial conditions.",unitcircle(),"Stable causal example poles inside unit circle.","Z transform","X(z)","Complex power-series representation of a discrete-time signal with region of convergence."),
C("FIR digital filter",r"$ y[n]=sum_(k=0)^M b_k x[n-k], quad H(z)=sum_(k=0)^M b_k z^(-k) $",r"No recursion, finite impulse length M+1; stable for finite coefficients. Symmetric coefficients yield linear phase.",stems([.2,.2,.2,.2,.2]),"Example: length-five moving average.","Finite impulse response","FIR","Filter with finite-duration impulse response."),
C("IIR digital filter",r"$ y[n]=sum_(k=0)^M b_k x[n-k]-sum_(k=1)^N a_k y[n-k] $",r"$a_0=1$, rational H. Causal stable iff all uncancelled poles inside unit circle. Numerical quantization may alter poles.",stems([1,.7,.49,.343,.2401,.168,.118]),"One-pole IIR response, a=0.7.","Infinite impulse response","IIR","Recursive filter with generally nonzero impulse response for indefinitely long time."),
C("Moving-average response",r"$ abs(H(e^(j Omega)))=abs((sin(N Omega/2))/(N sin(Omega/2))) $",r"N equal weights 1/N. DC limit 1; group delay (N−1)/2 samples; zeros at $Omega=2pi k/N$ except DC multiples of 2π.",plot([lambda x:1 if abs(x)<1e-8 else abs(m.sin(5*x/2)/(5*m.sin(x/2)))],(0,3.14),(0,1),"Ω (rad/sample)","|H|"),"N=5; periodic nulls reject specific frequencies.","Moving average","N","FIR filter output equal to average of N successive input samples."),
C("Frequency in discrete time",r"$ Omega=2 pi f/f_s, quad H(e^(j Omega))=sum_n h[n]e^(-j Omega n) $",r"$Omega$ [rad/sample], normalized to f_s. Magnitude in dB $20 log_10 abs(H)$; phase unwrap before differentiation.",plot([lambda x:1/m.sqrt(1+4*m.sin(x/2)**2)],(0,3.14),(0,1.1),"Ω (rad/sample)","|H|"),"Illustrative low-pass magnitude on Nyquist interval.","Normalized angular frequency","Ω","Discrete-time angular frequency in radians per sample."),
C("Group delay",r"$ tau_g (Omega)=-(dif arg H(e^(j Omega)))/(dif Omega) $",r"Units samples; convert to seconds by multiplying $T_s$. Linear-phase FIR group delay constant away from magnitude zeros.",plot([lambda x:-2*x],(0,3.14),(-6.28,0),"Ω (rad/sample)","phase (rad)"),"Phase slope −2 → delay two samples.","Group delay","τ_g","Negative derivative of unwrapped phase with respect to angular frequency."),
C("PSD periodogram (two-sided)",r"$ S_(x x) [k]=abs(X_w [k])^2/(f_s sum_n w[n]^2) $",r"Windowed DFT; units amplitude²/Hz, white-noise density independent of bin width. One-sided double interior bins only.",stems([.5,.9,.4,1,.6,.7,.3,.8]),"Example noisy periodogram; averaging lowers variance.","Power spectral density","PSD","Mean-square signal power per unit bandwidth."),
C("Decimation and interpolation",r"$ y[n]=x[M n], quad f_('out')=f_s/M $",r"Low-pass anti-alias before downsample M; interpolation upsample L by inserting zeros, filter images, scale appropriate gain.",flow(["LPF","↓ M","output"]), "Integer decimation chain; cutoff ≤ fs/(2M).","Decimation","M","Reduction of sampling rate by keeping every M-th filtered sample.")
])],["https://www.dspguide.com/","https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/"])
add(33,"control-system-identification",[
p("Feedback control","Dynamic systems · feedback and stability",[
C("State-space model",r"$ dot(bold(x))=A bold(x)+B bold(u), quad bold(y)=C bold(x)+D bold(u) $",r"Continuous LTI model; states/inputs/outputs with physical units. $G(s)=C(s I-A)^(-1)B+D$ for zero initial state.",flow(["input u","states x","output y"]), "State dynamics and measured output map.","State-space model","A,B,C,D","First-order differential equations for internal state and algebraic output relation."),
C("Feedback sensitivity",r"$ T=G C/(1+G C), quad S=1/(1+G C), quad S+T=1 $",r"SISO unity negative feedback; C controller, G plant. Closed-loop characteristic $1+G C=0$. Stable interconnection required.",feedback(),"Reference r, tracking error, control, output y.","Sensitivity function","S","Ratio describing closed-loop sensitivity to disturbances and model variation."),
C("First-order step",r"$ G(s)=K/(tau s+1), quad y(t)=K(1-e^(-t/tau)) $",r"Unit step, zero initial state, $tau>0$ [s]. 63.2% at τ; 2% settling about 4τ. DC gain K.",plot([lambda x:1-m.exp(-x)],(0,5),(0,1),"t/τ","y/K"),"Stable first-order unit-step response.","Time constant","τ","Characteristic first-order response time to reach 1−e⁻¹ of final change."),
C("Second-order response",r"$ G(s)=omega_n^2/(s^2+2 zeta omega_n s+omega_n^2) $",r"Canonical no-zero normalized system. For $0<zeta<1$: $M_p=e^(-pi zeta/sqrt(1-zeta^2))$; $t_s approx 4/(zeta omega_n)$ (2%).",plot([lambda t:1-m.exp(-.3*t)*(m.cos(m.sqrt(.91)*t)+.3/m.sqrt(.91)*m.sin(m.sqrt(.91)*t)),lambda t:1-(1+t)*m.exp(-t)],(0,10),(0,1.5),"ωnt","y","ζ=.3 solid; ζ=1 dashed"),"Unit step: underdamped vs critically damped.","Overshoot","Mp","Peak response exceeding final value, expressed as fraction of final change."),
C("Stability and poles",r'$ "continuous:" Re(s_i)<0, quad "discrete:" abs(z_i)<1 $',r"Finite-dimensional asymptotic stability requires all system eigenvalues strictly in indicated region; transfer poles alone may hide internal modes.",polezero([(-1,1),(-1,-1),(-2,0)]),"Stable continuous left-half-plane poles.","Asymptotic stability","sᵢ,zᵢ","All zero-input state perturbations decay to equilibrium as time advances."),
C("PID control",r"$ u=K_p e+K_i integral e dif t+K_d (dif e)/(dif t) $",r"Parallel ideal form. Use filtered derivative, anti-windup for saturation, sample-aware discrete implementation. Gains depend on physical units.",feedback(),"PID as controller C(s) in unity feedback.","PID controller","Kp, Ki, Kd","Feedback controller combining proportional, integral and derivative error terms."),
C("Gain & phase margins",r"$ P M=180 degree+arg L(j omega_c), quad G M=1/abs(L(j omega_p)) $",r"$L=C G$ open loop; $abs(L(j omega_c))=1$, phase −180° at $omega_p$. Multiple crossings require full Nyquist analysis.",plot([lambda x:20*m.log10(3/m.sqrt(1+x*x))],(0,10),(-12,10),"ωτ","gain (dB)"),"Gain crossover where curve meets 0 dB.","Phase margin","PM","Angular distance to −180° phase at unity loop-gain frequency."),
C("Controllability/observability",r"$ rank([B, A B, dots, A^(n-1)B])=n $",r"Observable iff $rank([C; C A; dots; C A^(n-1)])=n$ (vertical stack). Finite-dimensional LTI with state dimension n.",flow(["u","A,B states","C output"]), "Input influences state; output reveals state.","Controllability","rank Cc","Ability to drive all state components between arbitrary states in finite time.")
]),
p("System identification","Data, estimation · model validation",[
C("Parametric model",r"$ y_k=phi_k^T theta+epsilon_k, quad bold(y)=Phi theta+bold(epsilon) $",r"Regressor φ from inputs, measured states or past outputs. θ physical/empirical parameters. Check identifiability and excitation.",flow(["inputs","model θ","prediction"]), "Compare measured and predicted outputs.","Regressor","φ","Known vector of explanatory variables used to predict a dependent measurement."),
C("Least-squares estimator",r"$ hat(theta)=arg min_theta norm(bold(y)-Phi theta)^2 $",r"Full column rank: $(Phi^T Phi)^(-1)Phi^T bold(y)$; numerical QR/SVD preferable to explicit inverse. Units follow model.",plot([lambda x:.7*x+.2],(0,4),(0,3.2),"regressor x","output y")+circle(52,78,2)+circle(114,65,2)+circle(172,46,2)+circle(230,31,2),"Linear fit through illustrative noisy observations.","Least squares","θ̂","Parameter estimate minimizing squared residual norm."),
C("Weighted / regularized LS",r"$ hat(theta)=(Phi^T W Phi+lambda I)^(-1)Phi^T W bold(y) $",r"$W$ positive definite, ridge $lambda>=0$ after appropriate scaling. Inverse exists for lambda>0. λ trades variance against bias.",plot([lambda x:1/(1+x)],(0,5),(0,1),"λ (scaled)","coefficient shrinkage"),"One-dimensional ridge shrinkage, normalized singular value 1.","Ridge regularization","λ","Nonnegative penalty strength discouraging large parameter norm."),
C("ARX model",r"$ y_k=-sum_(i=1)^p a_i y_(k-i)+sum_(j=0)^q b_j u_(k-d-j)+e_k $",r"Discrete autoregression with exogenous input; delay d samples; least squares suitable under appropriate noise assumptions. Validate residuals.",flow(["u delay","B(z)/A(z)","y"]), "ARX input/output difference equation with delay.","ARX model","A(z),B(z)","Autoregressive model of output using past output and exogenous input samples."),
C("First-order plant fit",r"$ y_(k+1)=a y_k+b u_k, quad tau=-T_s/(ln a), quad K=b/(1-a) $",r"Zero-order hold, stable real pole $0<a<1$, piecewise-constant input, zero offset. Fit a,b with matched time stamps.",plot([lambda x:1-m.exp(-x),lambda x:1-m.exp(-.6*x)],(0,5),(0,1),"time (normalized)","y/K","τ=1; slower dashed"),"Fit transient response, not only steady state.","First-order identification","a,b","Estimate discrete pole and input gain to recover continuous gain/time constant under a hold model."),
C("Recursive least squares",r"$ K_k=(P_(k-1) phi_k)/(lambda+phi_k^T P_(k-1) phi_k) $",r"$hat(theta)_k=hat(theta)_(k-1)+K_k dot (y_k-phi_k^T hat(theta)_(k-1))$; $P_k=(P_(k-1)-K_k phi_k^T P_(k-1))/lambda$, $0<lambda<=1$.",flow(["prediction","residual","update θ"]), "Online adaptation by innovations.","Forgetting factor","λ","Exponential weighting of historical data in recursive estimation."),
C("Validation metrics",r"$ R M S E=sqrt(1/N sum_k e_k^2), quad e_k=y_k-hat(y)_k $",r"Evaluate on separate data; units of output. $R^2=1- sum e^2/sum(y-overline(y))^2$; may be negative; undefined constant y.",plot([lambda x:m.sin(x),lambda x:.9*m.sin(x-.18)],(0,6.28),(-1,1),"ωt","output","measured solid; predicted dashed"),"Prediction residual from model mismatch.","Root mean square error","RMSE","Square root of mean squared prediction error."),
C("Excitation & residual tests",r"$ Phi^T Phi>0, quad rho_e [l]=(r_(e e) [l])/(r_(e e) [0]) $",r"Require positive-definite Gram matrix on data; persistent excitation supports identifiability; test residual whiteness and input correlation on held-out data. Check model structure.",stems([.08,.06,.03,.1,1,.1,.03,.06,.08],[-4,-3,-2,-1,0,1,2,3,4]),"Illustrative near-white normalized residual ACF.","Persistent excitation","ΦᵀΦ","Input/regressor variability sufficient to identify all model parameters.")
])],["https://ctms.engin.umich.edu/CTMS/index.php?aux=Home","https://ocw.mit.edu/courses/6-241j-dynamic-systems-and-control-spring-2011/","https://ocw.mit.edu/courses/6-435-system-identification-spring-2005/"])
if __name__=="__main__":emit()
