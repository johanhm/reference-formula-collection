#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/19/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Fracture, fatigue & creep", "19", "Yield loci · crack growth · lifetime models")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Tresca yield criterion",[$ sigma_e=max(abs(sigma_1-sigma_2),abs(sigma_2-sigma_3),abs(sigma_3-sigma_1)) $],[Ductile isotropic yield when $sigma_e=sigma_y$. Equivalent to maximum shear reaching $sigma_y/2$. Principal stresses in Pa.],"fatigue-fracture-01",[Tresca hexagon in plane principal-stress space.]),
 mc("02","Elastic energy release",[$ G_c=K_(I c)^2/E', quad E'=E/(1-nu^2) $],[Mode-I isotropic LEFM, plane strain; plane stress $E'=E$. G [J/m²]. Fracture if energy release rate reaches resistance.],"fatigue-fracture-02",[Energy release grows quadratically with intensity.]),
 mc("03","Stress concentration",[$ K_t=sigma_p/sigma_n $],[Elastic geometric amplification, dimensionless. Infinite plate with circular hole under uniaxial tension: $K_t=3$. Not fracture K.],"fatigue-fracture-03",[Highest tensile stress occurs at hole's transverse edges.]),
 mc("04","Fatigue S–N relation",[$ sigma_a=sigma_f' (2N_f)^b $],[Basquin high-cycle stress-life fit; $b<0$, cycles $N_f$, fully reversed elastic cycling. Material data required; mean stress affects life.],"fatigue-fracture-04",[Stress amplitude falls with allowable cycles.]),
 mc("05","Mean-stress correction",[$ sigma_a/S_e+sigma_m/S_u<=1 $],[Linear Goodman model for tensile mean stress; $S_e$ endurance strength, $S_u$ ultimate tensile strength. Use design safety factor where appropriate.],"fatigue-fracture-05",[Nominal admissible region below line.]),
 mc("06","Miner cumulative damage",[$ D=sum_i n_i/N_i, quad D approx 1 $],[Linear cumulative fatigue model; n applied cycles at level i, N constant-amplitude life at same conditions. No load-sequence effects.],"fatigue-fracture-06",[Damage increments by life fraction.]),
 mc("07","Creep deformation",[$ dot(epsilon)_c=A sigma^n exp(-Q/(R T)) $],[Norton–Arrhenius steady creep model; T absolute K; Q activation energy J/mol; empirical A,n. Dominant mechanism and regime must be known.],"fatigue-fracture-07",[Primary, secondary and tertiary creep stages.]),
 mc("08","Fracture modes",[$ K_I, quad K_(I I), quad K_(I I I) $],[Mode I opening, II in-plane sliding, III out-of-plane tearing. Mixed-mode criteria require calibrated fracture envelope; toughness not universal.],"fatigue-fracture-08",[I opens; II slides; III tears out of plane.]),
)
#page-footer([Empirical laws are conditional: use measured material data and applicable engineering standards.])
