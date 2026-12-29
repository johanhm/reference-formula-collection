#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("FUNDAMENTAL FIELDS & UNIVERSE", "Black Holes & Hawking Radiation", "44A", "Horizon · temperature · evaporation · entropy · curvature")
#sheet(
  wide-card("44A-01", "Structure and evaporation over time", rows: 2,
    [$ T_H = (ℏ c^3)/(8 pi G M k_B), quad P = (ℏ c^6)/(15360 pi G^2 M^2), quad t_"ev" = (5120 pi G^2 M^3)/(ℏ c^4) $],
    [Quantum fields near a horizon make the hole glow like a black body (prediction, 1974; not yet observed for real black holes). $P$ and $t_"ev"$ are estimates for photons only, with a perfect black body. Then $M = M_0 (1-t\/t_"ev")^(1\/3)$.],
    [Left: distances to scale for a non-rotating hole. Right: mass, temperature and radiated power for the simple model, relative to the start.]),
  fig-card("44A-02", "Schwarzschild radius",
    [$ r_s = (2 G M)/c^2 approx 2.95 "km" dot M/M_dot.o $],
    [Non-rotating, uncharged mass. Inside $r_s$ every possible path leads inwards. The horizon is not a solid surface. An object forms a black hole only if it is compressed within $r_s$.],
    [Radius grows in proportion to mass; dots mark known bodies.]),
  fig-card("44A-03", "Hawking temperature",
    [$ T_H approx 6.17 times 10^(-8) "K" dot M_dot.o/M $],
    [Small holes are hot, large ones cold. A hole colder than the 2.725 K cosmic background absorbs more than it emits, so stellar holes still grow today. A solar-mass hole would need about $10^(67)$ years.],
    [Below the dashed line a hole gains net energy from the background.]),
  fig-card("44A-04", "Black-hole entropy",
    [$ S = (k_B c^3 A)/(4 G ℏ) = (k_B A)/(4 l_P^2), quad A = 4 pi r_s^2 $],
    [Bekenstein–Hawking formula. Planck length $l_P approx 1.62 times 10^(-35)$ m. Links gravity, quantum theory and heat. Whether and how information returns during evaporation is an open question.],
    [Area counts the entropy (tiles not to scale).]),
  fig-card("44A-05", "Einstein field equations",
    [$ G_(mu nu) + Lambda g_(mu nu) = (8 pi G)/c^4 T_(mu nu) $],
    [Curvature $G_(mu nu)$ [1/m²] equals the energy–momentum content $T_(mu nu)$ [J/m³], with metric $g_(mu nu)$ and cosmological constant $Lambda$. Weak, slow limit: Newton's $nabla^2 Phi = 4 pi G rho$.],
    [Two-dimensional picture of curved space; time curvature is not shown.]),
)
#page-footer([Formulas for non-rotating, uncharged holes. Gravitational redshift and time dilation: see 36. Black-body radiation: see 37C.])
