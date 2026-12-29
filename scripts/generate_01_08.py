"""Reproduce the chapter 05–08 monochrome vector illustrations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.rcParams['svg.hashsalt'] = 'reference-formula-collection'
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":9,"axes.labelsize":9,"xtick.labelsize":8,"ytick.labelsize":8,"lines.linewidth":1.3,"svg.fonttype":"none","axes.linewidth":.6,"legend.fontsize":7,"svg.hashsalt":"reference-formulas-01-08"})
def fig(xlabel="x",ylabel="y",equal=False):
    f,a=plt.subplots(figsize=(3.9,1.55),layout="constrained")
    a.set(xlabel=xlabel,ylabel=ylabel)
    if equal: a.set_aspect("equal")
    a.axhline(0,c=".65",lw=.6); a.axvline(0,c=".65",lw=.6)
    return f,a
def save(f,ch,name):
    out=ROOT/"assets"/"chapters"/f"{ch:02d}"
    out.mkdir(parents=True,exist_ok=True)
    f.savefig(out/f"{name}.svg",metadata={"Date":None}); plt.close(f)
def line(a,x,y,style="-",label=None): a.plot(x,y,style,color="black",label=label)
def arrow(a,v,label,origin=(0,0),style="-",offset=(0,0)):
    a.annotate("",xy=v,xytext=origin,arrowprops=dict(arrowstyle="->",color="black",linestyle=style,lw=1.2))
    if label:a.text(v[0]+offset[0],v[1]+offset[1],label,fontsize=8)
def arc(a,t1,t2,r=.35): 
    t=np.linspace(t1,t2,80); line(a,r*np.cos(t),r*np.sin(t))
def plain(a,xlim,ylim): a.set(xlim=xlim,ylim=ylim); a.set_xticks([]);a.set_yticks([]);a.set_xlabel("");a.set_ylabel("")
f,a=fig(equal=True); line(a,[0,4,4,0],[0,0,3,0]); arc(a,0,np.arctan(.75),.7); a.text(.83,.25,r"$\theta$");a.text(2,-.25,"a=4",ha="center");a.text(4.15,1.5,"b=3");a.text(1.7,1.75,"c=5");line(a,[3.65,3.65,4],[0,.35,.35]);plain(a,(-.3,4.8),(-.5,3.3));save(f,5,"right_triangle")
t=np.linspace(0,2*np.pi,250); x=np.cos(t); y=np.sin(t)
f,a=fig(equal=True);line(a,x,y);arrow(a,(.5,np.sqrt(3)/2),"P",offset=(.08,.03));line(a,[.5,.5],[0,np.sqrt(3)/2],"--");arc(a,0,np.pi/3);a.text(.4,.13,r"$\theta$");a.set(xlim=(-1.2,1.3),ylim=(-1.15,1.15));save(f,5,"unit_circle")
f,a=fig(r"$\theta$ (rad)","amplitude"); t=np.linspace(-np.pi,2*np.pi,400);line(a,t,np.sin(t),label="sin");line(a,t,np.cos(t),"--","cos");a.set(xticks=[-np.pi,0,np.pi,2*np.pi],xticklabels=[r"$-\pi$","0",r"$\pi$",r"$2\pi$"],ylim=(-1.2,1.2));a.legend(loc="upper right",ncol=2);save(f,5,"sincos")
f,a=fig(r"$\theta$ (rad)","tan");t=np.linspace(-np.pi/2+.1,np.pi/2-.1,200);line(a,t,np.tan(t));a.axvline(-np.pi/2,ls="--",c="black",lw=.8);a.axvline(np.pi/2,ls="--",c="black",lw=.8);a.set(xlim=(-1.9,1.9),ylim=(-4,4),xticks=[-np.pi/2,0,np.pi/2],xticklabels=[r"$-\pi/2$","0",r"$\pi/2$"]);save(f,5,"tan")
f,a=fig(equal=True);line(a,[0,3,1,0],[0,0,2,0]);a.text(.16,.18,r"$\alpha$");a.text(2.5,.15,r"$\beta$");a.text(1.02,1.58,r"$\gamma$");a.text(1.55,-.25,"c");a.text(2.15,1.06,"a");a.text(.27,1.14,"b");plain(a,(-.3,3.3),(-.4,2.25));save(f,5,"triangle")
f,a=fig(equal=True);t=np.linspace(0,2*np.pi,250);line(a,np.cos(t),np.sin(t));s=np.linspace(0,np.pi/3,100);a.fill(np.r_[0,np.cos(s),0],np.r_[0,np.sin(s),0],facecolor=".9",edgecolor="black",hatch="///");a.text(.67,.05,r"$r$",bbox=dict(facecolor="white",edgecolor="none",pad=0.4));a.text(.32,.23,r"$\theta$",bbox=dict(facecolor="white",edgecolor="none",pad=0.4));plain(a,(-1.15,1.15),(-1.15,1.15));save(f,5,"sector")
f,a=fig(equal=True);line(a,2*np.cos(t),np.sin(t));a.plot([-np.sqrt(3),np.sqrt(3)],[0,0],"ko",ms=3);a.text(-1.73,.14,"F₁",ha="center");a.text(1.73,.14,"F₂",ha="center");a.set(xlim=(-2.3,2.3),ylim=(-1.2,1.2));save(f,5,"ellipse")
f,a=fig(equal=True);y=np.linspace(-1.4,1.4,220);line(a,y*y/2,y);a.axvline(-.5,ls="--",color="black",lw=.8);a.plot(.5,0,"ko",ms=3);a.text(.55,.18,"focus");a.text(-.55,-1.37,"directrix",ha="right");a.set(xlim=(-1.35,1.6),ylim=(-1.5,1.5));save(f,5,"parabola")
f,a=fig(equal=True);t=np.linspace(-1.4,1.4,200);line(a,np.cosh(t),.7*np.sinh(t));line(a,-np.cosh(t),.7*np.sinh(t));line(a,[-2.2,2.2],[-1.54,1.54],"--");line(a,[-2.2,2.2],[1.54,-1.54],"--");a.set(xlim=(-2.4,2.4),ylim=(-1.6,1.6));save(f,5,"hyperbola")
for name in ["argand","conjugate","rotation","roots"]:
    f,a=fig("Re","Im",True)
    if name=="argand":
        arrow(a,(2,1),"z",offset=(.1,.05));line(a,[0,2,2],[0,0,1],"--");arc(a,0,np.arctan(.5),.7);a.text(.7,.12,r"$\theta$");a.set(xlim=(-.5,2.6),ylim=(-.25,1.4))
    elif name=="conjugate":
        arrow(a,(2,1),"z",offset=(.07,.06));arrow(a,(2,-1),r"$\bar{z}$",offset=(.08,-.12));line(a,[2,2],[-1,1],"--");a.set(xlim=(-.5,2.7),ylim=(-1.3,1.3))
    elif name=="rotation":
        arrow(a,(1,0),"z",offset=(.09,.05));arrow(a,(0,1),"iz",offset=(.08,.05));arc(a,0,np.pi/2,.7);a.set(xlim=(-.3,1.4),ylim=(-.25,1.3))
    else:
        t=np.linspace(0,2*np.pi,250);line(a,np.cos(t),np.sin(t),"--")
        for (u,v),s in zip([(1,0),(0,1),(-1,0),(0,-1)],["1","i","−1","−i"]):
            a.plot(u,v,"ko",ms=3);a.text(u+.11,v+.07,s)
        a.set(xlim=(-1.4,1.4),ylim=(-1.3,1.3))
    save(f,6,name)
f,a=fig(r"$\omega t$ (rad)","real part");t=np.linspace(0,2*np.pi,200);line(a,t,np.cos(t));a.set(xticks=[0,np.pi/2,np.pi,3*np.pi/2,2*np.pi],xticklabels=["0",r"$\pi/2$",r"$\pi$",r"$3\pi/2$",r"$2\pi$"]);save(f,6,"phasor")
f,a=fig(equal=True);arrow(a,(2,.5),"a");arrow(a,(.6,1),"b");arrow(a,(2.6,1.5),"a+b",offset=(.06,.07));line(a,[2,2.6,.6],[.5,1.5,1],"--");a.set(xlim=(-.2,3.2),ylim=(-.2,1.8));save(f,7,"addition")
f,a=fig(equal=True);arrow(a,(2.4,0),"b");arrow(a,(1.6,1.1),"a");arrow(a,(1.6,0),"proj",offset=(-.3,-.24));line(a,[1.6,1.6],[0,1.1],"--");a.set(xlim=(-.3,3),ylim=(-.4,1.5));save(f,7,"projection")
f,a=fig(equal=True);arrow(a,(1,0),"e₁");arrow(a,(0,1),"e₂");arrow(a,(.8,.6),"b₁");arrow(a,(-.6,.8),"b₂");arrow(a,(1,1.2),"v");a.set(xlim=(-.9,1.7),ylim=(-.2,1.5));save(f,7,"basis")
f,a=fig(equal=True);orig=np.array([[0,0],[1,0],[1,1],[0,1],[0,0]]).T;A=np.array([[2,.5],[0,1]]);mapped=A@orig;line(a,*orig,"--","original");line(a,*mapped,label="mapped");a.set(xlim=(-.3,2.8),ylim=(-.25,1.4));a.legend(loc="upper left");save(f,7,"det")
f,a=fig(equal=True);arrow(a,(1,0),"v₁");arrow(a,(2,0),"Av₁",offset=(.05,.08));arrow(a,(0,1),"v₂");arrow(a,(0,.5),"Av₂",offset=(.1,.05));a.set(xlim=(-.2,2.55),ylim=(-.15,1.3));save(f,7,"eigen")
f,a=fig();x=np.arange(1,7);y=np.array([1.5,2,4,3.4,5.3,5.9]);m,b=np.polyfit(x,y,1);a.plot(x,y,"ko",ms=3);line(a,[.5,6.5],[m*.5+b,m*6.5+b]);a.vlines(x,np.minimum(y,m*x+b),np.maximum(y,m*x+b),linestyles="--",colors="black",lw=.8);save(f,7,"least_squares")
t=np.linspace(0,2*np.pi,250); 
for name,k in [("svd",2),("condition",6)]:
    f,a=fig(equal=True);line(a,np.cos(t),np.sin(t),"--","unit circle");line(a,k*np.cos(t),np.sin(t),label="mapped");a.set(xlim=(-k-0.4,k+.4),ylim=(-1.3,1.3));a.legend(loc="upper left");save(f,7,name)
f,a=fig(equal=True);line(a,2*np.cos(t),np.sin(t));arrow(a,(1.5,0),"x");arrow(a,(0,1.5),"y");arrow(a,(1.2,.9),"x′");arrow(a,(-.9,1.2),"y′");a.set(xlim=(-2.2,2.2),ylim=(-1.15,1.85));save(f,7,"tensor")
n=np.arange(1,21)
f,a=fig("n","aₙ");a.plot(n,1/n,"ko",ms=2.8);a.axhline(.1,ls="--",c="black",lw=.8,label=r"$\epsilon=0.1$");a.legend();save(f,8,"sequence")
f,a=fig("n","Sₙ");line(a,n,np.cumsum(.5**(n-1)),label="r=0.5");line(a,n,np.cumsum((-.5)**(n-1)),"--","r=−0.5");a.legend();save(f,8,"geometric")
f,a=fig("n","Sₙ");line(a,n,np.cumsum(1/n),label="p=1");line(a,n,np.cumsum(1/n**2),"--","p=2");a.legend();save(f,8,"pseries")
f,a=fig("n","Sₙ");line(a,n,np.cumsum((-1)**(n-1)/n));a.axhline(np.log(2),ls="--",c="black",lw=.8,label="ln 2");a.legend();save(f,8,"alternating")
for name,x,exact,approxs in [
    ("exp",np.linspace(-2,2,200),np.exp,[lambda x:1+x,lambda x:1+x+x*x/2,lambda x:1+x+x*x/2+x**3/6+x**4/24]),
    ("sin",np.linspace(-2.2,2.2,200),np.sin,[lambda x:x,lambda x:x-x**3/6]),
    ("log",np.linspace(-.75,.9,200),np.log1p,[lambda x:x,lambda x:x-x*x/2,lambda x:x-x*x/2+x**3/3]),
    ("binomial",np.linspace(-.75,.95,200),lambda x:np.sqrt(1+x),[lambda x:1+x/2,lambda x:1+x/2-x*x/8]),
    ("reciprocal",np.linspace(-.85,.85,200),lambda x:1/(1-x),[lambda x:1+x,lambda x:1+x+x*x,lambda x:1+x+x*x+x**3+x**4])
]:
    f,a=fig("x","f(x)");line(a,x,exact(x),label="exact")
    for i,fun in enumerate(approxs): line(a,x,fun(x),["--",":","-."][i],f"T{[1,2,4][i] if name not in ('sin','log') else ([1,3][i] if name=='sin' else [1,2,3][i])}")
    a.legend(loc="upper left",ncol=2);save(f,8,name)
