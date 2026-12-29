"""Reproducible, monochrome science and computing reference figures."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.rcParams['svg.hashsalt'] = 'reference-formula-collection'
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, Polygon
from math import factorial, comb
OUT=Path(__file__).resolve().parents[1]/'assets'/'chapters'
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','svg.fonttype':'path','font.size':7,'axes.labelsize':7,'xtick.labelsize':6,'ytick.labelsize':6,'lines.linewidth':1.2,'axes.linewidth':.6,'legend.fontsize':6,'figure.facecolor':'white','axes.facecolor':'white'})
def save(f,ch,key):
 p=OUT/f'{ch:02d}';p.mkdir(parents=True,exist_ok=True);f.savefig(p/f'{key}.svg',metadata={'Date':None});plt.close(f)
def chart(ch,key,curves,xlabel,ylabel,xlim=None,ylim=None,logx=False,logy=False, extra=None):
 f,a=plt.subplots(figsize=(3.25,1.35));f.subplots_adjust(left=.21,right=.96,bottom=.29,top=.95)
 for i,(x,y,label) in enumerate(curves):
  a.plot(x,y,linestyle=['-','--',':','-.'][i%4],color='black',label=label)
 if xlim:a.set_xlim(*xlim)
 if ylim:a.set_ylim(*ylim)
 if logx:a.set_xscale('log')
 if logy:a.set_yscale('log')
 a.set_xlabel(xlabel,labelpad=1);a.set_ylabel(ylabel,labelpad=2);a.grid(color='.82',linestyle=':',lw=.5)
 if any(z for _,_,z in curves):a.legend(loc='best',frameon=False,handlelength=1.6,labelspacing=.15,borderaxespad=.2)
 if extra:extra(a)
 save(f,ch,key)
def diag(ch,key,draw):
 f,a=plt.subplots(figsize=(3.25,1.35));f.subplots_adjust(left=.02,right=.98,bottom=.04,top=.96);a.set(xlim=(0,10),ylim=(0,4));a.set_aspect('equal');a.axis('off');draw(a);save(f,ch,key)
def line(a,x,y,X,Y,**kw):a.plot([x,X],[y,Y],color='black',**kw)
def arrow(a,x,y,X,Y,**kw):a.add_patch(FancyArrowPatch((x,y),(X,Y),arrowstyle='-|>',mutation_scale=9,color='black',lw=1,**kw))
def txt(a,x,y,t,**kw):a.text(x,y,t,ha=kw.pop('ha','center'),va=kw.pop('va','center'),**kw)
def box(a,x,y,w,h,t):a.add_patch(Rectangle((x,y),w,h,fill=False,lw=.9));txt(a,x+w/2,y+h/2,t)
def dot(a,x,y,r=.11,fill=True):a.add_patch(Circle((x,y),r,facecolor='black' if fill else 'white',edgecolor='black',lw=.8))
def chain(a,labels):
 for i,t in enumerate(labels):
  x=.4+i*9.2/len(labels);w=8.5/len(labels)-.15
  box(a,x,1.4,w,1,t)
  if i<len(labels)-1:arrow(a,x+w,1.9,x+9.2/len(labels),1.9)
# 34. chemistry/electrochemistry
t=np.linspace(0,4,300);u=np.linspace(0.01,2,300)
diag(34,'stoichiometry',lambda a:(txt(a,2,2.7,'2 H₂'),txt(a,5,2.7,'+ O₂'),txt(a,8,2.7,'2 H₂O'),arrow(a,5.9,2.7,7,2.7),txt(a,2,1.4,'4 H atoms'),txt(a,5,1.4,'2 O atoms'),txt(a,8,1.4,'4 H + 2 O')))
chart(34,'concentration',[(u,1/u,None)],'Volume V [L]','c [mol/L]',ylim=(0,6))
chart(34,'gibbs',[(t,1.5-t,None)],'TΔS [kJ/mol]','ΔG [kJ/mol]',extra=lambda a:a.axhline(0,color='black',lw=.6))
r=np.linspace(.01,4,300)
chart(34,'equilibrium',[(r,np.log(r),None)],'Q/K','ΔG / RT',ylim=(-3,2),extra=lambda a:a.axhline(0,color='black',lw=.6))
p=np.logspace(-10,0,200);chart(34,'ph',[(p,-np.log10(p),None)],'H⁺ activity','pH',logx=True)
chart(34,'kinetics',[(t,np.exp(-t),None)],'kt [–]','c/c₀')
ratio=np.logspace(-2,2,200);chart(34,'nernst',[(ratio,-0.0256926*np.log(ratio)*1000,None)],'Reaction quotient Q','E–E° [mV]',logx=True)
chart(34,'faraday',[(t,t*3600/96485,None)],'Time [h]','nₑ [mol], 1 A')
# 35. materials
def cell(a):
 pts=np.array([[0,0],[1,0],[1,1],[0,1],[.5,.4],[1.5,.4],[1.5,1.4],[.5,1.4]])*1.35
 for j,center in enumerate([1.5,4.6,7.7]):
  pp=pts+[center,1.1]
  for i,k in [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]:line(a,*pp[i],*pp[k],lw=.65)
  for X,Y in pp:dot(a,X,Y,.09,False)
  if j==1:dot(a,center+1.01,2.04,.14)
  if j==2:
   for X,Y in [(center+.675,1.775),(center+1.35,2.04),(center+1.01,2.72)]:dot(a,X,Y,.13)
  txt(a,center+1,.45,['SC','BCC','FCC'][j])
diag(35,'cells',cell)
chart(35,'density',[(np.arange(1,5),np.arange(1,5)*1.,None)],'Atoms per cell Z','ρ / (M/Nₐa³)')
x=np.linspace(-4,4,300)
chart(35,'diffusion',[(x,np.exp(-x*x/0.8), 'early'),(x,.5*np.exp(-x*x/3.2),'later')],'Position x / l','Relative concentration')
T=np.linspace(300,1200,300);chart(35,'arrhenius',[(1000/T,np.exp(-6000/T),None)],'1000/T [K⁻¹]','D/D₀',logy=True)
d=np.linspace(.1,10,300);chart(35,'hallpetch',[(1/np.sqrt(d),1+0.4/np.sqrt(d),None)],'d⁻¹/² [normalized]','σᵧ/σ₀')
def lever(a):
 line(a,1,1,9,1,lw=.7);line(a,1,1,1,3.8,lw=.7)
 xx=np.linspace(0,1,200);upper=1.1+2.35*xx+.35*4*xx*(1-xx);lower=1.1+2.35*xx-.35*4*xx*(1-xx);a.plot(1+8*xx,upper,'-k');a.plot(1+8*xx,lower,'--k')
 tie=2.25;ca=1+8*np.interp(tie,upper,xx);cb=1+8*np.interp(tie,lower,xx);cm=(ca+cb)/2;line(a,ca,tie,cb,tie,lw=.8);dot(a,ca,tie);dot(a,cb,tie);dot(a,cm,tie,.12,False);txt(a,cm,2.6,'tie line');txt(a,ca,1.93,'Cα');txt(a,cm,1.93,'C₀');txt(a,cb,1.93,'Cβ');txt(a,5,.55,'Composition');txt(a,.55,3.2,'T');txt(a,3.1,3.25,'α');txt(a,6.6,1.45,'β');txt(a,6.5,2.8,'α+β',fontsize=6)
diag(35,'lever',lever)
v=np.linspace(0,1,200);chart(35,'mixture',[(v,1+3*v,'parallel'),(v,1/(1-v+v/4),'series')],'Fiber volume fraction','E/Eₘ')
n=np.logspace(2,7,300);chart(35,'fatigue',[(n,1.6*n**(-.11),None)],'Cycles N','σₐ (normalized)',logx=True)
# 36. relativity
beta=np.linspace(0,.985,400);gamma=1/np.sqrt(1-beta**2)
chart(36,'lorentz',[(beta,gamma,None)],'Speed v/c','Lorentz factor γ')
chart(36,'time',[(beta,gamma,None)],'v/c','Δt / Δτ')
chart(36,'length',[(beta,1/gamma,None)],'v/c','L/L₀')
chart(36,'velocity',[(beta,(beta+.6)/(1+.6*beta),'relativistic'),(beta,beta+.6,'Newtonian')],'u′/c','u/c')
def spacetime(a):
 arrow(a,5,.35,5,3.7);arrow(a,1,1.0,9,1.0);line(a,5,1,2.4,3.6,ls='--');line(a,5,1,7.6,3.6,ls='--');line(a,5,1,6.2,3.6,lw=1.7);txt(a,5,3.85,'ct');txt(a,9.3,1,'x');txt(a,7.6,3.75,'light');txt(a,6.65,2.5,'particle')
diag(36,'spacetime',spacetime)
p=np.linspace(0,4,300);chart(36,'energy',[(p,np.sqrt(1+p*p),'total'),(p,np.sqrt(1+p*p)-1,'kinetic')],'p/(mc)','E/(mc²)')
chart(36,'doppler',[(beta,np.sqrt((1-beta)/(1+beta)),None)],'Recession β','f_obs / f_emit')
q=np.linspace(2,12,300);chart(36,'gravity',[(q,np.sqrt(1-1/q),None)],'r/rₛ','dτ/dt (stationary)')
# 37. quantum
f=np.linspace(.2,4,300);chart(37,'photon',[(f,f,None)],'f [normalized]','E/h [same units]')
chart(37,'debroglie',[(u,1/u,None)],'p [normalized]','λ [normalized]',ylim=(0,6))
x=np.linspace(0,1,300);chart(37,'density',[(x,2*np.sin(np.pi*x)**2,'n=1'),(x,2*np.sin(2*np.pi*x)**2,'n=2')],'x/L','L|ψ|²')
chart(37,'uncertainty',[(u,0.5/u,None)],'Δx [scaled]','Minimum Δp / ℏ',ylim=(0,5))
def boxlevels(a):
 line(a,2,.25,2,3.75);line(a,8,.25,8,3.75);line(a,2,.25,8,.25)
 for n,y in [(1,.55),(2,1.45),(3,2.95)]:line(a,2,y,8,y,lw=.8);txt(a,8.5,y,f'n={n}')
 xx=np.linspace(2,8,100);a.plot(xx,.55+.23*np.sin(np.pi*(xx-2)/6),'-k');a.plot(xx,1.45+.23*np.sin(2*np.pi*(xx-2)/6),'--k')
diag(37,'box',boxlevels)
n=np.arange(0,7);chart(37,'oscillator',[], 'n','E / ℏω',extra=lambda a:a.scatter(n,n+.5,color='black',s=14))
b=np.linspace(0,4,300);chart(37,'tunnel',[(b,np.exp(-2*b),None)],'κa','T (exponential factor)')
n=np.arange(1,9);chart(37,'hydrogen',[], 'Principal quantum number n','Energy [eV]',extra=lambda a:a.scatter(n,-13.6/n**2,color='black',s=14))
# 38. nuclear physics: fundamental radiation/decay, no weapon-specific details.
diag(38,'nuclide',lambda a:(a.add_patch(Circle((3,2),1.45,fill=False,lw=1)),[(dot(a,3+dx,2+dy,.25,fill)) for dx,dy,fill in [(-.6,.6,True),(0,.7,False),(.6,.5,True),(-.35,0,False),(.4,0,True),(-.5,-.6,True),(.25,-.6,False)]],txt(a,7,2.7,'● Z (protons)'),txt(a,7,1.9,'○ N (neutrons)'),txt(a,7,1.1,'A = Z + N')))
chart(38,'binding',[(np.linspace(0,4,100),np.linspace(0,4,100),None)],'Mass defect [u]','E / 931.494 MeV')
chart(38,'decay',[(t,np.exp(-t),None)],'λt','N/N₀')
chart(38,'half-life',[(t,2**(-t),None)],'t/T½','Remaining fraction',extra=lambda a:(a.axhline(.5,ls=':',color='.3'),a.axvline(1,ls=':',color='.3')))
chart(38,'activity',[(t,np.exp(-t),None)],'λt','A/A₀')
chart(38,'attenuation',[(t,np.exp(-t),None)],'Optical depth μx','I/I₀')
chart(38,'dose',[(t,t,None)],'Absorbed energy [J]','Dose [Gy], 1 kg')
diag(38,'q-value',lambda a:(line(a,1,2.85,4,2.85,lw=1.5),line(a,6,1.2,9,1.2,lw=1.5),arrow(a,5,2.85,5,1.2),txt(a,2.5,3.15,'Initial mass energy'),txt(a,7.5,.85,'Final mass energy'),txt(a,5.55,2,'Q')))
# 39. algorithms
n=np.linspace(1,100,300);chart(39,'growth',[(n,np.ones_like(n),'1'),(n,np.log2(n),'log₂ n'),(n,n,'n'),(n,n*np.log2(n),'n log n')],'Input size n','Relative operations',logy=True,ylim=(.7,1000))
n=np.linspace(1,40,300);chart(39,'bounds',[(n,n*n+3*n+1,'f(n)'),(n,2*n*n,'2n²'),(n,n*n,'n²')],'Input n','Operation count')
n=np.arange(1,14);chart(39,'search',[(n,2**n,'linear on 2ⁿ'),(n,n,'binary')],'log₂ input size','Comparisons',logy=True)
n=np.arange(2,128);chart(39,'sort',[(n,n*(n-1)/2,'quadratic'),(n,n*np.log2(n),'n log n')],'Input n','Comparison scale',logy=True)
def ds(a):
 for i in range(5):box(a,0.8+i*1.15,2.5,1.05,.75,str(i));txt(a,8.1,2.87,'array')
 for i in range(4):
  box(a,1+i*2.15,.85,1.25,.75,str(i))
  if i<3:arrow(a,2.25+i*2.15,1.22,3.15+i*2.15,1.22)
 txt(a,9,1.25,'list')
diag(39,'storage',ds)
def graph(a):
 nodes={'A':(1.3,2),'B':(4,3.3),'C':(4,.7),'D':(7.5,3.3),'E':(7.5,.7)}
 for s,d in [('A','B'),('A','C'),('B','D'),('C','E'),('D','E')]:line(a,*nodes[s],*nodes[d],lw=.75)
 for k,(X,Y) in nodes.items():a.add_patch(Circle((X,Y),.35,facecolor='white',edgecolor='black'));txt(a,X,Y,k)
diag(39,'graph',graph)
n=np.arange(1,8);chart(39,'recurrence',[(n,n*2**n,'n·2ⁿ'),(n,2**n,'2ⁿ')],'log₂ input size','Work scale',logy=True)
diag(39,'dp',lambda a:[(box(a,.6+i*1.55,1.4,1.25,1,str(i)),arrow(a,1.85+i*1.55,1.9,2.15+i*1.55,1.9) if i<5 else None) for i in range(6)])
# 40 discrete math/information
n=np.arange(0,10);chart(40,'powerset',[(n,2**n,None)],'Set size n','Subsets',logy=True)
n=np.arange(3,10);chart(40,'combinatorics',[(n,n*(n-1)*(n-2),'P(n,3)'),(n,np.array([comb(int(i),3) for i in n]),'C(n,3)')],'Population size n','Counts',logy=True)
diag(40,'graph',graph)
diag(40,'boolean',lambda a:(box(a,3,1.05,3.2,1.9,'AND'),arrow(a,.8,2.4,3,2.4),arrow(a,.8,1.55,3,1.55),arrow(a,6.2,2,9,2),txt(a,.55,2.4,'P'),txt(a,.55,1.55,'Q'),txt(a,8,2.35,'P∧Q')))
p=np.linspace(.001,.999,300);chart(40,'entropy',[(p,-p*np.log2(p)-(1-p)*np.log2(1-p),None)],'Bernoulli probability p','Entropy H [bits]')
diag(40,'information',lambda a:(a.add_patch(Circle((4.05,2),1.65,fill=False,edgecolor='black')),a.add_patch(Circle((6,2),1.65,fill=False,edgecolor='black')),txt(a,3.25,2,'H(X|Y)'),txt(a,5.05,2,'I(X;Y)'),txt(a,6.8,2,'H(Y|X)')))
diag(40,'hamming',lambda a:([(box(a,1.7+i*1.25,2.45,1.0,.62,t),box(a,1.7+i*1.25,1.25,1.0,.62,u)) for i,(t,u) in enumerate(zip('101011','111001'))],txt(a,5,.6,'Two positions differ')))
diag(40,'modulo',lambda a:[(dot(a,5+1.35*np.cos(2*np.pi*i/8),2+1.35*np.sin(2*np.pi*i/8),.07),txt(a,5+1.75*np.cos(2*np.pi*i/8),2+1.75*np.sin(2*np.pi*i/8),str(i))) for i in range(8)])
# 41 measurement and uncertainty
x=np.linspace(-4,5,300);chart(41,'precision',[(x,np.exp(-.5*x*x),'centered'),(x,np.exp(-2*(x-1.6)**2),'biased')],'Error [normalized]','Relative density')
n=np.linspace(1,100,300);chart(41,'repeat',[(n,1/np.sqrt(n),None)],'Independent observations n','u(mean)/s')
r=np.linspace(0,2,300);chart(41,'propagation',[(r,np.sqrt(1+r*r),None)],'u₂/u₁','u_c/u₁')
diag(41,'confidence',lambda a:(line(a,1.2,2,8.8,2,lw=.7),line(a,2.6,2,7.4,2,lw=2),line(a,2.6,1.7,2.6,2.3),line(a,7.4,1.7,7.4,2.3),dot(a,5,2,.14),txt(a,2.6,1.15,'lower'),txt(a,5,2.65,'estimate'),txt(a,7.4,1.15,'upper')))
x=np.arange(6);y=1.8*x+1+np.array([.1,-.3,.4,-.14,.3,-.25]);coef=np.polyfit(x,y,1);chart(41,'regression',[(x,coef[0]*x+coef[1],None)],'Input x','Response y',extra=lambda a:a.scatter(x,y,facecolors='white',edgecolors='black',s=14))
diag(41,'factorial',lambda a:(line(a,2,1,8,1,lw=.6),line(a,2,1,2,3.3,lw=.6),[(dot(a,X,Y,.13,False)) for X,Y in [(3,1.5),(7,1.5),(3,3),(7,3)]],txt(a,5,.4,'Factor A low/high'),txt(a,1.25,2.2,'Factor B',rotation=90)))
x=np.linspace(0,5,6);chart(41,'calibration',[(x,1.1*x+.2,None)],'Reference [unit]','Indicated [unit]',extra=lambda a:a.scatter(x,1.1*x+.2,s=13,facecolors='white',edgecolors='black'))
r=np.logspace(-1,2,300);chart(41,'snr',[(r,10*np.log10(r),None)],'Signal/noise power ratio','SNR [dB]',logx=True)
# 42 FEM/CFD
diag(42,'mesh',lambda a:([line(a,1+2*i,0.5,1+2*i,3.5,lw=.6) for i in range(5)],[line(a,1,.5+j,9,.5+j,lw=.6) for j in range(4)],[line(a,1+2*i,.5+j,3+2*i,1.5+j,lw=.6) for i in range(4) for j in range(3)]))
x=np.linspace(0,1,300);chart(42,'shape',[(x,1-x,'N₁'),(x,x,'N₂')],'x/L','Shape function')
diag(42,'bar',lambda a:(line(a,2,2,8,2,lw=5),dot(a,2,2,.17),dot(a,8,2,.17),arrow(a,2,2,1,2),arrow(a,8,2,9,2),txt(a,5,2.6,'E, A'),txt(a,5,1.35,'L'),txt(a,2,2.7,'u₁'),txt(a,8,2.7,'u₂')))
diag(42,'assemble',lambda a:(box(a,1.3,1.3,3.7,1.5,'Element 1'),box(a,5,1.3,3.7,1.5,'Element 2'),dot(a,5,2.05),txt(a,5,.9,'Shared node')))
h=np.logspace(-2,0,300);chart(42,'convergence',[(h,h,'first order'),(h,h*h,'second order')],'Mesh size h','Discretization error',logx=True,logy=True)
diag(42,'volume',lambda a:(box(a,3,1,4,2,'Control volume'),arrow(a,1,2,3,2),arrow(a,7,2,9,2),txt(a,1.8,2.45,'in'),txt(a,8.2,2.45,'out'),arrow(a,5,3.9,5,3),txt(a,5.95,3.55,'boundary flux')))
r=np.linspace(0,1,300);chart(42,'cfl',[(r,r,None)],'Δt / (Δx/u)','Courant number',extra=lambda a:a.axhline(1,ls=':',color='black',lw=.7))
n=np.arange(0,31);chart(42,'residual',[(n,np.exp(-.35*n),None)],'Iteration','Relative residual',logy=True)
# 44 special functions
x=np.linspace(-3,3,300);chart(44,'hyperbolic',[(x,np.sinh(x),'sinh'),(x,np.cosh(x),'cosh'),(x,np.tanh(x),'tanh')],'x','Value',ylim=(-5,5))
x=np.linspace(.1,4,300);from math import gamma,erf
chart(44,'gamma',[(x,np.array([gamma(float(i)) for i in x]),None)],'x','Γ(x)',ylim=(0,7))
x=np.linspace(-3,3,300);chart(44,'erf',[(x,np.array([erf(float(i)) for i in x]),None)],'x','erf(x)')
x=np.linspace(-5,5,300);chart(44,'sinc',[(x,np.sinc(x),None)],'x','sinc(x)')
x=np.linspace(-1,1,300);chart(44,'legendre',[(x,x,'P₁'),(x,(3*x*x-1)/2,'P₂'),(x,(5*x**3-3*x)/2,'P₃')],'x','Pₙ(x)')
x=np.linspace(-1,1,300);chart(44,'chebyshev',[(x,x,'T₁'),(x,2*x*x-1,'T₂'),(x,4*x**3-3*x,'T₃')],'x','Tₙ(x)')
x=np.linspace(-3,3,300);chart(44,'gaussian',[(x,np.exp(-x*x/2)/np.sqrt(2*np.pi),None)],'x','Gaussian density')
x=np.linspace(-2,2,300);chart(44,'logistic',[(x,1/(1+np.exp(-x)),None)],'x','σ(x)')
