#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Sequences & Series","08A","Convergence · geometric and power series")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/08/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
g("08.01","Sequence and limit",[$ lim_(n->infinity) a_n=L $],
[For each $epsilon>0$ there is $N$ such that $n>=N$ implies $abs(a_n-L)<epsilon$.],"sequence",[Sequence $1/n$ approaches zero.]),
c("08.02","Arithmetic progression",[$ a_n=a_1+(n-1)d $],
[Constant difference $d$. Finite sum $S_n=n(a_1+a_n)/2$.],
[$sum_(k=1)^n k=n(n+1)/2$;\
$sum_(k=1)^n k^2=n(n+1)(2n+1)/6$.\
$sum_(k=1)^n k^3=(n(n+1)/2)^2$.\
A nonconstant arithmetic sequence cannot converge to a finite limit.]),
g("08.03","Geometric progression",[$ sum_(k=0)^(n-1) a r^k=a(1-r^n)/(1-r) $],
[$r!=1$; if $r=1$, sum $n a$. Infinite geometric series converges to $a/(1-r)$ for $abs(r)<1$.],"geometric",[Partial sums with $a=1$, $r=1/2$ and $r=-1/2$.]),
g("08.04","Infinite series and p-test",[$ sum_(n=1)^infinity n^(-p) $],
[Converges iff real $p>1$. Necessary condition for convergence of any series: $a_n->0$, not sufficient.],"pseries",[Partial sums for $p=1$ (diverges), $p=2$ (converges).]),
c("08.05","Comparison and integral tests",[$ 0<=a_n<=b_n $],
[If nonnegative $sum b_n$ converges then $sum a_n$ converges; if $sum a_n$ diverges then $sum b_n$ diverges.],
[Limit comparison: if $a_n,b_n>0$ and $a_n/b_n->c in (0,infinity)$, both have same convergence behavior.\
Integral test: $f(n)=a_n$ for eventually positive continuous decreasing $f$, series converges iff $integral_1^infinity f(x) dif x$ converges.]),
c("08.06","Ratio and root tests",[$ L=lim abs(a_(n+1)/a_n), quad R=limsup root(n,abs(a_n)) $],
[When ratio limit exists and terms eventually nonzero; root test uses limsup. Either test gives absolute convergence when result $<1$, divergence when $>1$.],
[Result equal to one is inconclusive.\
Absolute convergence: $sum abs(a_n)$ converges, hence $sum a_n$ converges.\
Conditional convergence: series converges but series of absolute values diverges.]),
g("08.07","Alternating series",[$ sum_(n=1)^infinity (-1)^(n-1)b_n $],
[If $b_n>=0$ decreases to 0, series converges. Truncation error after $n$ terms satisfies $abs(R_n)<=b_(n+1)$.],"alternating",[Alternating harmonic partial sums bracket $ln 2$.]),
c("08.08","Power series and radius",[$ f(x)=sum_(n=0)^infinity c_n (x-a)^n $],
[Absolutely convergent for $abs(x-a)<R$, divergent for $abs(x-a)>R$. Endpoints require separate tests.],
[$1/R=limsup root(n,abs(c_n))$ (Cauchy–Hadamard).\
Inside radius, may differentiate and integrate termwise.\
For complex $z$, interval becomes disk $abs(z-a)<R$. If $R=infinity$, converges everywhere; if $R=0$, only center.])
)
#page-footer([Series convergence concerns the sequence of partial sums; sequence convergence is a separate concept.])
