"""Generate science supplement pages and monochrome vector plots.
Run from the repository with Python 3; only standard library required.
"""
from pathlib import Path
from math import *
from xml.sax.saxutils import escape
import json
import re

ROOT=Path(__file__).resolve().parents[1]
META=[]
def curve(f, lo, hi, n=100):
    return [(lo+(hi-lo)*i/n, f(lo+(hi-lo)*i/n)) for i in range(n+1)]
def graph(path,xlab,ylab,series, xr=None, yr=None, notes=()):
    # All coordinates physical or explicitly dimensionless. Separate line styles.
    w,h=330,135; l,r,b,t=55,315,106,12
    pts=[p for _,seq in series for p in seq]
    xmin,xmax=xr or (min(x for x,y in pts),max(x for x,y in pts))
    ymin,ymax=yr or (min(y for x,y in pts),max(y for x,y in pts))
    if xmin==xmax: xmax+=1
    if ymin==ymax: ymax+=1
    X=lambda x:l+(x-xmin)*(r-l)/(xmax-xmin)
    Y=lambda y:b-(y-ymin)*(b-t)/(ymax-ymin)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="white"/><g fill="black" font-family="serif" font-size="11">']
    def tick(v):
        return f"{v:.0f}" if abs(v)>=100 else f"{v:.3g}"
    for i in range(5):
        x=xmin+(xmax-xmin)*i/4; y=ymin+(ymax-ymin)*i/4
        out.append(f'<path d="M {X(x):.2f} {b} V {t} M {l} {Y(y):.2f} H {r}" stroke="#ddd" stroke-width=".7" fill="none"/>')
        out.append(f'<text x="{X(x):.2f}" y="{b+11}" text-anchor="middle">{tick(x)}</text><text x="{l-4}" y="{Y(y)+3:.2f}" text-anchor="end">{tick(y)}</text>')
    out.append(f'<path d="M {l} {t} V {b} H {r}" stroke="black" stroke-width="1" fill="none"/>')
    out.append(f'<text x="{(l+r)/2}" y="132" text-anchor="middle">{escape(xlab)}</text><text transform="translate(11 {(b+t)/2}) rotate(-90)" text-anchor="middle">{escape(ylab)}</text>')
    for i,(name,seq) in enumerate(series):
        coords=' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in seq)
        dash=['',' stroke-dasharray="6 3"',' stroke-dasharray="2 2"',' stroke-dasharray="9 3 2 3"'][i%4]
        if len(seq)==1:
            x,y=seq[0]; out.append(f'<circle cx="{X(x):.2f}" cy="{Y(y):.2f}" r="2.8" fill="black"/>')
        else: out.append(f'<polyline points="{coords}" stroke="black" stroke-width="1.6" fill="none"{dash}/>')
        if name:
            xx=80+i*76
            out.append(f'<path d="M {xx-16} 6 h 14" stroke="black" stroke-width="1.3"{dash}/><text x="{xx}" y="9" font-size="9">{escape(name)}</text>')
    for x,y,n in notes:
        out.append(f'<text x="{X(x):.2f}" y="{Y(y):.2f}" font-size="11">{escape(n)}</text>')
    out.append('</g></svg>')
    path.write_text(''.join(out))
def lin(a,b): return [a,b]
def g(x,y,*series, xr=None,yr=None,notes=()):
    return (x,y,series,xr,yr,notes)
def p(f,lo,hi,label=""): return label,curve(f,lo,hi)
def line(a,b,label=""): return label,lin(a,b)
def pts(data,label=""): return label,data

