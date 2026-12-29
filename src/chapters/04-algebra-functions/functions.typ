#import "../../style/page.typ": page-header, page-footer, card
#let function-card(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/plots/functions/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("MATHEMATICS", "Functions & Calculus Preview", "04A", "Real-valued functions · Cartesian coordinates")
#grid(columns: (1fr,1fr,1fr), gutter: 1mm, row-gutter: 0mm,
 function-card("04.01", "Linear", [$ f(x) = m x + b $], [
  $m = (y_2-y_1)/(x_2-x_1)$ (slope) \
  $f(0)=b$; root $x=-b/m$ if $m != 0$. \
  Domain: $RR$.
 ], "linear", [Example: $y=0.85x+1$]),
 function-card("04.02", "Quadratic", [$ f(x) = a x^2 + b x + c $], [
  $x_(1,2)=(-b plus.minus sqrt(b^2-4 a c))/(2a)$ \
  Vertex: $x_v=-b/(2a)$, $y_v=f(x_v)$. \
  $a != 0$; real roots iff $b^2-4 a c >= 0$.
 ], "quadratic", [Example: $y=x^2-1$]),
 function-card("04.03", "Polynomial", [$ f(x) = sum_(k=0)^n a_k x^k $], [
  $n$ integer, $n>=0$; $a_n != 0$. \
  Roots satisfy $f(x)=0$; at most $n$ real roots. \
  Domain: $RR$.
 ], "polynomial", [Example: $y=x^3-2x$]),
 function-card("04.04", "Powers & roots", [$ f(x)=x^p, quad root(n,x)=x^(1/n) $], [
  $x^p x^q=x^(p+q)$; $(x^p)^q=x^(p q)$ for $x>0$. \
  $sqrt(x)$ defined for $x>=0$ over $RR$. \
  $x^2$ and $sqrt(x)$ are inverses on $x>=0$.
 ], "power", [Solid: square · dashed: square root]),
 function-card("04.05", "Reciprocal", [$ f(x)=k/x quad (x!=0) $], [
  $x=0$ vertical asymptote; $y=0$ horizontal. \
  $lim_(x -> plus.minus infinity) k/x = 0$. \
  $k!=0$; inverse proportion $x y=k$.
 ], "reciprocal", [Example: $y=1/x$]),
 function-card("04.06", "Absolute value", [$ f(x) = abs(x) $], [
  $abs(x)= cases(x space "if" x>=0, -x space "if" x<0) $ \
  $abs(x)>=0$; $abs(x)^2=x^2$. \
  Symmetric about $y$-axis.
 ], "absolute", [Example: $y=abs(x)$]),
 function-card("04.07", "Exponential", [$ f(x) = a^x quad (a>0, a!=1) $], [
  Growth: $a>1$; decay: $0<a<1$. \
  $a^0=1$, $a^(x+y)=a^x a^y$. \
  Domain $RR$; range $(0,infinity)$.
 ], "exponential", [Solid: growth · dashed: decay]),
 function-card("04.08", "Logarithm", [$ f(x)=log_a x quad (x>0) $], [
  $log_a x=y <=> a^y=x$; $a>0, a!=1$. \
  $log_a (u v)=log_a u+log_a v$ for $u,v>0$. \
  $ln x=log_e x$; $log_a 1=0$.
 ], "log", [Solid: natural log · dashed: base 2]),
 function-card("04.09", "Trigonometric", [$ y= A sin(omega x+phi)+c $], [
  Amplitude $abs(A)$; period $T=2pi/abs(omega)$. \
  $sin^2 x+cos^2 x=1$; $tan x=(sin x)/(cos x)$. \
  Angles in radians; $A, omega!=0$.
 ], "trig", [Solid: sine · dashed: cosine]),
 function-card("04.10", "Limit & continuity", [$ lim_(x -> a) f(x)=L $], [
  Limit exists if both one-sided limits match. \
  Continuous at $a$ iff $lim_(x -> a) f(x)=f(a)$. \
  A function value can differ from its limit.
 ], "limit", [Hole: limit · filled point: actual value]),
 function-card("04.11", "Derivative", [$ f'(x)=lim_(h -> 0) (f(x+h)-f(x))/h $], [
  $(x^n)'=n x^(n-1)$; $(e^x)'=e^x$. \
  $(u v)' = u'v+u v'$; $(f compose g)'=(f' compose g) g'$. \
  Tangent: $y=f(a)+f'(a)(x-a)$.
 ], "derivative", [Solid: $x^2$ · dashed: tangent at $x=1$]),
 function-card("04.12", "Integral", [$ integral_a^b f(x) dif x = F(b)-F(a) $], [
  $F'=f$; $integral f(x) dif x=F(x)+C$. \
  $integral x^n dif x=x^(n+1)/(n+1)+C$, $n!= -1$. \
  Definite integral = signed area.
 ], "integral", [Hatched region: $integral_a^b f(x) dif x$]),
)

#page-footer([For full calculus see chapters 9–10. Notation: $RR$ real numbers; $e approx 2.71828$; $pi approx 3.14159$; $C$ integration constant.])
