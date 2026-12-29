"""Generate print-safe engineering schematics, no external image sources."""
from pathlib import Path
import matplotlib
matplotlib.rcParams['svg.hashsalt'] = 'reference-formula-collection'
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Arc
import numpy as np
OUT=Path(__file__).resolve().parents[1]/"assets"/"diagrams"/"statics"
OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({"font.family":"DejaVu Serif","mathtext.fontset":"stix","svg.fonttype":"path","font.size":9,"lines.linewidth":1.1})
def canvas():
    fig,ax=plt.subplots(figsize=(3.15,1.35));fig.subplots_adjust(left=.035,right=.965,top=.95,bottom=.07)
    ax.set(xlim=(0,10),ylim=(0,4));ax.set_aspect("equal");ax.axis("off");return fig,ax
def arrow(ax,x,y,xx,yy,label=None,offset=(0,.25),style="-"):
    ax.annotate("",xy=(xx,yy),xytext=(x,y),arrowprops={"arrowstyle":"-|>","color":"black","lw":1.1,"linestyle":style})
    if label: ax.text((x+xx)/2+offset[0],(y+yy)/2+offset[1],label,ha="center",va="center")
def line(ax,x,y,xx,yy,**kw):ax.plot([x,xx],[y,yy],color="black",**kw)
def ground(ax,x,y,w):
    line(ax,x,y,x+w,y)
    for t in np.arange(x,x+w,.35):line(ax,t,y,t-.2,y-.2,lw=.5)
def support(ax,x,y,roller=False):
    ax.add_patch(Polygon([(x,y),(x-.42,y-.65),(x+.42,y-.65)],closed=True,fill=False,lw=1))
    if roller:
        for xx in (x-.24,x+.24):ax.add_patch(plt.Circle((xx,y-.79),.13,fill=False,lw=.75))
        ground(ax,x-.72,y-.94,1.44)
    else:ground(ax,x-.72,y-.65,1.44)
def done(fig,name):fig.savefig(OUT/(name+".svg"),metadata={"Date":None});plt.close(fig)
# Free body diagram
f,a=canvas();a.add_patch(Rectangle((3.5,1.2),3,1.55,fill=False,lw=1.2));arrow(a,5,2.0,5,3.8,"$N$",(.35,0));arrow(a,5,2,5,.25,"$W$",(.35,0));arrow(a,5,2,8.5,2,"$F$");arrow(a,5,2,1.5,2,"$F_f$");done(f,"free-body")
# Resolution
f,a=canvas();arrow(a,2,0.65,8.4,.65,"$F_x$",(0,-.35));arrow(a,8.4,.65,8.4,3.4,"$F_y$",(.45,0));arrow(a,2,.65,8.4,3.4,"$F$",(-.2,.35));a.add_patch(Arc((2,.65),2.3,1.6,theta1=0,theta2=24,lw=.8));a.text(3.65,1.0,r"$\theta$",fontsize=8);done(f,"resolve")
# Moment about A with horizontal lever and vertical force
f,a=canvas();a.scatter([2],[1.3],s=22,color="black");a.text(1.75,.95,"$O$");line(a,2,1.3,7.5,1.3,lw=1.5);arrow(a,7.5,1.3,7.5,3.7,"$F$",(.35,0));arrow(a,2,.6,7.5,.6,"$d_\\perp$",(0,-.25));a.add_patch(Arc((2,1.3),2.4,2.4,theta1=30,theta2=155,lw=1));arrow(a,1.07,2.05,.86,1.69);a.text(2.1,2.95,"$M_O$");done(f,"moment")
# Force couple
f,a=canvas();line(a,2.5,1.3,7.5,1.3,lw=1.5);arrow(a,2.5,1.3,2.5,3.4,"$F$",(-.4,0));arrow(a,7.5,1.3,7.5,.2,"$F$",(.4,0));arrow(a,2.5,.62,7.5,.62,"$d$",(0,.3));done(f,"couple")
# Support types
f,a=canvas();support(a,2,2.2);support(a,5,2.2,True);line(a,7.5,1.6,7.5,3.1);line(a,7.5,2.35,9,2.35,lw=1.6);a.text(2,.8,"pin",ha="center");a.text(5,.8,"roller",ha="center");a.text(8.25,.8,"fixed",ha="center");arrow(a,2,2.2,2,3.65,"$R_y$",(-.38,0));arrow(a,2,2.2,3.4,2.2,"$R_x$");arrow(a,5,2.2,5,3.65,"$R$",(0.33,0));arrow(a,7.5,2.35,7.5,3.65,"$R_y$",(-.38,0));arrow(a,7.5,2.35,9,2.35,"$R_x$",(0,.3));a.add_patch(Arc((7.5,2.35),1.2,1.2,theta1=180,theta2=330,lw=.8));a.text(7.7,1.4,"$M$",fontsize=8);done(f,"supports")
# Beam point load
f,a=canvas();line(a,1.4,1.9,8.6,1.9,lw=2.2);support(a,1.4,1.9);support(a,8.6,1.9,True);arrow(a,1.4,1.9,1.4,3.65,"$R_A$",(-.5,0));arrow(a,8.6,1.9,8.6,3.65,"$R_B$",(.5,0));arrow(a,4.2,3.7,4.2,1.9,"$P$",(.4,0));a.text(1.4,.6,"A",ha="center");a.text(8.6,.6,"B",ha="center");line(a,1.4,.52,8.6,.52,lw=.65);a.text(2.8,.72,"$a$",ha="center");a.text(5,.05,"$L$",ha="center");line(a,4.2,.4,4.2,.78,lw=.6);done(f,"beam")
# Distributed load
f,a=canvas();line(a,1.3,1.0,8.7,1.0,lw=2.1);line(a,1.3,3.3,8.7,3.3,lw=.9)
for xx in np.linspace(1.3,8.7,10):arrow(a,xx,3.3,xx,1.05)
a.text(5,3.65,"$w$ [N/m]",ha="center");a.text(5,.55,"$L$",ha="center");a.plot([5,5],[0,.95],":k",lw=.8);done(f,"distributed")
# Friction
f,a=canvas();ground(a,1.2,.7,7.5);a.add_patch(Rectangle((3.5,.7),3,1.25,fill=False,lw=1.3));arrow(a,5,1.3,5,3.7,"$N$",(.3,0));arrow(a,5,1.3,5,.05,"$W$",(.35,.03));arrow(a,6.5,1.3,9.2,1.3,"$F$");arrow(a,3.5,1.3,1,1.3,"$F_f$");done(f,"friction")