def chapter(num,slug,title,part,subtitle,cards,sources):
    folder=ROOT/f"src/chapters/{num}-{slug}"; asset=ROOT/f"assets/chapters/{num}"
    folder.mkdir(parents=True,exist_ok=True);asset.mkdir(parents=True,exist_ok=True)
    path=folder/"supplement.typ"
    a=['#import "../../style/page.typ": page-header, page-footer, card',
    f'#page-header("{part}", "{title}", "{num}", "{subtitle}")',
    '#grid(columns: (1fr,1fr), gutter: 2mm, row-gutter: 0mm,']
    terms=[]
    for j,(name,formula,facts,plot,caption,term,symbol,definition) in enumerate(cards,9):
        ident=f"{num}.{j:02}"
        graph(asset/f"supplement-{j:02}.svg",*plot)
        a.append(f'  card("{ident}", "{name}", [$ {formula} $], [{facts}], image("../../../assets/chapters/{num}/supplement-{j:02}.svg", width: 100%, height: 33.6mm, fit: "contain"), [{caption}]),')
        terms.append(dict(term=term,symbol=symbol,definition=definition,ref=ident))
    a+=[')', '#page-footer([SI units unless stated. Schematics and model examples illustrate relationships, not material-specific design allowables.])']
    labels=set("pH pK pOH pKa pKb HA Aminus Hplus OH Ksp eq red ox cell cathode anode erfc Re exp sol acid base vac atom max min ref crit eff artanh rec src total obs EM BCC FCC HCP APF SC HKL hkl TDSE Ekin obs emit".split())
    body='\n'.join(a)+'\n'
    body=re.sub(r'\$([^$]+)\$',lambda m:'$'+re.sub(r'(?<![A-Za-z])([A-Za-z][A-Za-z0-9]*)(?![A-Za-z0-9])',lambda k:'"'+k[0]+'"' if k[0] in labels and k[0]!='exp' else k[0],m[1])+'$',body)
    if __import__("os").environ.get("FORMULA_WRITE_SOURCES")=="1": path.write_text(body)
    META.append(dict(number=num,pages=[str(path.relative_to(ROOT))],terms=terms,sources=sources))

def strong_titration(v):
    c=(.1*.025-.1*v/1000)/(.025+v/1000)
    # Charge balance and water autoionization; numerically stable root.
    hp=(c+sqrt(c*c+4e-14))/2 if c>=0 else 2e-14/(sqrt(c*c+4e-14)-c)
    return -log10(hp)

