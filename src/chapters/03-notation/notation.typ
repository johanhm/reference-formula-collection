#import "../../style/page.typ": page-header, page-footer, card
#page-header("FOUNDATIONS","Constants & Notation","03A","Mathematical conventions · common operators")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("03.01","Mathematical constants",[$ pi=3.14159265 dots, quad e=2.71828183 dots $],
[$pi$ is the Euclidean circle circumference-to-diameter ratio. $e$ is the natural exponential base.],
[$phi=(1+sqrt(5))/2 approx 1.618034$ (golden ratio).\
$gamma = lim_(n->infinity) (sum_(k=1)^n 1/k-ln n) approx 0.577216$ (Euler–Mascheroni constant).\
These are dimensionless mathematical constants, not measured physical parameters.]),
c("03.02","Equality, approximation and asymptotics",[$ a equiv b, quad a approx b, quad f tilde g $],
[Equality is exact; identity holds over the stated domain. Approximate equality requires an error context.],
[$f tilde g$ as $x->a$ means $f/g->1$, provided ratio is defined.\
$f=O(g)$ means $abs(f)<=C abs(g)$ locally in the stated limit for some finite $C$.\
$f=o(g)$ means $f/g->0$. See chapter 39 for complexity.]),
c("03.03","Sum, product and factorial",[$ sum_(k=m)^n a_k, quad product_(k=m)^n a_k $],
[Summation and multiplication run over integer indices. Empty sum = 0; empty product = 1.],
[$n! = product_(k=1)^n k$, $0! =1$.\
$binom(n,k)=n!/(k!(n-k)!)$ for integers $0<=k<=n$.\
Index changes may alter bounds; e.g. $sum_(k=0)^n a_k=sum_(j=1)^(n+1) a_(j-1)$.]),
c("03.04","Intervals and rounding",[$ floor(x)<=x<=ceil(x) $],
[$floor(x)$ is greatest integer not exceeding $x$; $ceil(x)$ is least integer not below $x$.],
[$(a,b):a<x<b$; $[a,b]:a<=x<=b$.\
Half-open $[a,b):a<=x<b$.\
$floor(-1.3)=-2$, $ceil(-1.3)=-1$.\
Rounding to nearest: ties need a rule (e.g. even). Truncation toward zero is not floor for negative non-integers.]),
c("03.05","Greek symbols in context",[$ alpha, beta, gamma, delta, epsilon, theta, lambda, mu $],
[Symbols are conventions rather than universal meanings; look for local definitions and dimensions.],
[#table(columns:(1fr,2fr,1fr,2fr),inset:.7mm,stroke:.35pt,
[$rho$],[density],[$omega$],[angular freq.],
[$sigma$],[stress, deviation],[$tau$],[shear, time scale],
[$eta$],[efficiency, viscosity],[$nu$],[frequency, kinematic viscosity],
[$lambda$],[eigenvalue, wavelength],[$phi$],[phase, potential],
[$Delta$],[finite change],[$partial$],[partial derivative])]),
c("03.06","Differentials and derivative symbols",[$ (dif y)/(dif x), quad (partial f)/(partial x), quad nabla f $],
[Ordinary derivative of a one-variable function; partial derivative holds other independent coordinates fixed.],
[$dot(x)=(dif x)/(dif t)$; $dot.double(x)=(dif^2 x)/(dif t^2)$.\
$Delta x=x_2-x_1$ finite difference.\
$dif x$ differential; $delta x$ often denotes a variation.\
$integral_a^b f(x) dif x$ definite integral. Detailed validity: chapters 9–10.]),
c("03.07","Scalar, vector and matrix",[$ a, quad bold(v), quad bold(A) $],
[Scalars have one component; vectors and tensors need specified bases and transformation rules.],
[$v_i$ is component $i$; $A_(i j)$ entry at row $i$, column $j$. $A^T$ transpose, $A^*$ conjugate (for scalar), $A^dagger$ conjugate transpose (here).\
$abs(x)$ scalar absolute value; $norm(v)$ vector norm. See chapter 7.]),
c("03.08","Unit and quantity conventions",[$ Q = {Q} [Q]_"unit" $],
[Quantity = numerical value times unit. Here subscript unit distinguishes a unit from the dimensional notation in chapter 2.],
[Italic variable, upright unit: $m=5 "kg"$. Use a space between number and unit (except degree/minute/second of plane angle).\
Rad and sr are coherent dimension-one units. Frequency Hz denotes cycles/s, angular frequency rad/s; $omega=2pi f$.])
)
#page-footer([Mathematical notation varies by discipline. See chapter 43 for physical constants and SI conversions.])
