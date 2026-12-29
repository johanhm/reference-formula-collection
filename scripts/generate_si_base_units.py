"""Generate original monochrome diagrams explaining the seven SI base units."""
from pathlib import Path
from math import sin, pi
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[1] / "assets" / "chapters" / "02"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 420, 144
BLACK = "#181818"
GREY = "#666666"


class Diagram:
    def __init__(self):
        self.items = [
            '<defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" '
            'orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#181818"/></marker></defs>'
        ]

    def line(self, x1, y1, x2, y2, dashed=False, arrow=False, width=1.5, color=BLACK):
        tail = (' stroke-dasharray="4,3"' if dashed else "") + (' marker-end="url(#arrow)"' if arrow else "")
        self.items.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{width}" fill="none"{tail}/>')

    def rect(self,x,y,w,h,fill="none",stroke=BLACK,rx=0):
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')

    def circle(self,x,y,r,fill="white",stroke=BLACK):
        self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')

    def ellipse(self,x,y,rx,ry,fill="none",stroke=BLACK):
        self.items.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')

    def path(self, data, fill="none", dashed=False, width=1.5):
        d = ' stroke-dasharray="4,3"' if dashed else ""
        self.items.append(f'<path d="{data}" fill="{fill}" stroke="{BLACK}" stroke-width="{width}"{d}/>')

    def text(self,x,y,s,size=13,align="middle",weight="normal",color=BLACK):
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def save(self,name):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Serif, serif">\n' + "\n".join(self.items) + "\n</svg>\n"
        (OUT/f"base-unit-{name}.svg").write_text(svg,encoding="utf-8")


