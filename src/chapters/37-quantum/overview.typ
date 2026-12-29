#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/37/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MODERN PHYSICS","Quantum & Atomic Physics","37","States · operators · quantization · probability")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("01", "Photon energy", [$ E=h f= h c/lambda $], [Vacuum electromagnetic photon; $h$ Planck constant, frequency $f$ [Hz], wavelength $lambda$ [m]. Optical energies often given in eV.], "photon", [Energy proportional to photon frequency]),
 fcard("02", "Matter-wave wavelength", [$ lambda=h/p $], [de Broglie relation for momentum magnitude $p$. Nonrelativistically $p=m v$ for a massive particle; use relativistic momentum where needed.], "debroglie", [Wavelength decreases as momentum increases]),
 fcard("03", "Wavefunction & Born rule", [$ P(a<=x<=b)=integral_a^b abs(psi(x))^2 dif x $], [Normalized state: $integral abs(psi(x))^2 dif x=1$ over its domain. $abs(psi)^2$ is probability density, not probability at a single point.], "density", [Infinite-well probability densities, n=1 and 2]),
 fcard("04", "Uncertainty principle", [$ Delta x Delta p>=ℏ/2 $], [Standard deviations of position and momentum in the same quantum state. General relation: $Delta A Delta B>=abs(⟨[hat(A),hat(B)]⟩)/2$.], "uncertainty", [Minimum momentum spread versus position spread]),
 fcard("05", "Schrödinger & infinite well", [$ E_n=n^2 pi^2 ℏ^2/(2m L^2) $], [Stationary 1D nonrelativistic equation $-ℏ^2 psi''/(2m)+V psi=E psi$. Infinite well $0<x<L$, $psi(0)=psi(L)=0$, n≥1.], "box", [Infinite well states; levels scaled as n²]),
 fcard("06", "Quantum harmonic oscillator", [$ E_n=ℏ omega(n+1/2) $], [Potential $V(x)=m omega^2 x^2/2$ with $omega>0$. $n=0,1,2,...$; nonzero ground-state energy.], "oscillator", [Evenly spaced oscillator energy levels]),
 fcard("07", "Tunnelling factor", [$ kappa=sqrt(2m(V_0-E))/ℏ, quad T prop e^(-2 kappa a) $], [Approximate thick rectangular barrier for $E<V_0$ ($kappa a$ large). Exact transmission has an additional prefactor; exponent shows the trend.], "tunnel", [Exponential factor versus barrier thickness]),
 fcard("08", "Hydrogen energy levels", [$ E_n approx -13.6 "eV"/n^2 $], [Nonrelativistic hydrogenic electron states; neglects fine structure and reduced-mass corrections. Spectral transition $h f=abs(E_i-E_f)$.], "hydrogen", [Hydrogen bound levels converge toward ionization]),
)
#page-footer([See chapter conditions and reference index; plotted examples are explanatory, not engineering design data.])
