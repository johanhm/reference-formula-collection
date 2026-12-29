#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/18/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Mechanics of materials", "18", "Stress · strain · torsion · bending")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Axial stress & strain",[$ sigma=N/A, quad epsilon=Delta L/L_0 $],[Average engineering normal stress [Pa]; strain dimensionless. Tension positive; centered uniform axial load; local stress can differ.],"stress-strain-01",[Axial tension of uniform prismatic bar.]),
 mc("02","Hooke's law & axial elongation",[$ sigma=E epsilon, quad Delta L=N L/(E A) $],[Linear elastic, uniaxial, small strain, constant section. $E$ Young's modulus [Pa]; variable section use $integral N/(E A) dif x$.],"stress-strain-02",[Linear steel example before yielding.]),
 mc("03","Shear stress & strain",[$ tau=V/A, quad tau=G gamma $],[First formula is average direct shear, not generally local beam shear. $G$ shear modulus [Pa]; $gamma$ engineering shear strain [rad].],"stress-strain-03",[Opposed shear forces distort a rectangular element.]),
 mc("04","Thermal expansion & restraint",[$ epsilon_T=alpha_T Delta T, quad sigma=-E alpha_T Delta T $],[Free expansion $Delta L=alpha_T L Delta T$. Stress formula valid if fully restrained, uniaxial, linear elastic, uniform temperature.],"stress-strain-04",[Fully restrained heating generates compression.]),
 mc("05","Torsion of round shafts",[$ tau=T r/J, quad phi=T L/(G J) $],[Linear elastic circular shaft; $J=pi R^4/2$ solid, $pi(R_o^4-R_i^4)/2$ hollow. T torque N·m; $phi$ radians.],"stress-strain-05",[Shear increases linearly with radius.]),
 mc("06","Pure bending stress",[$ sigma_x=-M y/I, quad kappa=M/(E I) $],[Euler–Bernoulli beam, homogeneous linear elastic, plane sections remain plane. $y$ upward from neutral axis, sagging M positive.],"stress-strain-06",[Linear stress through depth; neutral axis at zero.]),
 mc("07","Transverse shear in beams",[$ tau=V Q/(I b) $],[$Q$ first area moment above level [m³]; $b$ width at that level [m]. Rectangular max $tau_max=3V/(2A)$. Slender elastic beams.],"stress-strain-07",[Parabolic distribution, zero on free surfaces.]),
 mc("08","Thin-walled pressure vessel",[$ sigma_h=p r/t, quad sigma_a=p r/(2t) $],[Closed cylindrical shell, gauge pressure $p$ [Pa]; mean radius r, wall t; membrane approximation $t/r << 1$. Away from end effects.],"stress-strain-08",[Hoop stress is twice axial stress.]),
)
#page-footer([Small-strain linear elasticity assumed where stated. Check local concentrations, load combinations and boundary conditions.])
