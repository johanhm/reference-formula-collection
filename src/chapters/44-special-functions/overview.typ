#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/44/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("REFERENCE","Special Functions & Identities","44","Analytic functions commonly used in engineering")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("01", "Hyperbolic functions", [$ sinh x=(e^x-e^(-x))/2, quad cosh x=(e^x+e^(-x))/2 $], [$cosh^2 x-sinh^2 x=1$; $tanh x=(sinh x)/(cosh x)$. Used in catenaries, diffusion and differential equations.], "hyperbolic", [Sinh, cosh and tanh]),
 fcard("02", "Gamma function", [$ Gamma(x)=integral_0^infinity t^(x-1)e^(-t) dif t $], [Integral for real x>0. $Gamma(x+1)=x Gamma(x)$ and $Gamma(n+1)=n!$ for nonnegative integers. Extends factorial.], "gamma", [Gamma function on positive real axis]),
 fcard("03", "Error function", [$ "erf"(x)=2/sqrt(pi) integral_0^x e^(-t^2) dif t $], [Odd function; complementary error function erfc(x)=1−erf(x). Appears in Gaussian probabilities and diffusion.], "erf", [Error function approaches ±1]),
 fcard("04", "Normalized sinc", [$ "sinc"(x)=sin(pi x)/(pi x) $], [Define sinc(0)=1 by continuity. Sometimes unnormalized convention uses sin(x)/x; always specify convention. Appears in ideal sampling and diffraction.], "sinc", [Normalized sinc with zeros at nonzero integers]),
 fcard("05", "Legendre polynomials", [$ (n+1)P_(n+1)=(2n+1)x P_n-n P_(n-1) $], [$P_0=1$, $P_1=x$, recurrence n≥1. Orthogonal on [−1,1] with unit weight; important for spherical problems.], "legendre", [First three nonconstant Legendre polynomials]),
 fcard("06", "Chebyshev polynomials", [$ T_n (x)=cos(n arccos x) $], [For $abs(x)<=1$; $T_0=1,T_1=x$ and $T_(n+1)=2 x T_n-T_(n-1)$ for n≥1. Useful for approximation.], "chebyshev", [First-kind Chebyshev polynomials T₁ to T₃]),
 fcard("07", "Gaussian kernel", [$ g(x)=e^(-x^2/2)/sqrt(2pi) $], [Standard normal density; total integral over real line =1. General normal density uses $(x-mu)/sigma$ and scales by $1/sigma$, sigma>0.], "gaussian", [Normalized Gaussian density]),
 fcard("08", "Logistic function", [$ "sigmoid"(x)=1/(1+e^(-x)) $], [Real-valued x; output (0,1), midpoint ½ at x=0, derivative $s'(x)=s(x)(1-s(x))$. Used in sigmoidal models.], "logistic", [Logistic curve saturates at zero and one]),
)
#page-footer([See chapter conditions and reference index; plotted examples are explanatory, not engineering design data.])