chapter(34,"chemistry","Chemical Equilibria & Kinetics","CHEMISTRY","Acid–base systems · kinetics · redox · solubility",[
("Acid dissociation","K_a=(a_(H^+) a_(A^-))/a_(HA); quad pK_a=-log_10 K_a","Weak monoprotic acid HA. $K_w=a_(H^+)a_(OH^-)$; $pH+pOH=pK_w approx 14$ at 25 °C in water. pKa smaller means stronger acid in the same solvent.",g("pH","ionized acid fraction",p(lambda h:1/(1+10**(4.76-h)),0,10)), "Acetic acid pKa = 4.76; ideal dilute solution","Acid dissociation constant","K_a","Equilibrium constant of acid dissociation expressed in dimensionless activities."),
("Buffer equilibrium","pH=pK_a+log_10 (a_(A^-)/a_(HA))","Henderson–Hasselbalch relation for conjugate weak acid/base pair. Activities approximated by relative concentrations in dilute solution; useful buffering near pKa. Capacity depends on total concentration.",g("log₁₀(base/acid)","pH",line((-2,2.76),(2,6.76)),notes=[(0,4.76,"equal amounts")]), "Acetate buffer, pKa = 4.76","Buffer solution","pKa","Solution containing conjugate acid/base species that resists pH change for small additions of acid or base."),
("Strong acid titration","c_a V_a=c_b V_b","At equivalence for monoprotic acid and monovalent base. Away from equivalence calculate excess strong acid/base over total volume. Water autoionization determines pH very close to equivalence.",g("base added [mL]","pH",p(strong_titration,0,50, "")), "25 mL 0.1 M acid titrated with 0.1 M base, 25 °C","Equivalence point","V_eq","Titration point at which the titrant amount exactly equals stoichiometric analyte demand."),
("Rate law and reaction order","r=k c_A^m c_B^n; quad r=-(1/a)(dif c_A)/(dif t)","For reaction aA + bB → products at constant volume. Orders m,n measured, not generally stoichiometric coefficients. For single reactant, zero order $c=c_0-k t$, second order $1/c=1/c_0+k t$.",g("normalized time","c/c₀",p(lambda t:max(0,1-t),0,1.0,"zero"),p(lambda t:exp(-t),0,3,"first"),p(lambda t:1/(1+t),0,3,"second")), "Rate order examples with initial concentration normalized","Reaction order","m,n","Exponent describing dependence of reaction rate on a species concentration."),
("Arrhenius kinetics","k=A e^(-E_a/(R T)); quad ln k=ln A-E_a/(R T)","Empirical temperature dependence within fixed mechanism. $E_a$ J/mol; $A$ same units as rate constant k; T K. Slope of ln k versus 1/T gives $-E_a/R$.",g("1000/T [K⁻¹]","ln(k/A)",p(lambda u:-6000*u/1000,.8,3.3)), "Illustrative activation energy Eₐ/R = 6000 K","Activation energy","E_a","Parameter controlling the temperature dependence of a reaction rate, J/mol."),
("Standard equilibrium constant","Delta_r G^circle=-R T ln K; quad (dif ln K)/(dif T)=(Delta_r H^circle)/(R T^2)","van 't Hoff relation at equilibrium; approximation integrated with constant standard reaction enthalpy: $ln(K_2/K_1)=-((Delta_r H^circle)/R) dot (1/T_2-1/T_1)$.",g("T [K]","ln(K/K₀)",p(lambda T:-35000/8.314*(1/T-1/300),250,500,"endothermic"),p(lambda T:35000/8.314*(1/T-1/300),250,500,"exothermic")), "K₀ at 300 K; enthalpies ±35 kJ/mol","van 't Hoff equation","K","Relation between temperature dependence of equilibrium constant and reaction enthalpy."),
("Redox & cell energy","E_(cell)=E_(cathode)-E_(anode); quad Delta_r G=-z F E_(cell)","Use reduction potentials for both electrodes; oxidation occurs at anode, reduction at cathode. Spontaneous galvanic cell reaction has E>0. Balance atoms and transferred electrons.",g("E_cell [V]","ΔG [kJ/mol]",line((-1,96.485),(1,-96.485),"z=1"),line((-1,192.97),(1,-192.97),"z=2")), "Reversible voltage and Gibbs energy","Oxidation-reduction","z","Electron transfer between species; oxidation loses electrons and reduction gains them."),
("Solubility product","Ksp=a_(M^+) a_(X^-); quad s approx sqrt(Ksp)","Example 1:1 ionic solid MX in dilute water. Concentrations scaled by standard 1 mol/L; with common ion c and c≫s, $s approx Ksp/c$. Activities required at high ionic strength.",g("common-ion c [mol/L]","solute s [µmol/L]",p(lambda c:2e-10/(sqrt(c*c+4e-10)+c)*1e6,0,.001)), "1:1 salt with Ksp = 10⁻¹⁰ (ideal dilute)","Solubility product","K_sp","Equilibrium activity product for dissolved ions in equilibrium with a pure solid.")
],["https://openstax.org/books/chemistry-2e/pages/14-7-acid-base-titrations","https://openstax.org/books/chemistry/pages/14-6-buffers","https://openstax.org/books/chemistry-2e/pages/14-summary"])

