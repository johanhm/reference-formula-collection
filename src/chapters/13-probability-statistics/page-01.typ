#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Probability & statistics", "13.01", "Probability laws and distributions")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Probability axioms", [$ P(Omega)=1, quad P(A)>=0, quad P(A union B)=P(A)+P(B) $], [
  Last relation for disjoint events; general countable additivity. \
  Complement: $P(A^c)=1-P(A)$. \
  Union: $P(A union B)=P(A)+P(B)-P(A inter B)$.
  ], image("../../../assets/chapters/13/13.01.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Events as subsets of sample space]),
  card("02", "Conditional probability & Bayes", [$ P(A|B)=(P(B|A)P(A))/(P(B)), quad P(B)>0 $], [
  $P(B)=sum_i P(B|A_i)P(A_i)$ for partition $A_i$. \
  Independence iff $P(A inter B)=P(A)P(B)$. \
  Posterior = likelihood × prior / evidence.
  ], image("../../../assets/chapters/13/13.01.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Probability tree: multiply along branches]),
  card("03", "Random variable: PMF, PDF, CDF", [$ F_X (x)=P(X<=x), quad f_X (x)=F_X^prime (x) $], [
  Discrete mass $p(x)=P(X=x)$; $sum p=1$. \
  Continuous density: $f>=0$, $integral f=1$. \
  $P(a<X<=b)=F_X (b)-F_X (a)$.
  ], image("../../../assets/chapters/13/13.01.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Standard normal density and cumulative probability]),
  card("04", "Expectations & variance", [$ mu=E[X], quad sigma^2=E[(X-mu)^2]=E[X^2]-mu^2 $], [
  $E[g(X)]=sum g(x)p(x)$ or $integral g(x)f(x)dif x$. \
  $E[a X+b]=a mu+b$. \
  $op("Var")(a X+b)=a^2 sigma^2$; moments must exist.
  ], image("../../../assets/chapters/13/13.01.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Equal means, different variances]),
  card("05", "Bernoulli & binomial", [$ P(X=k)=binom(n,k)p^k dot (1-p)^(n-k) $], [
  $k=0,...,n$, independent identical Bernoulli trials. \
  $E[X]=n p$, $op("Var")(X)=n p (1-p)$. \
  Bernoulli case $n=1$.
  ], image("../../../assets/chapters/13/13.01.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Binomial n=4, p=.5]),
  card("06", "Poisson distribution", [$ P(X=k)=e^(-lambda) lambda^k/k!, quad k=0,1,... $], [
  $lambda>0$; count in a fixed interval of a homogeneous Poisson process. \
  Mean and variance both $lambda$. \
  Rare-event limit of binomial for $n p -> lambda$.
  ], image("../../../assets/chapters/13/13.01.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Poisson PMF, λ=3]),
  card("07", "Normal distribution", [$ f(x)=1/(sigma sqrt(2pi)) exp(-(x-mu)^2/(2 sigma^2)) $], [
  $sigma>0$; standardize $Z=(X-mu)/sigma$. \
  Approx. 68.3%, 95.4%, 99.7% within 1,2,3σ. \
  Multivariate normal uses covariance matrix.
  ], image("../../../assets/chapters/13/13.01.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Standard normal bell curve]),
  card("08", "Exponential & uniform", [$ f_(exp) (t)=lambda e^(-lambda t), quad f_U (x)=1/(b-a) $], [
  Exponential: $t>=0$, $lambda>0$, mean $1/lambda$, var $1/lambda^2$. \
  Uniform on $[a,b]$: mean $(a+b)/2$, var $(b-a)^2/12$. \
  Exponential waiting time is memoryless.
  ], image("../../../assets/chapters/13/13.01.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Exponential and uniform density]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
