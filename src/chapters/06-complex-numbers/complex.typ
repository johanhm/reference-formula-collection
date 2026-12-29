#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Complex Numbers","06A","Argand plane · polar form · phasors")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/06/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
g("06.01","Cartesian and polar form",[$ z=x+i y=r (cos theta+i sin theta) $],
[$i^2=-1$; $r=abs(z)=sqrt(x^2+y^2)$; $theta=arg z="atan2"(y,x)$ modulo $2pi$. Undefined argument at zero.],"argand",[Example $z=2+i$.]),
c("06.02","Arithmetic",[$ (a+i b)(c+i d)=(a c-b d)+i(a d+b c) $],
[Add and subtract components, distribute multiplication using $i^2=-1$.],
[$(a+i b)+(c+i d)=(a+c)+i(b+d)$.\
$(a+i b)/(c+i d)=((a c+b d)+i(b c-a d))/(c^2+d^2)$ for $(c,d)!=(0,0)$.\
$z_1 z_2$ multiplies magnitudes and adds arguments. Division divides magnitudes and subtracts arguments.]),
g("06.03","Conjugation and modulus",[$ overline(z)=x-i y, quad z overline(z)=abs(z)^2 $],
[Conjugation reverses imaginary part; $overline(z w)=overline(z) overline(w)$; $abs(z w)=abs(z)abs(w)$.],"conjugate",[Reflection across real axis.]),
g("06.04","Euler's formula",[$ e^(i theta)=cos theta+i sin theta $],
[$e^(i pi)+1=0$. Multiplication by $e^(i theta)$ rotates by $theta$ in fixed Cartesian coordinates.],"rotation",[Multiplying by $i$ rotates by $pi/2$.]),
g("06.05","Powers and roots",[$ z^n=r^n e^(i n theta) $],
[De Moivre for integer $n$ (nonzero $z$ if $n<0$). For $z!=0$ and positive integer $n$, $n$ distinct roots.],"roots",[Four roots of unity: $e^(i k pi/2)$, $k=0,1,2,3$.]),
c("06.06","Complex logarithm and branch",[$ log z=ln r+i (theta+2pi k), quad k in ZZ $],
[For $z!=0$. Principal argument convention $(-pi,pi]$; branch cut on negative real axis for analytic principal logarithm.],
[Principal $"Log" z=ln r+i "Arg" z$ off its branch cut.\
Complex power defined via $z^w=e^(w log z)$ may be multivalued unless branch fixed.\
$n$th roots: $r^(1/n) e^(i(theta+2pi k)/n)$, $k=0,...,n-1$.]),
g("06.07","Sinusoidal phasor",[$ x(t)=Re(X e^(i omega t)) $],
[$X=A e^(i phi)$ is peak-amplitude phasor; $omega=2pi f$. Same-frequency steady-state sinusoids add as complex amplitudes.],"phasor",[Correspondence between rotating vector and real sinusoid.]),
c("06.08","Complex exponential and hyperbolic functions",[$ cos z=(e^(i z)+e^(-i z))/2 $],
[Entire functions defined by exponentials; $z in CC$.],
[$sin z=(e^(i z)-e^(-i z))/(2i)$.\
$cosh z=(e^z+e^(-z))/2$; $sinh z=(e^z-e^(-z))/2$.\
$cosh^2 z-sinh^2 z=1$.\
For real $x$, $cos(i x)=cosh x$ and $sin(i x)=i sinh x$.])
)
#page-footer([Electrical engineering often writes j rather than i. Phasor amplitude convention must be consistent.])