# Second: atomic transition supplies reference frequency; count oscillator periods.
d = Diagram()
d.text(86,15,"Cs-133 hyperfine transition",12)
d.line(25,41,147,41); d.line(25,94,147,94)
d.line(85,89,85,46,arrow=True)
d.text(22,31,"Energy",11,"start"); d.text(103,69,"h Δν",12,"start")
d.line(175,70,402,70,color=GREY,width=.7); d.line(175,113,402,113,arrow=True,width=.9)
d.text(402,128,"time",11,"end")
pts = [(180+i/2,70-28*sin(2*pi*(i/2)/54)) for i in range(433)]
d.path("M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts))
d.line(180,35,180,102,dashed=True,color=GREY,width=.8); d.line(234,35,234,102,dashed=True,color=GREY,width=.8)
d.line(180,32,234,32); d.line(180,28,180,36);d.line(234,28,234,36)
d.text(207,24,"1 period",11)
d.text(207,127,"Count periods of reference frequency",12,"middle")
d.save("second")

# Metre: light pulses travelling measured distance in vacuum.
d=Diagram();d.text(210,14,"Light travel in vacuum",13,weight="bold")
d.rect(16,44,55,36,fill="#eeeeee",rx=3);d.text(43,66,"source",11)
d.rect(349,41,20,42,fill="#eeeeee");d.text(360,35,"detector",11)
d.line(71,62,349,62,arrow=True,width=2)
for x in (100,158,216,274):
    d.path(f"M{x},53 L{x+8},53 L{x+8},71 L{x},71 Z",fill="#dddddd",width=.8)
d.line(72,92,348,92,width=1)
for x in (72,141,210,279,348):
    d.line(x,86,x,99,width=1)
d.text(72,111,"0",12);d.text(348,111,"1 m",12)
d.line(72,124,348,124);d.line(72,120,72,128);d.line(348,120,348,128)
d.text(210,139,"Travel time ≈ 3.33564 ns",12)
d.save("metre")

# Mass: inertial property plus realization (Kibble balance).
d=Diagram();d.text(95,14,"Mass ≠ weight",13,weight="bold")
d.rect(46,45,103,54,fill="#eeeeee",rx=4)
d.text(98,66,"1 kg",17,weight="bold");d.text(98,83,"inertial mass",11)
d.line(98,99,98,130,arrow=True,width=2);d.text(114,122,"mg",13,"start")
d.text(305,14,"Kibble balance (schematic)",12,weight="bold")
d.rect(240,26,125,9,fill="#eeeeee");d.line(302,35,302,49)
d.rect(267,49,70,31,fill="#eeeeee",rx=2);d.text(302,68,"mass",12)
d.rect(246,86,111,12,fill="#eeeeee");d.line(246,80,357,80,width=1)
d.path("M238,106 L238,135 L366,135 L366,106",width=2)
d.line(274,102,274,82,arrow=True);d.line(332,81,332,105,arrow=True)
d.text(214,105,"F",12);d.text(383,101,"mg",12)
d.text(302,127,"mg v = U I",13,weight="bold")
d.save("kilogram")

# Ampere: negative carriers, conventional current and section.
d=Diagram();d.text(210,14,"Charge crossing a section in one second",13,weight="bold")
d.rect(28,48,355,61,fill="#eeeeee",rx=2)
d.line(208,39,208,118,dashed=True,width=2)
d.text(210,30,"section",11)
for x in (57,106,155,255,304,352):
    d.circle(x,78,10)
    d.text(x,82,"−",14,weight="bold")
d.line(360,125,65,125,arrow=True,width=2); d.text(210,141,"electron drift (negative charge)",12)
d.line(65,39,168,39,arrow=True,width=2);d.text(116,34,"conventional I",11)
d.save("ampere")

# Kelvin: motion in dilute classical monatomic gas.
d=Diagram()
for x0,title,length in [(18,"Lower T",13),(228,"Higher T",30)]:
    d.rect(x0,24,174,96,fill="#f7f7f7",rx=2);d.text(x0+87,15,title,13,weight="bold")
    for x,y,dx,dy in [(35,24,1,0),(98,21,-.85,.35),(141,48,-.4,-.9),(46,70,.6,-.8),(109,67,.7,.5)]:
        d.circle(x0+x,24+y,5,fill="#dddddd"); d.line(x0+x,24+y,x0+x+length*dx,24+y+length*dy,arrow=True,width=1.4)
d.text(210,139,"Ideal monatomic gas: mean translational energy = 3kT/2",12)
d.save("kelvin")

# Mole: counting analogy with a dozen and separate identified particles.
d=Diagram(); d.text(101,14,"A dozen = 12 entities",13,weight="bold")
d.rect(26,25,154,103,fill="#f7f7f7",rx=2)
for row in range(3):
    for col in range(4): d.circle(48+36*col,47+30*row,8,fill="#dddddd")
d.text(299,14,"A mole = 6.02214076 × 10²³",13,weight="bold")
d.rect(224,25,174,103,fill="#f7f7f7",rx=2)
for row in range(4):
    for col in range(7):
        x=238+22*col; y=37+19*row;d.circle(x,y,3,fill="#bbbbbb")
d.text(311,121,"… specified entities (not to scale)",10)
d.text(210,141,"Specify what is counted: atoms, molecules, electrons, etc.",11)
d.save("mole")

# Candela: direction and solid angle (schematic).
d=Diagram();d.text(210,14,"Luminous intensity in a stated direction",13,weight="bold")
d.circle(56,76,15,fill="#eeeeee")
d.path("M55,76 L286,27 Q375,76 286,125 Z",fill="#eeeeee")
d.ellipse(286,76,33,49,fill="#ffffff")
d.line(56,76,355,76,arrow=True,width=1.7)
d.text(352,65,"direction",11)
d.line(62,86,280,86,dashed=True,width=.9)
d.text(182,102,"Ω = 1 sr",12)
d.text(286,95,"spherical area",10)
d.text(286,109,"r²",12)
d.text(210,142,"At 540 THz: 1 cd ↔ radiant intensity 1/683 W/sr",12)
d.save("candela")

# Explicit acyclic dependency map (each arrow means "and fixed constant").
d=Diagram()
nodes = [
    (22,7,100,26,"ΔνCs → s"),
    (150,7,114,26,"c + s → m"),
    (290,7,109,26,"h + m,s → kg"),
    (22,61,100,26,"e + s → A"),
    (155,61,110,26,"k + kg,m,s → K"),
    (290,61,109,26,"Kcd + W → cd"),
    (22,115,100,24,"NA → mol"),
]
for x,y,w,h,label in nodes:
    d.rect(x,y,w,h,fill="#eeeeee",rx=2); d.text(x+w/2,y+h/2+4,label,12,weight="bold")
d.line(122,20,148,20,arrow=True);d.line(264,20,288,20,arrow=True)
d.line(72,33,72,59,arrow=True)
d.line(344,33,344,59,arrow=True)
d.line(291,28,261,60,arrow=True)
d.text(272,112,"W = kg·m²·s⁻³",12)
d.text(272,129,"mol independent count scale",11)
d.save("dependency")
