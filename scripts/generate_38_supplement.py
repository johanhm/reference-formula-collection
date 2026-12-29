#!/usr/bin/env python3
"""Generate authored mechanics reference pages and reproducible monochrome SVGs."""
from pathlib import Path
import math, json, html
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"/"manifests"/"38-supplement.json"
chapters=[]
def svg_begin():
    return ['<svg xmlns="http://www.w3.org/2000/svg" width="360" height="135" viewBox="0 0 360 135"><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto-start-reverse"><path d="M0 0L6 3L0 6Z" fill="#222"/></marker></defs><rect width="360" height="135" fill="white"/>']
def line(a,x1,y1,x2,y2,arrow=False,dash=False,w=1.5):
    a.append(f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}" fill="none" stroke="#222" stroke-width="{w}"'+(' marker-end="url(#arrow)"' if arrow else '')+(' stroke-dasharray="5 4"' if dash else '')+'/>')
def txt(a,x,y,s,anchor="middle",size=11):
    a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="#111">{html.escape(s)}</text>')
def rect(a,x,y,w,h,fill="white"):
    a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#222" stroke-width="1.5"/>')
def circ(a,x,y,r,fill="white"):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#222" stroke-width="1.5"/>')
def poly(a,pts,fill="none",dash=False,w=1.6):
    a.append('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'" fill="'+fill+'" stroke="#222" stroke-width="'+str(w)+'"'+(' stroke-dasharray="5 4"' if dash else '')+'/>')
def plot(xlabel,ylabel,xlim,ylim,curves):
    a=svg_begin(); X=lambda x:47+275*(x-xlim[0])/(xlim[1]-xlim[0]); Y=lambda y:103-82*(y-ylim[0])/(ylim[1]-ylim[0]); 
    # axes with end ticks, calibrated endpoints
    line(a,47,103,333,103,True);line(a,47,103,47,11,True)
    txt(a,350,132,xlabel,anchor="end",size=10);txt(a,16,14,ylabel,anchor="start",size=10)
    for k in range(3):
        x=xlim[0]+(xlim[1]-xlim[0])*k/2; y=ylim[0]+(ylim[1]-ylim[0])*k/2
        line(a,X(x),103,X(x),108);txt(a,X(x),121,f'{x:g}',size=9)
        line(a,42,Y(y),47,Y(y));txt(a,38,Y(y)+3,f'{y:g}',anchor="end",size=9)
    for j,(fn,label) in enumerate(curves):
        pts=[]
        for k in range(151):
            x=xlim[0]+(xlim[1]-xlim[0])*k/150
            y=fn(x)
            if math.isfinite(y) and ylim[0]<=y<=ylim[1]:pts.append((X(x),Y(y)))
            elif pts:poly(a,pts,dash=bool(j%2));pts=[]
        if pts:poly(a,pts,dash=bool(j%2))
        if label:txt(a,317,15+j*11,label,anchor="end",size=9)
    return a
def sketch(items):
    a=svg_begin()
    for item in items:
        kind,*args=item
        if kind=="l":line(a,*args)
        if kind=="t":txt(a,*args)
        if kind=="r":rect(a,*args)
        if kind=="c":circ(a,*args)
        if kind=="p":poly(a,*args)
    return a

panels=[]
def P(n,title,formula,facts,vis,caption,term,symbol,definition):
    panels.append((n,title,formula,facts,vis,caption,term,symbol,definition))
S=sketch; G=plot
P("09","Nuclide notation and alpha decay",r'attach(X,tl:A,bl:Z) -> attach(Y,tl:A-4,bl:Z-2)+attach("He",tl:4,bl:2)',r"Helium nucleus: two protons, two neutrons. Nuclear mass number and electric charge conserved; kinetic energies share the energy release.",S([("c",75,66,34,"#eee"),("t",75,69,"parent"),("l",114,66,153,66),("l",153,66,187,86,True),("c",219,95,29,"#eee"),("t",219,98,"daughter"),("l",153,66,288,42,True),("c",304,32,12,"#ddd"),("t",304,17,"α")]),"A daughter and an emitted alpha particle.","Alpha decay","α","Emission of a helium-4 nucleus, reducing parent mass number by four and atomic number by two.")
P("10","Beta-minus and beta-plus",r"n -> p+e^-+ overline(nu)_e, quad p -> n+e^++nu_e",r"Weak decay in an energetically allowed nucleus: mass number unchanged, Z changes by +1 or −1. Charge and lepton number conserved.",S([("c",43,35,18,"#eee"),("t",43,39,"n"),("l",65,35,144,35,True),("c",165,35,18,"#eee"),("t",165,39,"p"),("l",184,35,258,16,True),("l",184,35,258,54,True),("t",279,18,"e⁻"),("t",279,58,"ν̄ₑ"),("c",43,101,18,"#eee"),("t",43,105,"p"),("l",65,101,144,101,True),("c",165,101,18,"#eee"),("t",165,105,"n"),("l",184,101,258,82,True),("l",184,101,258,120,True),("t",279,87,"e⁺"),("t",279,124,"νₑ")]),"Elementary beta transitions in nuclei (schematic).","Beta decay","β⁻, β⁺","Weak transition involving neutron–proton conversion and emission of an electron or positron and associated neutrino.")
P("11","Gamma de-excitation",r"X^* -> X+gamma, quad E_gamma approx E_i-E_f",r"Photon emission between nuclear energy levels; $A,Z$ unchanged. Neglecting small recoil, photon energy equals the level spacing.",S([("l",40,28,155,28),("l",40,104,155,104),("l",99,31,99,102,True),("t",38,22,"Eᵢ"),("t",38,121,"E_f"),("p",[(156+i*2,56+8*math.sin(i*math.pi/6)) for i in range(75)],"none"),("t",251,38,"γ photon")]),"Discrete nuclear levels and emitted photon.","Gamma transition","γ","Emission of a photon when a nucleus changes to a lower energy state.")
P("12","Radiation energy spectra",r"E_gamma=h f, quad 0<=E_beta<=E_(m a x)",r"Alpha and gamma emissions often show discrete energies; beta has a continuous energy distribution because energy is shared with a neutrino and recoil.",S([("l",43,105,334,105,True),("l",43,105,43,12,True),("p",[(43+220*x/100,105-65*16*(x/100)**2*(1-x/100)**2) for x in range(101)],"none"),("l",132,105,132,22,False,False,2),("l",280,105,280,32,False,True,2),("t",128,17,"γ line"),("t",284,25,"α line"),("t",193,73,"β continuum"),("t",340,124,"E"),("t",53,10,"counts")]),"Qualitative spectra only; energies and yields not comparable.","Emission spectrum","E","Distribution of emitted radiation energies; discrete lines or continuous spectra depending on process.")
P("13","Decay chain and equilibrium",r"X -> Y -> Z, quad A_X approx A_Y",r"If daughter half-life is much shorter than parent's, after the initial transient their expected activities can approach equality (secular equilibrium, no losses).",G("normalized time","activity",(0,8),(0,1.1),[(lambda x:math.exp(-.03*x),"parent"),(lambda x:(math.exp(-.03*x)-math.exp(-x))/.97,"daughter")]),"Illustrative buildup and approximate activity equilibrium.","Secular equilibrium","A_X≈A_Y","Approximate equality of parent and daughter activities when parent lifetime greatly exceeds daughter lifetime and daughter is retained.")
P("14","Interaction with matter",r'gamma+"matter" -> "ionization / excitation"',r"Charged particles transfer energy through collisions; photons can interact through photoelectric absorption, Compton scattering or pair production. Modes depend on energy and material.",S([("l",12,40,120,40,True),("c",132,40,9,"#ddd"),("l",143,38,235,15,True),("t",245,14,"electron"),("l",141,43,237,73,True,True),("t",262,75,"scattered γ"),("t",62,29,"incident γ"),("l",12,110,91,110,True),("c",104,110,7,"#ddd"),("l",112,110,165,92,True),("l",112,110,165,126,True),("t",230,111,"charged tracks")]),"Illustrative scattering and charged-particle tracks.","Ionization","—","Removal of electrons from atoms or molecules, leaving electrically charged species.")
P("15","Radiation detection principles",r"N_(c o u n t) in NN, quad R_(c o u n t)=N_(c o u n t)/(Delta t)",r"Radiation interactions yield ionization or scintillation signals. Counting rate is instrument-dependent, not automatically source activity or dose.",S([("l",20,64,78,64,True),("t",47,50,"radiation"),("r",81,32,78,68,"#ddd"),("t",120,58,"active"),("t",120,73,"medium"),("l",159,66,199,66,True),("r",201,45,68,42,"#eee"),("t",235,63,"signal"),("t",235,75,"readout"),("l",269,66,321,66,True),("t",320,52,"counts"),("p",[(284,96),(295,96),(295,84),(301,84),(301,96),(314,96),(314,84),(320,84),(320,96),(333,96)],"none")]),"Conceptual signal path; no detector configuration data.","Count rate","R_count","Detected events per time interval; influenced by the measurement system and background.")
P("16","Natural radiation and dose",r'A_"act" ["Bq"], quad D ["Gy"], quad H ["Sv"]',r"Cosmic radiation, terrestrial radionuclides, radon and internal natural radionuclides contribute to background. Activity, absorbed energy per mass and equivalent dose are distinct.",S([("r",35,28,105,36,"#eee"),("t",88,50,"Cosmic"),("r",220,28,105,36,"#eee"),("t",272,50,"Radon"),("r",35,93,105,36,"#eee"),("t",88,115,"Terrestrial"),("r",220,93,105,36,"#eee"),("t",272,115,"Internal"),("c",180,78,22,"#ddd"),("t",180,82,"dose"),("l",140,55,157,69,True),("l",220,55,202,69,True),("l",140,98,157,87,True),("l",220,98,202,87,True)]),"Natural background categories; magnitudes vary by place.","Natural background radiation","—","Ionizing radiation from natural cosmic, terrestrial, atmospheric and internal sources.")
folder=ROOT/"src/chapters/38-nuclear"
figs=ROOT/"assets/chapters/38"
lines=['#import "../../style/page.typ": page-header, page-footer, card',
'#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/38/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)',
'#page-header("MODERN PHYSICS","Nuclear Transformations & Radiation","38","Decay modes · spectra · interactions · detection")',
'#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,']
terms=[]
for n,title,formula,facts,vis,caption,term,symbol,definition in panels:
    key="supplement-"+n
    (figs/(key+".svg")).write_text("\n".join(vis+["</svg>"]),encoding="utf-8")
    lines+=[f' fcard("{n}", "{title}", [$ {formula} $], [{facts}], "{key}", [{caption}]),']
    terms.append(dict(term=term,symbol=symbol,definition=definition,ref=f"38/supplement/{n}"))
lines+=[')','#page-footer([Conceptual diagrams are not measurement calibration, safety or design guidance; actual nuclear data vary by nuclide.])']
p=folder/"supplement.typ"
if __import__("os").environ.get("FORMULA_WRITE_SOURCES")=="1": p.write_text("\n".join(lines)+"\n",encoding="utf-8")
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps([dict(number=38,pages=[str(p.relative_to(ROOT))],terms=terms,sources=["https://openstax.org/books/university-physics-volume-3/pages/10-3-radioactive-decay","https://openstax.org/books/university-physics-volume-3/pages/10-summary","https://www.epa.gov/radiation/radiation-basics","https://www.epa.gov/radiation/radiation-terms-and-units","https://openstax.org/books/college-physics-2e/pages/31-section-summary"])],ensure_ascii=False,indent=2)+"\n")

