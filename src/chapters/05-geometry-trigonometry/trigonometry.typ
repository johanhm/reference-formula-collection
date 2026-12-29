#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Geometry & Trigonometry","05A","Triangles · periodic functions · inverse functions")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,plot,caption) = card(n,t,f,d,image("../../../assets/chapters/05/"+plot+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
g("05.01","Right triangle",[$ sin theta=b/c, quad cos theta=a/c, quad tan theta=b/a $],
[Angle $theta$ at base; opposite $b$, adjacent $a$, hypotenuse $c$. Pythagoras: $a^2+b^2=c^2$.],"right_triangle",[Lengths 3, 4, 5; $theta=arctan(3/4)$.]),
g("05.02","Unit circle and radians",[$ (x,y)=(cos theta,sin theta), quad s=r theta $],
[$theta$ in radians; positive counterclockwise. Degree conversion $theta_"rad"=theta_"deg" pi/180$.],"unit_circle",[Unit circle and $theta=pi/3$.]),
g("05.03","Sine and cosine",[$ y=A sin(omega t+phi)+c $],
[$A$ amplitude magnitude, angular frequency $omega=2pi f$, period $2pi/abs(omega)$ if $omega!=0$.],"sincos",[Solid sine; dashed cosine; radians.]),
g("05.04","Tangent and inverse functions",[$ tan theta=(sin theta)/(cos theta) $],
[$tan$ undefined where $cos theta=0$; period $pi$. Principal $arctan$ range $(-pi/2,pi/2)$.],"tan",[Solid tangent on principal interval; vertical asymptotes.]),
c("05.05","Principal inverse ranges",[$ sin^(-1) (sin theta)=theta $],
[Only on the selected principal interval. Arc functions denote inverse functions, not reciprocal trigonometric ratios.],
[$arcsin x in [-pi/2,pi/2]$, $abs(x)<=1$.\
$arccos x in [0,pi]$, $abs(x)<=1$.\
$arctan x in (-pi/2,pi/2)$, $x in RR$.\
$"atan2"(y,x)$ uses both signs to select a quadrant, conventionally $(-pi,pi]$, undefined at $(0,0)$.]),
c("05.06","Trigonometric identities",[$ sin^2 theta+cos^2 theta=1 $],
[Identities hold wherever all expressions are defined. $sec theta=1/(cos theta)$, $csc theta=1/(sin theta)$.],
[$1+tan^2 theta=sec^2 theta$.\
$sin(a plus.minus b)=sin a cos b plus.minus cos a sin b$\
$cos(a plus.minus b)=cos a cos b minus.plus sin a sin b$\
$sin 2a=2 sin a cos a$; $cos 2a=1-2sin^2 a$.]),
c("05.07","Half-angle and products",[$ sin^2 (a/2)=(1-cos a)/2 $],
[Use half-angle signs consistent with the angle's quadrant. Product-to-sum identities simplify vibration and signal calculations.],
[$cos^2(a/2)=(1+cos a)/2$.\
$2 sin a cos b=sin(a+b)+sin(a-b)$\
$2 cos a cos b=cos(a+b)+cos(a-b)$\
$2 sin a sin b=cos(a-b)-cos(a+b)$\
For small $theta$ in radians only: $sin theta approx theta$, $cos theta approx 1-theta^2/2$.]),
g("05.08","Oblique triangle",[$ c^2=a^2+b^2-2a b cos gamma $],
[Sine rule: $a/(sin alpha)=b/(sin beta)=c/(sin gamma)$. Area $K=(a b sin gamma)/2$.],"triangle",[Opposite sides/angles paired; $alpha+beta+gamma=pi$.])
)
#page-footer([Angles in radians unless explicitly stated. See chapter 44 for supplementary identities.])
