#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/36/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MODERN PHYSICS","Special & General Relativity","36","Inertial frames · spacetime · gravity")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("01", "Lorentz factor", [$ beta=v/c, quad gamma=1/sqrt(1-beta^2) $], [Special relativity assumes invariant vacuum light speed $c$ and equivalent inertial laws. Massive particles require $abs(v)<c$; low speed gives $gamma approx 1$.], "lorentz", [Lorentz factor versus speed fraction]),
 fcard("02", "Time dilation", [$ Delta t=gamma Delta tau $], [Proper time $Delta tau$ is measured by one clock at both events. $Delta t$ is the interval in a frame where that clock moves inertially.], "time", [Moving-clock coordinate interval over proper interval]),
 fcard("03", "Length contraction", [$ L=L_0/gamma $], [Length measured simultaneously in the observer frame; contraction only along the relative motion. $L_0$ is rest length.], "length", [Contracted/rest length versus relative speed]),
 fcard("04", "Velocity addition", [$ u=(u'+v)/(1+u' v/c^2) $], [Collinear velocities, signs along common axis. At low speeds approaches ordinary sum. The composition of subluminal velocities remains subluminal.], "velocity", [Example: frame moving at 0.6c]),
 fcard("05", "Lorentz transformation", [$ x'=gamma(x-v t), quad t'=gamma(t-v x/c^2) $], [For aligned frames, origins coincide at t=0. Invariant interval: $s^2=c^2 Delta t^2-Delta x^2-Delta y^2-Delta z^2$.], "spacetime", [Spacetime diagram: light cone and timelike worldline]),
 fcard("06", "Relativistic energy", [$ E^2=(p c)^2+(m c^2)^2 $], [Rest mass $m$, momentum $p=gamma m v$, total $E=gamma m c^2$, kinetic $K=E-m c^2$. For photons $E=p c$.], "energy", [Energy versus momentum for nonzero rest mass]),
 fcard("07", "Relativistic Doppler shift", [$ f_"obs"/f_"emit"=sqrt((1-beta)/(1+beta)) $], [Longitudinal recession in vacuum, $beta=v/c>0$; approach reverses sign. Distinguish from the classical sound Doppler effect.], "doppler", [Observed frequency decreases for recession]),
 fcard("08", "Gravitational time dilation", [$ (d tau)/(d t)=sqrt(1-r_s/r), quad r_s=2 G M/c^2 $], [Stationary clock in exterior Schwarzschild spacetime; $r>r_s$, spherical nonrotating source. $t$ is far-field coordinate time.], "gravity", [Stationary clock rate outside spherical mass]),
)
#page-footer([See chapter conditions and reference index; plotted examples are explanatory, not engineering design data.])
