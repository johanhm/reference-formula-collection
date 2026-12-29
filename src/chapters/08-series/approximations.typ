#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Series Approximations","08B","Taylor expansion · errors · engineering approximations")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/08/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("08.09","Taylor polynomial",[$ T_n (x)=sum_(k=0)^n (f^((k))(a))/(k!)(x-a)^k $],
[When derivatives through order $n$ exist at center $a$. Maclaurin polynomial has $a=0$.],
[If $f$ is $n+1$ times continuously differentiable between $a$ and $x$, Lagrange remainder\
$R_n (x)=(f^((n+1))(xi))/((n+1)!)(x-a)^(n+1)$ for some $xi$ between $a,x$.\
Infinite Taylor series represents $f$ only where remainder tends to zero.]),
g("08.10","Exponential expansion",[$ e^x=sum_(n=0)^infinity x^n/n! $],
[Absolutely convergent for all real or complex $x$. Local truncation: $1+x+x^2/2+O(x^3)$.],"exp",[Exact and Taylor degrees 1, 2, 4.]),
g("08.11","Sine and cosine expansions",[$ sin x=sum_(n=0)^infinity (-1)^n x^(2n+1)/(2n+1)! $],
[$cos x=sum_(n=0)^infinity (-1)^n x^(2n)/(2n)!$. Both entire. Small-angle approximations require radians.],"sin",[Sine and first- and third-degree approximations.]),
g("08.12","Logarithm",[$ ln(1+x)=sum_(n=1)^infinity (-1)^(n+1)x^n/n $],
[Converges for $-1<x<=1$, absolutely inside $abs(x)<1$. At $x=1$ conditional convergence.],"log",[Exact log and first-, second-, third-order approximations.]),
g("08.13","Generalized binomial expansion",[$ (1+x)^alpha=sum_(k=0)^infinity binom(alpha,k)x^k $],
[$abs(x)<1$ for arbitrary real $alpha$; finite polynomial for nonnegative integer $alpha$. For $k>=1$, $binom(alpha,k)=alpha(alpha-1)dots(alpha-k+1)/k!$; $binom(alpha,0)=1$.],"binomial",[Square root: exact and degrees 1 and 2.]),
g("08.14","Reciprocal and rational approximation",[$ 1/(1-x)=1+x+x^2+dots $],
[Geometric expansion for $abs(x)<1$. Finite remainder $x^(n+1)/(1-x)$ after degree $n$.],"reciprocal",[Exact reciprocal and successive polynomials on $abs(x)<1$.]),
c("08.15","Small-parameter asymptotics",[$ sqrt(1+epsilon)=1+epsilon/2-epsilon^2/8+O(epsilon^3) $],
[As $epsilon->0$. Big-O describes an error order with a fixed local bound, not a stated numerical tolerance.],
[$(1+epsilon)^(-1)=1-epsilon+epsilon^2+O(epsilon^3)$.\
$ln(1+epsilon)=epsilon-epsilon^2/2+O(epsilon^3)$.\
Nondimensionalize perturbations before expansion. An asymptotic expansion need not converge if extended to infinitely many terms.]),
c("08.16","Remainder and numerical cancellation",[$ abs(R_n)<=M abs(x-a)^(n+1)/(n+1)! $],
[$M$ bounds $abs(f^((n+1)))$ on interval between $a$ and $x$. Pick degree to meet the required error bound.],
[Near zero, direct $e^x-1$ loses digits from cancellation; use expm1 or series. Similarly use log1p for $ln(1+x)$.\
For $x>=0$ and small, $sqrt(1+x)-1=x/(sqrt(1+x)+1)$ avoids subtracting nearly equal numbers. See chapter 14.])
)
#page-footer([Taylor approximations are local; check remainder, convergence radius and numerical precision.])
