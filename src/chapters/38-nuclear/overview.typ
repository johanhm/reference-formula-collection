#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/38/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MODERN PHYSICS","Nuclear Physics & Radiation","38","Nuclides · decay statistics · radiation quantities")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("01", "Nuclear composition", [$ A=Z+N $], [Nuclide notation $(A,Z,X)$: proton count $Z$, neutron count $N$, mass number $A$. Isotopes share $Z$ but differ in $N$.], "nuclide", [Protons and neutrons in an illustrative nucleus]),
 fcard("02", "Mass defect and binding", [$ E_b=Delta m c^2 $], [For nuclear masses, $Delta m=Z m_p+N m_n-m_"nuc"$. Mass number is not measured mass. $1"u" c^2 approx 931.494 "MeV"$.], "binding", [Mass–energy equivalence (energy scale normalized)]),
 fcard("03", "Radioactive decay law", [$ N(t)=N_0 e^(-lambda t) $], [Fixed decay constant $lambda$ [s⁻¹] for a single radionuclide, no production. Formula is expectation for a population.], "decay", [Expected surviving unstable nuclei]),
 fcard("04", "Half-life", [$ T_(1/2)=ln(2)/lambda $], [Each half-life leaves one half of the expected original population; $N/N_0=2^(-t/T_(1/2))$.], "half-life", [One half remains at one half-life]),
 fcard("05", "Activity", [$ A_"act"=lambda N $], [Activity is expected number of decays per unit time; SI unit becquerel (Bq = s⁻¹). Distinguish activity from absorbed dose.], "activity", [Activity falls with surviving population]),
 fcard("06", "Radiation attenuation", [$ I=I_0 e^(-mu x) $], [Narrow-beam uncollided photon intensity in homogeneous material, linear attenuation coefficient $mu$ [m⁻¹]. Energy and material dependent.], "attenuation", [Uncollided intensity versus optical depth]),
 fcard("07", "Absorbed and equivalent dose", [$ D=epsilon/m, quad H_T=sum_R w_R D_(T,R) $], [Absorbed energy $epsilon$ [J] per mass [kg] gives gray (Gy). Equivalent dose uses radiation weighting and is expressed in sieverts (Sv).], "dose", [Absorbed dose for a specified 1 kg mass]),
 fcard("08", "Reaction energy balance", [$ Q=(sum m_i-sum m_f)c^2 $], [Mass-energy difference for specified initial and final states. $Q>0$ exoergic; $Q<0$ endoergic. Energy and momentum remain conserved.], "q-value", [Schematic positive reaction energy difference]),
)
#page-footer([See chapter conditions and reference index; plotted examples are explanatory, not engineering design data.])
