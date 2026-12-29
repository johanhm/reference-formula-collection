"""Generate the eight reproducible illustrations of the appendix 44B card grid."""
from pathlib import Path
import numpy as np
from scipy import special
import matplotlib
matplotlib.rcParams['svg.hashsalt'] = 'reference-formula-collection'
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"assets"/"chapters"/"44"
OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":9,"axes.labelsize":9,"xtick.labelsize":8,"ytick.labelsize":8,"lines.linewidth":1.3,"svg.fonttype":"none","axes.linewidth":.6,"legend.fontsize":7,"svg.hashsalt":"reference-formulas-44b"})
def plot(name,x,curves,xlabel="x",ylim=None,marker=None):
    f,a=plt.subplots(figsize=(3.9,1.58),layout="constrained")
    a.axhline(0,c=".65",lw=.6);a.axvline(0,c=".65",lw=.6)
    for i,(label,y) in enumerate(curves):
        a.plot(x,y,ls=["-","--",":","-."][i%4],c="black",label=label)
    if marker: a.plot(*marker,"ko",ms=3)
    a.set(xlabel=xlabel,ylabel="value",ylim=ylim)
    a.legend(loc="best",ncol=2)
    f.savefig(OUT/f"supplement-{name}.svg",metadata={"Date":None});plt.close(f)
x=np.linspace(.08,12,450);plot("bessel",x,[("$J_0$",special.jv(0,x)),("$J_1$",special.jv(1,x)),("$Y_0$",special.yv(0,x))])
x=np.linspace(.1,3,300);plot("modified",x,[("$I_0$",special.iv(0,x)),("$K_0$",special.kv(0,x))])
x=np.linspace(-5,2,350);ai,_,bi,_=special.airy(x);plot("airy",x,[("Ai",ai),("Bi",bi)],ylim=(-1,3.5))
x=np.linspace(0,1,300);plot("beta",x,[("$a=2,b=5$",x*(1-x)**4/special.beta(2,5)),("$a=3,b=3$",x*x*(1-x)**2/special.beta(3,3))],"t")
x=np.linspace(-.9,.95,400);plot("hypergeometric",x,[("$F(1,1;2;x)$",special.hyp2f1(1,1,2,x)),("$F(1,1;3;x)$",special.hyp2f1(1,1,3,x))])
x=np.linspace(0,.995,350);plot("elliptic",x,[("K",special.ellipk(x*x)),("E",special.ellipe(x*x))],"k")
x=np.linspace(-1/np.e+1e-8,3,600); lower=np.full_like(x,np.nan); valid=x<0;lower[valid]=special.lambertw(x[valid],-1).real;plot("lambert",x,[("$W_0$",special.lambertw(x).real),("$W_{-1}$", lower)],ylim=(-6,1.3),marker=(-1/np.e,-1))
x=np.linspace(-2,2,400);plot("hermite",x,[(f"$H_{n}$",special.eval_hermite(n,x)) for n in range(4)])