chapter(35,"materials-science","Crystal Defects & Phase Behavior","MATERIALS","Crystallography · diffusion · transformations · mechanical selection",[
("Crystal spacing & diffraction","d_(h k l)=a/sqrt(h^2+k^2+l^2); quad n lambda=2 d sin theta","Plane spacing for cubic lattice with Miller indices (h k l), nonzero triple. Bragg law for elastic diffraction; theta angle with plane, measured diffraction angle 2theta.",g("h²+k²+l²","d/a",p(lambda n:1/sqrt(n),1,12)), "Cubic crystal spacing (continuous trend through integer indices)","Miller indices","(hkl)","Integer indices describing orientation of a crystallographic plane."),
("Packing and atom geometry","APF=Z (4 pi r^3/3)/V_(cell)","Ideal touching spheres, cubic $V_(cell)=a^3$: SC $a=2r$; BCC $sqrt(3)a=4r$; FCC $sqrt(2)a=4r$. HCP ideal close packing also 0.7405; coordination 12.",g("cell type index","packing fraction",*[pts([q]) for q in [(1,.5236),(2,.6802),(3,.7405),(4,.7405)]],notes=[(1,.55,"SC"),(2,.7,"BCC"),(3,.72,"FCC"),(3.65,.72,"HCP")]), "Ideal sphere model (discrete types)","Atomic packing factor","APF","Fraction of unit-cell volume occupied by hard-sphere atoms."),
("Thermal vacancies","N_v/N=exp(-Q_v/(k_B T))","Dilute equilibrium vacancy model neglects formation entropy prefactor; vacancy formation energy $Q_v$ J per atom, $k_B$ J/K. Quenching can retain nonequilibrium defects.",g("1000/T [K⁻¹]","ln(Nv/N)",p(lambda x:-9000*x/1000,.7,3.0)), "Illustrative Qv/kB = 9000 K","Vacancy","N_v","Missing atom at a normally occupied lattice site."),
("Dislocation strengthening","tau_y=tau_0+alpha G b sqrt(rho_d)","Taylor dislocation-density model. G shear modulus Pa; b Burgers magnitude m; $rho_d$ dislocation line length/volume m⁻²; alpha dimensionless fitted factor.",g("sqrt(ρd) [10⁶ m⁻¹]","Δτ [MPa]",line((0,0),(10,.3*80e9*.25e-9*10e6/1e6))), "G=80 GPa, b=.25 nm, α=.3","Burgers vector","b","Vector describing magnitude and direction of lattice closure failure around a dislocation."),
("Diffusion from a surface","(C(x,t)-C_0)/(C_s-C_0)=erfc(x/(2 sqrt(D t)))","Semi-infinite solid, constant diffusivity, initially C₀ and fixed surface concentration Cₛ at x=0. Penetration scale grows as $sqrt(D t)$.",g("x/L","normalized concentration",p(lambda x:erfc(x/(2*sqrt(.05))),0,2,"Dt/L²=.05"),p(lambda x:erfc(x/(2*sqrt(.2))),0,2,"Dt/L²=.2")), "Diffusion-controlled surface treatment","Diffusion length","√(Dt)","Characteristic distance over which diffusion transports species during time t."),
("Binary eutectic diagram","L -> alpha+beta quad (T=T_E, C=C_E)","Equilibrium cooling: liquidus separates single liquid; solidus bounds completely solid material. At eutectic T, liquid of eutectic composition transforms into two solid phases. Below eutectic, use lever rule on α+β tie line.",g("mole fraction B","temperature [K]",pts([(0,900),(.45,600),(1,1100)],"liquidus"),pts([(0,900),(.13,600),(.88,600),(1,1100)],"solidus"),pts([(.035,350),(.13,600)],"solvus"),pts([(.965,350),(.88,600)]),pts([(.095,500),(.914,500)],"tie line"),xr=(0,1),yr=(350,1200),notes=[(.4,1000,"L"),(.12,780,"α+L"),(.68,880,"L+β"),(.43,425,"α+β"),(.005,425,"α"),(.94,425,"β")]), "Schematic binary eutectic; no specific alloy data","Eutectic point","T_E,C_E","Composition and temperature at which one liquid phase transforms in equilibrium into two solid phases."),
("Steady creep","dot(epsilon)_s=A sigma^n e^(-Q_c/(R T))","Norton–Arrhenius law for secondary creep in a specified deformation mechanism; stress Pa, T K, $Q_c$ J/mol. Constants fitted to material. Not valid for all creep stages.",g("normalized time","creep strain (norm.)",p(lambda t:.35*(1-exp(-5*t))+.22*t+.35*max(0,t-1.6)**3,0,3)), "Primary transient, secondary steady, tertiary accelerating (schematic)","Creep","ε(t)","Time-dependent deformation under sustained stress, especially at elevated temperature."),
("Specific stiffness & strength","M_s=E/rho; quad M_f=sigma_y/rho","For equal length axially loaded members with mass objective, higher E/ρ improves stiffness per mass; higher yield stress/ρ improves strength per mass. Bending geometry uses different indices.",g("density [Mg/m³]","E [GPa]",pts([(1,30),(3,90),(8,240)],"E/ρ=30"),pts([(1,60),(3,180),(8,480)],"E/ρ=60"),notes=[(4.5,160,"higher index ↗")]), "Constant specific-stiffness lines; not actual material data","Specific stiffness","E/ρ","Young's modulus divided by material density, m²/s².")
],["https://ocw.mit.edu/courses/3-185-transport-phenomena-in-materials-engineering-fall-2003/resources/lectures/","https://ocw.mit.edu/courses/3-020-thermodynamics-of-materials-spring-2021/resources/lecture-notes/"])

