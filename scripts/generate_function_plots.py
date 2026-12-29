"""Generate reproducible monochrome vector charts for the reference sheet."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.rcParams['svg.hashsalt'] = 'reference-formula-collection'
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "assets" / "plots" / "functions"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "DejaVu Serif", "font.size": 7,
    "mathtext.fontset": "stix", "svg.fonttype": "path",
    "axes.linewidth": .55, "axes.edgecolor": "black",
    "xtick.labelsize": 6.2, "ytick.labelsize": 6.2,
    "xtick.major.size": 2.2, "ytick.major.size": 2.2,
    "xtick.major.width": .5, "ytick.major.width": .5,
    "lines.linewidth": 1.25, "axes.unicode_minus": True,
    "figure.facecolor": "white", "axes.facecolor": "white",
})
def axes(xlim, ylim, xticks, yticks):
    fig, ax = plt.subplots(figsize=(2.18, 1.43))
    fig.subplots_adjust(left=.16, right=.95, bottom=.16, top=.94)
    ax.set(xlim=xlim, ylim=ylim, xticks=xticks, yticks=yticks)
    ax.grid(color=".84", linewidth=.4, linestyle=":")
    for side in ax.spines.values(): side.set_visible(False)
    ax.axhline(0, color="black", linewidth=.65, zorder=2)
    ax.axvline(0, color="black", linewidth=.65, zorder=2)
    ax.tick_params(direction="out", color=".45", pad=2)
    ax.text(.99,.035,"$x$", ha="right",va="bottom",transform=ax.transAxes,fontsize=7)
    ax.text(.025,.98,"$y$",ha="left",va="top",transform=ax.transAxes,fontsize=7)
    return fig, ax
def plot(ax, x, y, style="-", label=None, **kw):
    return ax.plot(x,y,style,color="black",label=label,zorder=3,**kw)
def legend(ax, loc="upper left"):
    ax.legend(loc=loc,fontsize=6,frameon=False,handlelength=1.5,borderaxespad=.35,labelspacing=.15,handletextpad=.35)
def finish(fig, name):
    fig.savefig(OUT / (name+".svg"), format="svg", metadata={"Date":None})
    plt.close(fig)
x=np.linspace(-3,3,601)
f,a=axes((-3,3),(-4,4),[-2,0,2],[-4,-2,0,2,4]);plot(a,x,.85*x+1);a.plot([0,2],[1,1],":k",lw=.8);a.plot([2,2],[1,2.7],":k",lw=.8);a.scatter([0],[1],s=9,c="black",zorder=4);a.text(-.18,1.22,"$b$",ha="right");a.text(1.13,.66,"$\\Delta x$");a.text(2.07,1.8,"$\\Delta y$");finish(f,"linear")
f,a=axes((-3,3),(-2.2,5.2),[-2,0,2],[-2,0,2,4]);plot(a,x,x*x-1);a.scatter([-1,1,0],[0,0,-1],s=9,c="black",zorder=4);a.annotate("vertex",xy=(0,-1),xytext=(.65,-1.75),fontsize=6,arrowprops={"arrowstyle":"-","lw":.55});finish(f,"quadratic")
f,a=axes((-2.5,2.5),(-4,4),[-2,-1,0,1,2],[-4,-2,0,2,4]);plot(a,x,x**3-2*x);a.scatter([0],[0],s=9,c="black");finish(f,"polynomial")
f,a=axes((-3,3.8),(-2.9,4),[-2,0,2],[-2,0,2,4]);xp=np.linspace(0,3.8,400);plot(a,x,x*x,label="$x^2$");plot(a,xp,np.sqrt(xp),"--",label="$\\sqrt{x}$");finish(f,"power")
f,a=axes((-4,4),(-4,4),[-4,-2,0,2,4],[-4,-2,0,2,4]);forbidden=np.linspace(.09,4,300);plot(a,forbidden,1/forbidden);plot(a,-forbidden,-1/forbidden);a.axvline(0,ls="--",color=".4",lw=.8);a.axhline(0,ls="--",color=".4",lw=.8);finish(f,"reciprocal")
f,a=axes((-3,3),(-.8,3.4),[-2,0,2],[0,1,2,3]);plot(a,x,np.abs(x));plot(a,np.array([0]),[0],marker="o",ms=2);finish(f,"absolute")
f,a=axes((-3,3),(-.5,6.1),[-2,0,2],[0,2,4,6]);plot(a,x,2**x,label="$2^x$");plot(a,x,.5**x,"--",label="$(1/2)^x$");a.scatter([0],[1],s=9,c="black");finish(f,"exponential")
f,a=axes((-.7,4.2),(-2.4,2.5),[0,1,2,3,4],[-2,-1,0,1,2]);xx=np.linspace(.035,4.2,400);plot(a,xx,np.log(xx),label="$\\ln x$");plot(a,xx,np.log2(xx),"--",label="$\\log_2 x$");a.scatter([1],[0],s=9,c="black");finish(f,"log")
f,a=axes((-np.pi,np.pi),(-1.5,1.5),[-np.pi,-np.pi/2,0,np.pi/2,np.pi],[-1,0,1]);a.set_xticklabels(["$-\\pi$","$-\\pi/2$","0","$\\pi/2$","$\\pi$"]);xx=np.linspace(-np.pi,np.pi,400);plot(a,xx,np.sin(xx),label="$\\sin x$");plot(a,xx,np.cos(xx),"--",label="$\\cos x$");finish(f,"trig")
f,a=axes((-2.5,2.5),(-.5,5),[-2,-1,0,1,2],[0,2,4]);xx=np.linspace(-2.4,2.4,400);plot(a,xx,xx+3);a.scatter([1],[4],s=27,facecolors="white",edgecolors="black",zorder=5);a.scatter([1],[1],s=15,c="black",zorder=5);a.annotate("$L$",xy=(1,4),xytext=(-.2,4.5),fontsize=7,arrowprops={"arrowstyle":"-","lw":.55});a.annotate("$f(a)$",xy=(1,1),xytext=(1.34,.4),fontsize=6.5,arrowprops={"arrowstyle":"-","lw":.55});a.axvline(1,ls=":",color=".55",lw=.6);finish(f,"limit")
f,a=axes((-2.1,2.7),(-1,5),[-2,-1,0,1,2],[0,2,4]);xx=np.linspace(-2.1,2.7,400);plot(a,xx,xx**2);plot(a,xx,2*xx-1,"--");a.scatter([1],[1],s=12,c="black",zorder=5);finish(f,"derivative")
f,a=axes((-0.5,3.3),(-.5,6),[0,1,2,3],[0,2,4,6]);xx=np.linspace(-.5,3.3,300);plot(a,xx,xx**2/2+1);xi=np.linspace(.5,2.5,200);a.fill_between(xi,0,xi**2/2+1,color=".82",hatch="///",edgecolor=".55",linewidth=.4,zorder=1);a.axvline(.5,ymin=.5/6.5,ymax=(.5+1.125)/6.5,color="black",lw=.7);a.axvline(2.5,ymin=.5/6.5,ymax=(.5+4.125)/6.5,color="black",lw=.7);a.text(.5,-.35,"$a$",ha="center",fontsize=7);a.text(2.5,-.35,"$b$",ha="center",fontsize=7);finish(f,"integral")
