#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Plane & Solid Geometry","05B","Measures · analytic geometry · conic sections")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/05/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("05.09","Plane areas",[$ K_"triangle"=sqrt(s(s-a)(s-b)(s-c)) $],
[Heron's formula with semiperimeter $s=(a+b+c)/2$; positive sides satisfy triangle inequalities.],
[#table(columns:(1.5fr,1.5fr,1.5fr),inset:.8mm,stroke:.35pt,
[Shape],[Area],[Perimeter],
[Rectangle],[$a b$],[$2(a+b)$],
[Parallelogram],[$b h$],[$2(a+b)$],
[Trapezoid],[$(a+b)h/2$],[sum of sides],
[Regular $n$-gon],[$n l^2/(4 tan(pi/n))$],[$n l$])]),
g("05.10","Circle and sector",[$ A=pi r^2, quad C=2pi r $],
[Sector area $A_s=r^2 theta/2$; arc length $s=r theta$; chord length $2r sin(theta/2)$ for $0<=theta<=2pi$.],"sector",[Sector $theta=60°$; radius marked.]),
c("05.11","Solid volumes and surface areas",[$ V_"sphere"=4pi r^3/3 $],
[Right circular cylinder and cone; cone slant length $l=sqrt(r^2+h^2)$. Surface area includes bases.],
[#table(columns:(1.2fr,1.8fr,1.8fr),inset:.8mm,stroke:.35pt,
[Solid],[Volume],[Area],[Cuboid],[$a b c$],[$2(a b+b c+c a)$],
[Sphere],[$4pi r^3/3$],[$4pi r^2$],
[Cylinder],[$pi r^2 h$],[$2pi r(h+r)$],
[Cone],[$pi r^2 h/3$],[$pi r(r+l)$])]),
c("05.12","Cartesian distance and lines",[$ d=sqrt((x_2-x_1)^2+(y_2-y_1)^2) $],
[Euclidean plane. A nondegenerate line satisfies $a x+b y+c=0$, $(a,b)!=(0,0)$.],
[Distance from $(x_0,y_0)$ to line: $abs(a x_0+b y_0+c)/sqrt(a^2+b^2)$.\
Midpoint: $((x_1+x_2)/2,(y_1+y_2)/2)$.\
Parallel lines have proportional normal vectors $(a,b)$. Perpendicular normals have zero dot product.]),
g("05.13","Ellipse",[$ x^2/a^2+y^2/b^2=1 $],
[$a>=b>0$. Foci $(plus.minus c,0)$, $c=sqrt(a^2-b^2)$. Eccentricity $c/a<1$; area $pi a b$.],"ellipse",[Ellipse $a=2$, $b=1$.]),
g("05.14","Parabola",[$ y^2=4p x quad (p>0) $],
[Focus $(p,0)$, directrix $x=-p$; every point has equal distance from focus and directrix.],"parabola",[Parabola $p=1/2$.]),
g("05.15","Hyperbola",[$ x^2/a^2-y^2/b^2=1 $],
[$a,b>0$. Foci $(plus.minus sqrt(a^2+b^2),0)$. Asymptotes $y=plus.minus (b/a)x$.],"hyperbola",[Hyperbola $a=1$, $b=0.7$.]),
c("05.16","Coordinate transformation",[$ vec(x',y')=mat(cos theta,-sin theta;sin theta,cos theta) vec(x,y) $],
[Active counterclockwise rotation of a point in a fixed orthonormal basis; inverse rotation uses $-theta$.],
[Polar: $x=r cos theta$, $y=r sin theta$, $r=sqrt(x^2+y^2)$.\
Cylindrical: $(r cos theta,r sin theta,z)$.\
Spherical: $(r sin phi cos theta,r sin phi sin theta,r cos phi)$, azimuth $theta$, inclination $phi$ from +z.])
)
#page-footer([Euclidean geometry. All lengths use the same unit: areas scale as length² and volumes as length³.])