chapter(37,"quantum","Quantum States & Atomic Structure","MODERN PHYSICS","Observables · dynamics · superposition · spectra",[
("Operators & eigenstates","hat(p)=-i ℏ (dif)/(dif x); quad hat(A) psi_n=a_n psi_n","Position operator multiplies by x; momentum is derivative in position basis. Self-adjoint observable has real spectrum; eigenstate measurement gives its eigenvalue with certainty.",g("x/L","Re ψ and Im ψ",p(lambda x:cos(2*pi*x),0,1,"Re"),p(lambda x:sin(2*pi*x),0,1,"Im")), "Periodic plane-wave momentum eigenstate","Eigenstate","ψ_n","State on which an observable operator acts by multiplication by an eigenvalue."),
("State expectation & variance","⟨ hat(A) ⟩=integral psi^* hat(A) psi dif x; quad (Delta A)^2=⟨ hat(A)^2 ⟩-⟨ hat(A) ⟩^2","Normalized pure state. Expectation is statistical ensemble mean, not necessarily a single measurable eigenvalue. Variance equals mean squared deviation.",g("x [normalized]","probability density",p(lambda x:exp(-.5*x*x)/sqrt(2*pi),-3,3),notes=[(0,.27,"⟨x⟩=0")]), "Normalized Gaussian, unit position standard deviation","Expectation value","⟨A⟩","Mean of outcomes of repeated measurements of an observable in identically prepared states."),
("Commutator","[hat(x),hat(p)]=hat(x)hat(p)-hat(p)hat(x)=i ℏ","Canonical position and momentum in one dimension. Noncommuting observables need not share eigenstates. If commutator is zero, compatible observables may have common eigenbasis (appropriate domains).",g("Δx [scaled]","Δp/ℏ",p(lambda x:.5/x,.2,3,"minimum"),p(lambda x:1/x,.2,3,"above bound")), "Canonical uncertainty lower bound","Commutator","[A,B]","Operator product difference AB−BA measuring failure of two operators to commute."),
("Time-dependent dynamics","i ℏ (partial psi)/(partial t)=hat(H) psi; quad psi_n (t)=psi_n (0)e^(-i E_n t/ℏ)","Schrödinger evolution of isolated nonrelativistic system with Hamiltonian H. Second expression for a time-independent energy eigenstate. Global phase has no probability effect.",g("E t/ℏ","phase components",p(lambda x:cos(x),0,2*pi,"Re"),p(lambda x:-sin(x),0,2*pi,"Im")), "Stationary eigenstate rotates in complex phase","Hamiltonian","H","Self-adjoint operator representing total energy and generating time evolution."),
("Coherent superposition","psi=c_1 psi_1+c_2 psi_2; quad abs(c_1)^2+abs(c_2)^2=1","Orthonormal basis; amplitudes add before probabilities. Relative phase controls cross term $2 Re(c_1^* c_2 psi_1^* psi_2)$; incoherent mixtures have no such interference.",g("x/L","L|ψ|²",p(lambda x:(sin(pi*x)+sin(2*pi*x))**2,0,1,"phase 0"),p(lambda x:(sin(pi*x)-sin(2*pi*x))**2,0,1,"phase π")), "Equal amplitudes of infinite-well n=1 and n=2","Superposition","c_n","Linear combination of state vectors with complex coefficients respecting normalization."),
("Orbital angular momentum","L^2=ℏ^2 l(l+1); quad L_z=m_l ℏ","Hydrogen-like central potential eigenvalues; principal n≥1; orbital l=0,...,n−1; magnetic mₗ=−l,...,+l. Spin magnetic quantum number electron ±1/2.",g("orbital l","|L|/ℏ",*[pts([(l,sqrt(l*(l+1)))]) for l in range(6)]), "Discrete angular momentum magnitudes","Orbital quantum number","l","Integer quantum number fixing eigenvalue of squared orbital angular momentum."),
("Radial probability & orbitals","P_r(r)=r^2 abs(R_(n l) (r))^2","Hydrogenic radial wavefunction R, normalized angular part; $P_r dif r$ probability in spherical shell. Bohr radius a₀≈0.0529 nm for hydrogen; orbital is a wavefunction, not an orbit.",g("r/a₀","a₀ P_r",p(lambda r:4*r*r*exp(-2*r),0,14,"1s"),p(lambda r:r*r*(2-r)**2*exp(-r)/8,0,14,"2s"),p(lambda r:r**4*exp(-r)/24,0,14,"2p")), "Hydrogen radial distributions; 2s radial node at 2a₀","Atomic orbital","ψ_nlm","One-electron quantum state with a spatial probability amplitude."),
("Hydrogen emission lines","1/lambda=R_H (1/n_f^2-1/n_i^2)","Hydrogen transitions with nᵢ>n_f, approximately $R_H=1.097 dot 10^7$ m⁻¹. Wavelength in vacuum; selection rules and transition strengths not specified by energy equation alone.",g("wavelength [nm]","relative marker",*[line((1e9/(1.097e7*(.25-1/n**2)),0),(1e9/(1.097e7*(.25-1/n**2)),1)) for n in range(3,8)],xr=(380,680),yr=(0,1.25),notes=[(646,1.08,"Hα"),(476,1.08,"Hβ"),(425,1.08,"Hγ")]), "Balmer lines to n=2; marker height is not intensity","Rydberg constant","R_H","Hydrogen spectral wavenumber scale, approximately 1.097×10⁷ m⁻¹.")
],["https://ocw.mit.edu/courses/22-51-quantum-theory-of-radiation-interactions-fall-2012/9cdcc3c1e36da2ae3e2f925d5b435ab6_MIT22_51F12_Ch3.pdf","https://openstax.org/books/university-physics-volume-3/pages/8-introduction"])

