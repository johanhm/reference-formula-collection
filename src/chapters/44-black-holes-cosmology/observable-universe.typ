#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("FUNDAMENTAL FIELDS & UNIVERSE", "Our Place in the Universe", "44C", "Big Bang · observable sphere · horizons · shape of space")
#sheet(
  wide-card("44C-01", "Inside our observable sphere", rows: 2,
    [$ "far away" = "long ago", quad d_"today" = c integral_0^(t_0) (dif t)/a(t) approx 46 "billion light-years" $],
    [The Big Bang was not an explosion at one place: all of space was hot and dense, and every distance has grown since. Light needs time, so far means early. The oldest light left everywhere at 380 000 years; what reaches us now began on a shell around us. Every observer sits in the middle of an own sphere.],
    [Slice through space with today's distances in billions of light-years. Light older than the shell was trapped in hot fog, so no telescope using light can see further.]),
  wide-card("44C-02", "Which shape can space have?",
    [$ Omega_"total" = rho/rho_c, quad Omega_k = 1 - Omega_"total" = 0.001 plus.minus 0.002 $],
    [Measured with triangles that reach the oldest light. Space looks flat, but a huge sphere would look just as flat from inside, as the ground does to an ant. So we cannot tell whether the whole is infinite or finite.],
    [Two-dimensional pictures of uniform three-dimensional space. Local geometry alone does not fix the overall size or connection.]),
  fig-card("44C-03", "Why 46, when light traveled 13.8?",
    [$ d(z) = c integral_0^z (dif z')/H(z'), quad 1 + z = 1/a $],
    [Space stretched behind the light while it traveled. The matter that sent the oldest light was only 42 million light-years away at that time and is about 45 billion light-years away today.],
    [Solid: distance now. Dashed: light travel distance.]),
  fig-card("44C-04", "What drives the expansion?",
    [$ dot.double(a)/a = -(4 pi G)/3 (rho + (3 p)/c^2) + (Lambda c^2)/3 $],
    [General relativity describes how expansion changes, not why it began. Early rapid inflation is a well-supported idea, not proven. The cause of dark energy $Lambda$ is unknown. Atoms, planets and galaxies are bound and do not stretch.],
    [Growth rate $dot(a)$, today = 1; lowest about 6 billion years ago.]),
)
#page-footer([Model: flat, $H_0 = 67.4$ km/s per Mpc, $Omega_m = 0.315$. Curvature from Planck 2018 with galaxy surveys. A light-year is a distance: 9.46 × 10¹⁵ m.])
