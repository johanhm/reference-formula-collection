#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/21/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Geometrical & wave optics", "21", "Ray imaging · diffraction · polarization")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Snell's law",[$ n_1 sin(theta_1)=n_2 sin(theta_2), quad n=c/v $],[Isotropic transparent media; angles to interface normal; n refractive index. Frequency conserved across boundary.],"optics-01",[Ray bends toward normal when index increases.]),
 mc("02","Total internal reflection",[$ theta_c=arcsin(n_2/n_1) $],[Requires $n_1>n_2$. For incidence angle beyond $theta_c$, ideal lossless interface has no propagating transmitted ray; evanescent field exists.],"optics-02",[Incidence beyond critical angle returns energy to high-index side.]),
 mc("03","Thin lens image",[$ 1/f=1/s+1/s', quad m=-s'/s $],[Paraxial thin-lens model; real object and image distances taken positive; converging f positive. Distances m, magnification dimensionless.],"optics-03",[Converging lens forms inverted real image.]),
 mc("04","Spherical mirror",[$ f=R/2, quad 1/f=1/s+1/s' $],[Paraxial approximation; concave mirror R,f positive in real-is-positive convention. Convex mirror f negative. Aberrations neglected.],"optics-04",[Paraxial parallel rays reflect toward focal point.]),
 mc("05","Single-slit diffraction",[$ I/I_0=((sin beta)/beta)^2, quad beta=pi a sin(theta)/lambda $],[Fraunhofer scalar diffraction; uniform slit width a; monochromatic plane illumination. At beta=0 use continuous limit 1.],"optics-05",[Central maximum and subsidiary lobes.]),
 mc("06","Diffraction grating",[$ d sin(theta_m)=m lambda $],[Normal incidence; identical periodic slits of spacing d; m integer diffraction order; require $abs(m lambda)<=d$.],"optics-06",[Principal diffracted orders emerge at discrete angles.]),
 mc("07","Linear polarization",[$ I=I_0 cos^2(theta) $],[Malus's law; ideal linear polarizer with axis angle theta to incident linear polarization. Unpolarized light transmits half through first ideal polarizer.],"optics-07",[Intensity extinguishes at crossed axes.]),
 mc("08","Rayleigh resolution",[$ theta_min approx 1.22 lambda/D $],[Diffraction-limited circular aperture D m; incoherent point sources; angular separation radians. Small angle, aberrations negligible.],"optics-08",[Larger aperture improves angular resolution.]),
)
#page-footer([Paraxial and far-field approximations have finite domains; use full wave or ray models when required.])