chapter(36,"relativity","Spacetime & Relativistic Dynamics","MODERN PHYSICS","Simultaneity · proper time · four-momentum · gravity",[
("Relativity of simultaneity","Delta t' = gamma(Delta t-v Delta x/c^2)","Events simultaneous in the unprimed frame ($Delta t=0$) are generally not simultaneous in a relatively moving frame. Coincident events remain coincident. The sign of Δt' depends on the motion direction.",g("Δx [light-seconds]","Δt′ [s]",line((-2,1.5),(2,-1.5))),"Events with Δt=0; primed frame v=0.6c","Relativity of simultaneity","Δt'","Dependence of coordinate-time ordering of spacelike-separated events on inertial frame."),
("Accumulated proper time","tau=integral_(t_1)^(t_2) sqrt(1-v(t)^2/c^2) dif t","Flat spacetime; proper time along a timelike worldline, even for changing coordinate velocity. Coordinate time and proper time are equal for observer at rest in given inertial frame.",g("coordinate time [s]","elapsed proper time [s]",line((0,0),(10,10),"v=0"),line((0,0),(10,8),"v=.6c"),pts([(0,0),(5,5),(10,8)],"variable v")), "Idealized velocity histories (instantaneous changes)","Proper time","τ","Elapsed time recorded by a clock traveling along a timelike worldline."),
("Rapidity","y=artanh(v/c); quad v/c=tanh y","Collinear Lorentz boosts combine by adding rapidities: $y_(12)=y_1+y_2$. Defined for subluminal velocities. Equivalent to velocity addition in a more convenient parameter.",g("rapidity y","v/c",p(lambda y:tanh(y),-3,3)), "Rapidity additive; velocity bounded by ±c","Rapidity","y","Hyperbolic-angle parameter of a Lorentz boost, artanh(v/c)."),
("Kinetic-energy approximation","K=(gamma-1)m c^2 approx 1/2 m v^2","Newtonian limit v≪c; next term $3m v^4/(8c^2)$. Distinguish total energy E, rest energy mc², and kinetic energy K.",g("v/c","K/(mc²)",p(lambda b:1/sqrt(1-b*b)-1,0,.93,"relativistic"),p(lambda b:.5*b*b,0,.93,"Newtonian")),"Agreement only at low speed","Relativistic kinetic energy","K","Difference between total energy and rest energy, J."),
("Four-momentum","P^mu=(E/c,arrow(p)); quad P^mu P_mu=m^2 c^2","Metric signature (+,−,−,−). Sum four-momenta for an isolated system. Invariant mass $M=sqrt(E_(total)^2/c^4-abs(arrow(p)_(total))^2/c^2)$ including all constituent energy.",g("p/(m₀c)","E/(m₀c²)",p(lambda p:sqrt(1+p*p),-3,3,"m=m₀"),p(lambda p:abs(p),-3,3,"m=0")), "Massive and massless; m₀>0 fixed reference mass","Four-momentum","P^μ","Spacetime vector combining relativistic energy divided by c with three-momentum."),
("Relativistic aberration","cos theta'=(cos theta-beta)/(1-beta cos theta)","Photon traveling at angle theta relative to x in original frame; primed observer moves +v along x. Angle refers to propagation, not apparent source direction. Vacuum light speed remains c.",g("θ [deg]","θ′ [deg]",p(lambda a:acos(max(-1,min(1,(cos(a*pi/180)-.6)/(1-.6*cos(a*pi/180)))))*180/pi,0,180,"β=.6"),line((0,0),(180,180),"β=0")), "Direction changes under a Lorentz boost","Aberration","θ'","Apparent change in light propagation direction between relatively moving inertial frames."),
("Gravitational redshift","f_(rec)/f_(src)=sqrt((1-r_s/r_(src))/(1-r_s/r_(rec)))","Stationary emitter and receiver outside a Schwarzschild spherical nonrotating mass; $r_s=2 G M/c^2$. Light climbing outward is redshifted. Weak field $Delta f/f approx -Delta Phi/c^2$.",g("emitter r/rₛ","f∞/f_src",p(lambda r:sqrt(1-1/r),1.1,10)), "Receiver far away (stationary at infinity)","Gravitational redshift","f_rec/f_src","Frequency change between stationary clocks at differing gravitational potentials."),
("Weak-field gravity & time","(dif tau)/(dif t) approx 1+Phi/c^2-v^2/(2c^2)","Static weak field $abs(Phi)/c^2<<1$ and v≪c. Newtonian potential Φ J/kg with Φ=0 far away. Near Earth, two stationary clocks at height separation h differ fractionally by $g h/c^2$.",g("height difference [m]","fractional rate [10⁻¹⁶]",p(lambda h:9.81*h/(299792458**2)*1e16,0,100)), "Near Earth, constant g; higher clock runs faster","Weak-field time dilation","Φ","Leading-order gravitational and kinematic correction to clock rate in weak static gravity.")
],["https://openstax.org/books/university-physics-volume-3/pages/5-5-the-lorentz-transformation","https://openstax.org/books/university-physics-volume-3/pages/5-8-relativistic-momentum","https://openstax.org/books/university-physics-volume-3/pages/5-introduction"])

meta=ROOT/"build"/"manifests"/"34-37-supplement.json"
meta.parent.mkdir(parents=True,exist_ok=True)
meta.write_text(json.dumps(META,ensure_ascii=False,indent=2)+"\n")
