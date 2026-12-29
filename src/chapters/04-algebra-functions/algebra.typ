#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Algebraic Methods","04B","From identities to equation solving")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("04.13","Factoring and identities",[$ a^2-b^2=(a-b)(a+b) $],
[Useful for simplifying rational expressions, solving polynomial equations and stable numerical evaluation.],
[$(a plus.minus b)^2=a^2 plus.minus 2 a b+b^2$\
$a^3-b^3=(a-b)(a^2+a b+b^2)$\
$a^3+b^3=(a+b)(a^2-a b+b^2)$\
$sum_(k=0)^n a^k b^(n-k)$ equals $(a^(n+1)-b^(n+1))/(a-b)$ when $a!=b$.]),
c("04.14","Binomial theorem",[$ (x+y)^n=sum_(k=0)^n binom(n,k)x^(n-k)y^k $],
[Nonnegative integer $n$; holds for commuting scalars or commuting algebra elements.],
[$(1+x)^4=1+4x+6x^2+4x^3+x^4$.\
Pascal's identity: $binom(n,k)=binom(n-1,k-1)+binom(n-1,k)$ for $1<=k<n$.\
Noninteger exponents: binomial series, see chapter 8.]),
c("04.15","Rational expressions",[$ (a/b)/(c/d)=a d/(b c) $],
[All original denominators nonzero, including $c,d$ for division by a fraction. Cancellation may remove a hole only algebraically.],
[$(x^2-1)/(x-1)=x+1$, valid only $x!=1$.\
For polynomial quotient $p/q$, divide to obtain $p=q s+r$ with $deg(r)<deg(q)$; $q!=0$.\
Rational-function asymptotes follow from roots of the denominator and polynomial division.]),
c("04.16","Partial fractions",[$ (3x+5)/((x+1)(x+2))=2/(x+1)+1/(x+2) $],
[For proper rational fractions factor the denominator over the chosen field. Perform polynomial division first if needed.],
[Repeated real factor $(x-a)^m$: include terms $A_j/(x-a)^j$, $1<=j<=m$.\
Irreducible quadratic factor: numerator linear, e.g. $(B x+C)/(x^2+1)$. Multiply through then equate coefficients. Used in integrals and Laplace inversion.]),
c("04.17","Absolute values and inequalities",[$ abs(x-a)<r <=> a-r<x<a+r $],
[For $r>0$. Multiply or divide an inequality by a negative number: reverse the comparison sign.],
[Triangle inequality $abs(x+y)<=abs(x)+abs(y)$.\
$abs(x-a)>r$: $x<a-r$ or $x>a+r$.\
Polynomial/rational inequalities: identify real roots and poles, test signs on resulting intervals, and include boundary points only if allowed.]),
c("04.18","Function inverse and transformation",[$ y=a f(b(x-h))+k $],
[$a,b!=0$. Scaling: vertical by $abs(a)$, horizontal by $1/abs(b)$; negatives reflect axes. Shift: right $h$, up $k$.],
[Inverse $f^(-1)$ exists on bijective restrictions.\
Example: $f(x)=x^2$ for $x>=0$ gives $f^(-1) (y)=sqrt(y)$ for $y>=0$.\
Solve $y=f(x)$ for $x$ then verify both domains. Inverse function is not reciprocal $1/f$.]),
c("04.19","Exponentials and logarithmic scales",[$ log_b (x/y)=log_b x-log_b y $],
[$x,y>0$, $b>0$, $b!=1$. $log_b x=(ln x)/(ln b)$.],
[Equation $A e^(k x)=B$ gives $x=ln(B/A)/k$ if $B/A>0,k!=0$.\
Power ratios in decibels: $10 log_10 (P_2/P_1)$. Equal-impedance amplitude ratios: $20 log_10 (abs(V_2/V_1))$.]),
c("04.20","Equations and systems",[$ mat(a,b;c,d) vec(x,y)=vec(e,f) $],
[For $D=a d-b c!=0$, the 2×2 system has one solution.],
[$x=(e d-b f)/D$; $y=(a f-e c)/D$.\
If $D=0$, equations are dependent or inconsistent; check compatibility.\
For nonlinear equations, isolate candidates, then substitute into the original equation. Squaring, exponentiating or multiplying by a vanishing factor may introduce or discard solutions.])
)
#page-footer([Elementary functions, chapter 04A; matrix systems in chapter 7; calculus in chapters 9–10.])
