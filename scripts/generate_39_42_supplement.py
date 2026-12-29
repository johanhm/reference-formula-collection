"""Generate independent supplementary Typst pages and their vector SVGs."""
from pathlib import Path
import math as m
import json
from html import escape

ROOT=Path(__file__).resolve().parents[1]
def line(x,y,X,Y,dash=False,arrow=False):
    return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="black" stroke-width="1.5"'+(' stroke-dasharray="4 3"' if dash else '')+(' marker-end="url(#a)"' if arrow else '')+'/>'
def txt(x,y,s,size=11,anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{size}" text-anchor="{anchor}">{escape(str(s))}</text>'
def box(x,y,w,h,t="",shade=False):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="black" stroke-width="1.35" fill="{"#ddd" if shade else "white"}"/>'+txt(x+w/2,y+h/2+4,t)
def dot(x,y,t=""):
    return f'<circle cx="{x}" cy="{y}" r="11" stroke="black" stroke-width="1.35" fill="white"/>'+txt(x,y+4,t)
def svg(s):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="110" viewBox="0 0 300 110"><defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L6 3 L0 6 Z" fill="black"/></marker><clipPath id="p"><rect x="42" y="12" width="240" height="72"/></clipPath></defs>'+s+'</svg>'
def plot(fs,xr,yr,xlabel,ylabel,legend=""):
    X=lambda x:42+240*(x-xr[0])/(xr[1]-xr[0])
    Y=lambda y:84-72*(y-yr[0])/(yr[1]-yr[0])
    b=line(42,84,282,84)+line(42,84,42,12)+txt(40,8,ylabel,9,"start")+txt(162,108,xlabel,9)
    for v in xr:b+=line(X(v),84,X(v),88)+txt(X(v),99,f"{v:g}",9)
    for v in yr:b+=line(38,Y(v),42,Y(v))+txt(36,Y(v)+3,f"{v:g}",9,"end")
    if xr[0]<0<xr[1]:b+=line(X(0),12,X(0),84,True)
    if yr[0]<0<yr[1]:b+=line(42,Y(0),282,Y(0),True)
    for i,f in enumerate(fs):
        pts=[]
        for j in range(241):
            x=xr[0]+(xr[1]-xr[0])*j/240
            y=f(x);pts.append(f"{X(x):.3f},{Y(y):.3f}")
        b+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="1.55" clip-path="url(#p)"'+(' stroke-dasharray="5 3"' if i==1 else (' stroke-dasharray="1 3"' if i==2 else ''))+'/>'
    if legend:b+=txt(282,8,legend,9,"end")
    return b
def array(vals,marked=(),start=16,y=35):
    w=min(40,268/len(vals));return ''.join(box(start+i*w,y,w,30,v,i in marked)+txt(start+(i+.5)*w,y+43,str(i),9) for i,v in enumerate(vals))
def tree(vals):
    ps=[(150,15),(85,48),(215,48),(52,90),(118,90),(182,90),(248,90)]
    b=""
    for i in range(1,len(vals)):
        j=(i-1)//2;b+=line(*ps[j],*ps[i])
    return b+''.join(dot(*ps[i],v) for i,v in enumerate(vals))
def graph(edges,vals):
    ps=[(38,55),(125,18),(125,92),(262,55)]
    b=""
    for i,j,w in edges:
        x,y=ps[i];X,Y=ps[j]
        b+=line(x,y,X,Y)+txt((x+X)/2+(10 if x==X else 0),(y+Y)/2-5,w,10)
    return b+''.join(dot(*ps[i],v) for i,v in enumerate(vals))
def partition():
    return array([2,1,3,7,9,8],(2,))+txt(66,17,"≤ pivot")+txt(192,17,"> pivot")+txt(130,100,"pivot=3")
def buckets():
    b=""
    for i in range(4):b+=box(28,8+23*i,30,20,i)
    for i,k in enumerate([8,12]):b+=box(106+64*i,8,44,20,k)+line(58 if i==0 else 150,18,106+64*i,18,arrow=True)
    b+=box(106,54,44,20,6)+line(58,64,106,64,arrow=True)+txt(230,84,"h(k)=k mod 4")
    return b
def bern():
    return plot([lambda x:1/(1+x),lambda x:x/(1+x)],(0,4),(0,1),"ratio (normalized)","weight","w₁ solid; w₂ dashed")
C=lambda title,formula,facts,body,cap,term,symbol,definition:dict(title=title,formula=formula,facts=facts,body=body,cap=cap,term=term,symbol=symbol,definition=definition)
pages={}
def add(n,slug,title,subtitle,cards,sources):pages[n]=(slug,title,subtitle,cards,sources)
add(39,"algorithms","Algorithmic Data Structures","Invariants · bounds · priority queues",[
C("Quicksort partition",r'$ T(n)=T(k)+T(n-1-k)+Theta(n) $',r"In-place partition around pivot; randomized pivot: expected $Theta(n log n)$, worst $Theta(n^2)$. Recursion depth depends on pivot balance; usually unstable.",partition(),"One valid partition around pivot 3.","Quicksort","T(n)","Comparison sort recursively partitioning keys around pivots."),
C("Counting and radix sort",r'$ T_"count"=Theta(n+K), quad T_"radix"=Theta(d(n+K)) $',r"Integer keys in range 0…K−1; stable counting sort uses cumulative counts. Radix sort requires stable passes over d digits of base K.",array([2,1,3,1,0,2])+txt(150,15,"counts: 1, 2, 2, 1"),"Input keys; histogram counts for values 0–3.","Radix sort","d,K","Stable digit-wise sorting with time dependent on key representation rather than comparison lower bound."),
C("Binary search invariant",r'$ m=l+floor((r-l)/2), quad w_"new" <= ceil(w/2) $',r"Sorted array; lower-bound search on half-open interval $l<=i<r$, width $w=r-l$. If midpoint value is below key, set l=m+1, else r=m. O(log n) comparisons, O(1) extra space.",array([2,4,7,9,12,16,19],(3,))+txt(150,18,"l=0, r=7; key=12"),"Midpoint 3; next search range [4,7).","Lower-bound binary search","l,r","Search for first position whose value is at least the key, maintaining a half-open interval."),
C("Hashing and load factor",r'$ alpha=n/m, quad E[T_"chain"]=Theta(1+alpha) $',r"Separate chaining; n keys in m buckets, simple uniform hashing, expected constant access if α bounded. Adversarial collisions can cause O(n).",buckets(),"Keys 8 and 12 collide in bucket 0; 6 in bucket 2.","Load factor","α","Ratio of stored entries to hash-table buckets."),
C("Binary search tree",r'$ T_"lookup", T_"insert", T_"delete" in O(h) $',r"BST invariant: left smaller, right larger (define duplicate policy). Balanced height h=O(log n); unbalanced tree may degenerate to n.",tree([8,4,12,2,6,10,14]),"Complete ordered tree; in-order traversal sorted.","Binary search tree","h","Ordered tree supporting search, insertion and deletion in time bounded by height."),
C("Binary min-heap",r'$ p(i)=floor((i-1)/2), quad l(i)=2i+1, quad r(i)=2i+2 $',r"Zero-based complete tree, every parent ≤ children. Find-min O(1), insert/extract-min O(log n), bottom-up build O(n); heapsort O(n log n).",tree([1,4,3,8,6,9,5]),"Heap ordering is local, not sorted traversal.","Binary heap","i","Complete binary tree with local heap property, implemented compactly in an array."),
C("Dijkstra and relaxation",r'$ d(v) <- min(d(v),d(u)+w(u,v)) $',r"Nonnegative edge weights only; extract unsettled vertex of smallest tentative d. Binary heap O((V+E)log V). Negative edges: Bellman–Ford O(VE).",graph([(0,1,2),(0,2,5),(1,2,1),(1,3,6),(2,3,2)],["s","A","B","t"]),"Shortest s→A→B→t costs 2+1+2=5.","Dijkstra algorithm","d(v)","Greedy single-source shortest-path algorithm for nonnegative edge weights."),
C("Amortized dynamic growth",r'$ 1+2+4+dots+2^k=2^(k+1)-1 $',r"Doubling array capacity; copying cost over n appends is O(n), hence amortized O(1) append, although one resize is O(n). Space is O(n).",plot([lambda n:2**m.ceil(m.log2(max(n,1))),lambda n:n],(1,16),(0,16),"stored items n","slots","capacity solid; n dashed"),"Geometric growth bounds total reallocation work.","Amortized complexity","T̄","Average operation cost bound over a sequence, without probabilistic assumptions.")
],["https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/syllabus/","https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-8-binary-heaps/"])
def venn():
    return '<circle cx="115" cy="51" r="44" stroke="black" stroke-width="1.5" fill="none"/><circle cx="185" cy="51" r="44" stroke="black" stroke-width="1.5" fill="none"/>'+txt(96,53,"A")+txt(150,53,"A∩B")+txt(205,53,"B")
def stars():
    return ''.join(dot(33+i*31,55,"★" if i not in (2,5) else "|") for i in range(8))+txt(150,96,"2 | 2 | 2  (6 objects, 3 boxes)")
def modclock():
    b=""
    for i in range(8):
        t=2*m.pi*i/8-m.pi/2;b+=dot(150+60*m.cos(t),55+42*m.sin(t),i)
    return b+txt(150,58,"mod 8")
def code_tree():
    return line(150,12,90,49)+line(150,12,210,49)+line(210,49,180,90)+line(210,49,245,90)+dot(150,12,"")+dot(90,49,"A")+dot(210,49,"")+dot(180,90,"B")+dot(245,90,"C")+txt(111,22,"0")+txt(190,22,"1")+txt(181,67,"0")+txt(244,67,"1")
add(40,"discrete-information","Discrete Structures & Coding","Counting · networks · number theory · communication",[
C("Inclusion–exclusion",r'$ abs(A union B)=abs(A)+abs(B)-abs(A inter B) $',r"Finite sets. For three sets: add singles, subtract pair intersections, add triple intersection. General alternating intersection sum.",venn(),"Subtract overlap once to avoid double counting.","Inclusion–exclusion","|A∪B|","Counting union by alternating sum of cardinalities of intersections."),
C("Combinations with repetition",r'$ abs({(x_1,dots,x_k): sum x_i=n})=binom(n+k-1,k-1) $',r"Nonnegative integer solutions, n≥0, k≥1. Stars and bars; strictly positive xᵢ use C(n−1,k−1) when n≥k.",stars(),"Six indistinguishable objects in three labeled boxes.","Stars and bars","C(n+k−1,k−1)","Bijection between ordered nonnegative integer compositions and placements of separators."),
C("Trees and spanning trees",r'$ abs(E)=abs(V)-1 $',r"Finite undirected tree = connected acyclic graph; unique simple path between any two vertices. Connected graph has spanning tree. Forest: E=V−c components.",tree(["A","B","C","D","E","F","G"]),"Seven vertices, six edges, no cycles.","Tree","|E|=|V|−1","Connected undirected graph with no cycles."),
C("Adjacency matrix and walks",r'$ (A^k)_(i j)= "number of walks of length" k "from" i "to" j $',r"Unweighted graph, Aᵢⱼ=1 for edge i→j (multiplicity for multigraph). Walks may revisit vertices; paths need not.",graph([(0,1,""),(0,2,""),(1,3,""),(2,3,"")],["1","2","3","4"]),"Two length-2 walks from 1 to 4.","Adjacency matrix","A","Matrix recording edge incidence between vertex pairs."),
C("Euclidean algorithm & inverse",r'$ gcd(a,b)=gcd(b,a mod b) $',r"Integers b>0, modulus m>1. Extended algorithm: au+bv=gcd(a,b). Inverse a⁻¹ mod m exists iff gcd(a,m)=1; equals u mod m for b=m.",modclock(),"Example 3·3=9≡1 (mod 8).","Modular inverse","a⁻¹ mod m","Residue x satisfying ax≡1 mod m, existing precisely when a and m are coprime."),
C("Chinese remainder theorem",r'$ x equiv a_i mod m_i, quad M=product_i m_i $',r"For pairwise coprime positive moduli, solution unique modulo M. Construct $x=sum_i a_i M_i y_i$ mod M, $M_i=M/m_i$, $M_i y_i equiv 1 mod m_i$.",array([0,1,2,3,4,5],(5,))+txt(150,17,"x≡1 mod 2; x≡2 mod 3"),"Unique solution x≡5 mod 6.","Chinese remainder theorem","M","Existence and uniqueness modulo product for simultaneous congruences with coprime moduli."),
C("Prefix coding",r'$ sum_i 2^(-l_i)<=1, quad H(X)<=overline(l)<H(X)+1 $',r"Kraft inequality for binary prefix code lengths. Huffman achieves bound on expected length for optimal single-symbol binary prefix codes (finite distribution).",code_tree(),"A=0, B=10, C=11; no codeword prefixes another.","Prefix code","lᵢ","Code in which no codeword is a proper prefix of another, enabling immediate decoding."),
C("AWGN channel capacity",r'$ C=B log_2 (1+S/N) $',r"Shannon capacity for bandwidth B [Hz], additive white Gaussian noise, average power constraint. S/N in linear ratio; C [bit/s] is asymptotic reliable rate.",plot([lambda x:m.log2(1+x)],(0,15),(0,4),"S/N (linear)","C/B (bit/s/Hz)"),"Theoretical spectral efficiency, not a practical modulation curve.","Channel capacity","C","Supremum of reliably achievable information transmission rate under stated channel model.")
],["https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/","https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/"])
def element():
    b=line(30,55,270,55)+dot(30,55,"1")+dot(270,55,"2")+line(45,28,255,28,arrow=True)+txt(150,19,"x")+txt(150,77,"element length L")
    return b+txt(30,95,"u₁")+txt(270,95,"u₂")
def quadrature():
    b=line(30,70,270,70)+txt(30,90,"−1")+txt(150,90,"0")+txt(270,90,"1")
    for x in [150-120/m.sqrt(3),150+120/m.sqrt(3)]:b+=line(x,70,x,30)+dot(x,30,"1")
    return b+txt(150,13,"weight w = 1 at each node")
def cell_flux():
    b=""
    for i in range(3):b+=box(35+76*i,30,76,45,["W","P","E"][i])
    b+=line(75,20,110,20,arrow=True)+line(151,20,186,20,arrow=True)+txt(110,14,"F_w")+txt(186,14,"F_e")+txt(150,95,"cell centers · shared faces")
    return b
def stencil():
    b=line(50,65,250,65)+dot(50,65,"i−1")+dot(150,65,"i")+dot(250,65,"i+1")+dot(150,18,"n+1")
    b+=line(50,53,140,26,arrow=True)+line(150,53,150,30,arrow=True)+line(250,53,160,26,arrow=True)+txt(20,65,"n")+txt(150,103,"uniform Δx")
    return b
def field():
    b=box(85,20,130,68,"fluid element")+line(10,54,85,54,arrow=True)+line(215,54,290,54,arrow=True)+line(150,20,150,2,arrow=True)+line(150,88,150,105,arrow=True)
    return b+txt(30,42,"p, u")+txt(270,42,"p, u")+txt(171,13,"τ",10)
add(42,"fem-cfd","Weak Form & Flow Equations","Galerkin FEM · transport · numerical verification",[
C("Strong to weak form",r'$ -nabla dot (k nabla u)=f $',r"Multiply by test v, integrate by parts: $integral_Omega k nabla u dot nabla v dif V=integral_Omega f v dif V+integral_(Gamma_N) g v dif A$. v=0 on Dirichlet boundary; $g=k nabla u dot n$.",line(35,90,265,90)+line(35,90,35,18)+f'<path d="M35 90 Q150 0 265 90" fill="none" stroke="black" stroke-width="1.5"/>'+txt(35,106,"ΓD")+txt(265,106,"ΓD")+txt(150,25,"trial/test field"),"Example admissible functions vanish at both essential boundaries.","Weak form","v","Integrated variational equation obtained by testing PDE and reducing derivative order through integration by parts."),
C("Galerkin element matrix",r'$ K_(i j)^e=integral_(Omega_e) (nabla N_i)^T k nabla N_j dif V $',r"Trial and test basis same. Diffusion k>0 gives symmetric positive definite system with sufficient essential conditions. $F_i^e=integral N_i f dif V$ plus natural flux.",element(),"Local basis contributes to global stiffness and load.","Galerkin method","Kᵉ","Discretization requiring residual orthogonality to the chosen finite-dimensional test space."),
C("Isoparametric integration",r'$ integral_(Omega_e) g dif V approx sum_q w_q g(x(xi_q)) abs(det J_q) $',r"Reference-element mapping $x=sum_i N_i (xi)x_i$; $J=(partial x)/(partial xi)$. Two-point Gauss in 1D integrates polynomial degree ≤3 exactly on reference interval.",quadrature(),"Gauss nodes ±1/√3 on reference interval.","Gaussian quadrature","ξ_q,w_q","Weighted sampling rule for approximating integrals; exact for specified polynomial degree."),
C("Incompressible Navier–Stokes",r'$ rho(partial_t bold(u)+bold(u) dot nabla bold(u))=-nabla p+mu nabla^2 bold(u)+rho bold(f) $',r"$nabla dot bold(u)=0$; Newtonian fluid, constant density/viscosity; u [m/s], p [Pa], μ [Pa·s], body acceleration f [m/s²].",field(),"Momentum changes due to pressure, viscous and body forces.","Navier–Stokes equations","u,p","Momentum and continuity equations for a Newtonian fluid under specified constitutive assumptions."),
C("Scalar convection–diffusion",r'$ partial_t (rho phi)+nabla dot (rho bold(u) phi)=nabla dot (Gamma nabla phi)+S_phi $',r"Conservative transport for scalar φ with diffusivity coefficient Γ; if φ mass fraction, Γ=ρD [kg/(m·s)] and Sφ [kg/(m³·s)].",cell_flux(),"Face fluxes enter and leave adjacent cell volumes.","Convection–diffusion","Γ","Transport equation combining advective and diffusive fluxes with sources."),
C("Finite-volume face flux",r'$ F_e=rho u_e A_e phi_"up", quad D_e=Gamma_e A_e (phi_E-phi_P)/(delta x) $',r"1D uniform mesh; face normal +x. Upwind φ=P if u_e≥0, E otherwise. Net conservative flux = F−D. Low-order upwind introduces numerical diffusion.",cell_flux(),"Same interface flux with opposite signs in adjacent cells.","Upwind flux","F_e","Convective face flux evaluated from the upstream cell state."),
C("Explicit diffusion stability",r'$ u_i^(n+1)=u_i^n+r(u_(i-1)^n-2u_i^n+u_(i+1)^n), quad r=alpha Delta t/(Delta x)^2 $',r"Forward Euler, centered diffusion in 1D constant α [m²/s]; von Neumann stability $0<=r<=1/2$. In d equal-spaced dimensions: r≤1/(2d).",stencil(),"Explicit three-point update from previous time level.","Diffusion number","r","Ratio of diffusive transport scale over one step to squared cell dimension."),
C("Richardson extrapolation",r'$ Q_0 approx Q_f+(Q_f-Q_c)/(r^p-1) $',r"Grid ratio $r=h_c/h_f>1$, known asymptotic order p, same model and boundaries. With equal r, $p approx (ln(abs((Q_3-Q_2)/(Q_2-Q_1))))/(ln r)$ for monotone asymptotic data, 1 finest.",plot([lambda h:1+.8*h*h,lambda h:1],(0,1),(1,1.8),"h (scaled)","Q","Q(h) solid; limit dashed"),"Illustrative second-order approach to mesh-independent Q₀.","Richardson extrapolation","Q₀","Estimate of continuum quantity by eliminating leading discretization-error term.")
],["https://www.fenicsproject.org/","https://jsdokken.com/dolfinx-tutorial/chapter1/fundamentals.html","https://www.openfoam.com/documentation/guides/latest/doc/guide-schemes.html","https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html"])
def ruler():
    return line(20,70,280,70)+''.join(line(20+i*26,70,20+i*26,85 if i%5==0 else 78)+txt(20+i*26,100,str(i),9) for i in range(11))+line(134,15,134,65,arrow=True)+txt(134,10,"true value")+txt(115,38,"nearest mark",9,"end")+line(110,40,124,70,arrow=True)
def bars():
    return line(35,90,265,90)+box(65,40,32,50,"A")+box(146,25,32,65,"B")+line(81,27,81,53)+line(69,27,93,27)+line(69,53,93,53)+line(162,11,162,39)+line(150,11,174,11)+line(150,39,174,39)+txt(250,65,"means ± u")
def guard():
    return line(20,70,280,70)+line(50,40,50,90)+line(250,40,250,90)+line(75,50,225,50)+line(75,42,75,58)+line(225,42,225,58)+txt(50,31,"LSL")+txt(250,31,"USL")+txt(150,43,"acceptance region")+txt(150,104,"guard band at each limit")
add(41,"measurement","Experimental Measurement","Uncertainty evaluation · decisions · design",[
C("Sensor response time",r'$ y(t)=y_f+(y_0-y_f)e^(-t/tau), quad t_(90)=(ln 10)tau $',r"First-order response to input step; time constant τ [s], 90% response time from step onset. Model assumes no delay or higher-order dynamics.",plot([lambda x:1-m.exp(-x)],(0,5),(0,1),"t/τ","normalized response"),"Step response is 90% complete at t/τ≈2.303.","Response time","t90","Elapsed time for sensor response to reach 90% of a step change."),
C("Digital quantization",r'$ u_q=Delta/sqrt(12) $',r"Resolution step Δ; error uniformly distributed on ±Δ/2 when sufficiently varying relative to quantizer thresholds. Constant inputs can have fixed quantization error.",ruler(),"Measurement rounded to nearest instrument step.","Resolution uncertainty","u_q","Standard uncertainty from a quantizer step modeled as uniformly distributed rounding error."),
C("Hysteresis error",r'$ e_H=max_x abs(y_("up") (x)-y_("down") (x)) $',r"Maximum difference in output at same applied reference approached from opposite directions; steady readings at specified conditions. Report output units or fraction of span.",plot([lambda x:x+.12*m.sin(m.pi*x),lambda x:x-.12*m.sin(m.pi*x)],(0,1),(0,1),"reference (norm.)","indication","up solid; down dashed"),"Up/down response mismatch at common input.","Hysteresis error","e_H","Maximum indication difference for increasing and decreasing input at same reference."),
C("Paired difference",r'$ d_i=x_i-y_i, quad u(overline(d))=s_d/sqrt(n) $',r"Independent paired differences; retain pairing, not independent samples. Approx 95% normal-population interval $overline(d) plus.minus t_(.975,n-1) u(overline(d))$.",line(60,15,60,90)+line(240,15,240,90)+line(60,65,240,47)+line(60,40,240,31)+line(60,80,240,61)+line(60,25,240,37)+txt(60,103,"method X")+txt(240,103,"method Y"),"Connected observations belong to the same pair.","Paired comparison","d_i","Within-pair difference between matched observations."),
C("Agreement: Bland–Altman",r'$ d_i=x_i-y_i, quad a_i=(x_i+y_i)/2, quad L O A=overline(d) plus.minus 1.96 s_d $',r"Agreement limits cover roughly 95% of individual paired differences if normal and homoscedastic. Not confidence interval of mean bias; inspect trend vs pair average.",line(35,55,270,55)+line(35,22,270,22,True)+line(35,88,270,88,True)+''.join(f'<circle cx="{53+25*i}" cy="{y}" r="3" fill="white" stroke="black"/>' for i,y in enumerate([52,40,67,48,38,72,55,58]))+txt(270,15,"upper LoA",9,"end")+txt(270,103,"lower LoA",9,"end"),"Difference versus pair average; bias and agreement limits.","Limits of agreement","LoA","Estimated bounds of individual paired-method differences under stated distribution assumptions."),
C("Drift and correction",r'$ x_"corr"=x_"ind"-hat(b)(t), quad u_c^2=u_"ind"^2+u_b^2 $',r"Bias b(t) estimated using reference checks. Variance sum assumes independent terms; include model uncertainty and covariance otherwise. Record time and conditions.",plot([lambda t:.6*t+.1*m.sin(6*t),lambda t:.6*t],(0,3),(0,2),"time (norm.)","indication offset","observed; fitted dashed"),"Illustrative reference checks and drift model.","Measurement drift","b(t)","Change in indication over time due to changing instrument metrological properties."),
C("Linearity and span",r'$ S=y_(max)-y_(min), quad e_L=max_x abs(y(x)-y_("ref") (x)) $',r"Span S in output units; linearity error relative to specified reference straight line (endpoint, best-fit etc.). Report $100e_L/S$ % span, S>0.",plot([lambda x:x,lambda x:x+.09*m.sin(m.pi*x)],(0,1),(0,1),"reference (norm.)","indication","line solid; actual dashed"),"Maximum deviation from chosen linear reference.","Linearity error","e_L","Maximum deviation of measured response from a specified straight-line reference."),
C("Guarded acceptance",r'$ L+g<=y<=U-g $',r"Two-sided tolerance [L,U], guard band g≥0 chosen by agreed risk/decision rule; measurement uncertainty and tolerances are distinct. Not always g=expanded uncertainty.",guard(),"Guard band reduces acceptance interval.","Guard band","g","Difference between tolerance limit and acceptance limit in conformity decision rule.")
],["https://www.bipm.org/en/committees/jc/jcgm/publications","https://www.itl.nist.gov/div898/handbook/","https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf"])

def main():
    manifest=[]
    for n,(slug,title,subtitle,cards,sources) in sorted(pages.items()):
        folder=ROOT/'src'/'chapters'/f'{n}-{slug}'
        asset=ROOT/'assets'/'chapters'/str(n)
        assert folder.is_dir() and asset.is_dir(),(folder,asset)
        path=folder/'supplement.typ'
        suffix='D' if n==41 else 'B'
        parts=['#import "../../style/page.typ": page-header, page-footer, card',
               '#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/'+str(n)+'/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)',
               f'#page-header("{"COMPUTING" if n<41 else "ENGINEERING METHODS"}","{title}","{n}{suffix}","{subtitle}")',
               '#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,']
        terms=[]
        for i,c in enumerate(cards,1):
            ident=f"{n}{suffix}-{i:02d}"
            key=f'supplement-{i:02d}'
            (asset/(key+'.svg')).write_text(svg(c['body']),encoding='utf-8')
            parts.append(f' fcard("{ident}", {json.dumps(c["title"],ensure_ascii=False)}, [{c["formula"]}], [{c["facts"]}], "{key}", {json.dumps(c["cap"],ensure_ascii=False)}),')
            terms.append(dict(term=c['term'],symbol=c['symbol'],definition=c['definition'],ref=ident))
        parts+=[')','#page-footer([Conditions and sign conventions as stated per card; figures are explanatory.])']
        if __import__('os').environ.get('FORMULA_WRITE_SOURCES')=='1': path.write_text('\n'.join(parts)+'\n',encoding='utf-8')
        manifest.append(dict(number=n,pages=[str(path.relative_to(ROOT))],terms=terms,sources=sources))
    man=ROOT/'build'/'manifests'/'39-42-supplement.json'
    man.parent.mkdir(parents=True,exist_ok=True)
    man.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=="__main__":main()
