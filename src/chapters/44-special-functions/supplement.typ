#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/44/supplement-" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("REFERENCE","Special Functions: Applications","44B","Differential equations · integrals · inverse functions")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("44.09","Bessel functions",[$ x^2 y''+x y'+(x^2-nu^2)y=0 $],
 [Solutions $J_(nu) (x)$ and $Y_(nu) (x)$ for $x>0$. $J_n$ regular at zero for integer $n>=0$. $J_(nu-1)+J_(nu+1)=(2nu/x)J_nu$. Cylindrical wave and diffusion modes.],
 "bessel",[Bessel functions $J_0$, $J_1$, $Y_0$ (singular at zero).]),
 fcard("44.10","Modified Bessel functions",[$ x^2 y''+x y'-(x^2+nu^2)y=0 $],
 [Solutions $I_nu$, $K_nu$. For real $x>0$ and fixed order: $I_nu$ grows, $K_nu$ decays exponentially as $x->infinity$. Used in cylindrical diffusion and heat transfer.],
 "modified",[Order zero $I_0$ and $K_0$, positive $x$.]),
 fcard("44.11","Airy functions",[$ y''-x y=0 $],
 [Independent solutions $"Ai"(x)$ and $"Bi"(x)$; $"Ai"$ decays, $"Bi"$ grows for large positive $x$. Both oscillate for negative $x$. Wave turning points, diffraction.],
 "airy",[Airy Ai and Bi near the turning point.]),
 fcard("44.12","Beta function",[$ B(a,b)=integral_0^1 t^(a-1) dot (1-t)^(b-1) dif t $],
 [$Re(a),Re(b)>0$ for integral. $B(a,b)=Gamma(a)Gamma(b)/Gamma(a+b)$; $B(a,b)=B(b,a)$. Normalizes beta probability density.],
 "beta",[Integrands $a=2,b=5$ (solid), $a=3,b=3$ (dashed), scaled by $1/B(a,b)$.]),
 fcard("44.13","Gauss hypergeometric function",[$ F(a,b;c;x)=sum_(n=0)^infinity ((a)_n (b)_n)/((c)_n n!) x^n $],
 [Series for $abs(x)<1$, $c$ not a nonpositive integer. $(a)_n=a(a+1)dots(a+n-1)$, $(a)_0=1$. Many special functions are parameter cases.],
 "hypergeometric",[$F(1,1;2;x)=-ln(1-x)/x$ (limit 1 at zero); $F(1,1;3;x)$.]),
 fcard("44.14","Complete elliptic integrals",[$ K(k)=integral_0^(pi/2) (dif theta)/sqrt(1-k^2 sin^2 theta) $],
 [$E(k)=integral_0^(pi/2) sqrt(1-k^2 sin^2 theta) dif theta$; $0<=k<1$ (modulus). $K$ diverges as $k->1$; $E(1)=1$. Nonlinear pendulum and ellipse circumference.],
 "elliptic",[Solid K and dashed E versus modulus $k$; not parameter $m=k^2$.]),
 fcard("44.15","Lambert W function",[$ W(x)e^(W(x))=x $],
 [Real principal branch $W_0$ for $x>=-1/e$; second real branch $W_(-1)$ for $-1/e<=x<0$. Inverts equations containing variable in and outside exponent.],
 "lambert",[Real branches meet at $(-1/e,-1)$.]),
 fcard("44.16","Hermite polynomials",[$ H_(n+1)=2x H_n-2n H_(n-1) $],
 [Physicists' convention: $H_0=1$, $H_1=2x$. Orthogonal on real axis with weight $e^(-x^2)$. Harmonic oscillator and Gaussian quadrature.],
 "hermite",[$H_0$, $H_1$, $H_2$ and $H_3$.])
)
#page-footer([Source: NIST Digital Library of Mathematical Functions, chapters 4, 5, 9, 10, 15, 19, 18. Trigonometric identities: chapter 5.])
