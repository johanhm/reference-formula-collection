#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MODERN PHYSICS", "Special Relativity: Space & Time", "36A", "Light cone · simultaneity · time dilation · length contraction · twins")
#sheet(
  wide-card("36A-01", "Space-time diagram & Lorentz transformation", rows: 2, head: 15mm,
    [$ x' = gamma (x - v t), quad t' = gamma (t - (v x)/c^2), quad s^2 = (c Delta t)^2 - (Delta x)^2 $],
    [Two postulates: the laws of physics and the speed of light $c$ are the same in every inertial frame. Frame $S'$ moves with $v$ along $x$; $y$ and $z$ do not change. The interval $s^2$ is the same for all. $s^2 > 0$: one event can cause the other. $s^2 < 0$: too far apart, even their order in time depends on the observer.],
    [Time runs upward and is multiplied by $c$, so light always travels at 45°. Events that are simultaneous for one observer are not for another.]),
  fig-card("36A-02", "Lorentz factor",
    [$ beta = v/c, quad gamma = 1/sqrt(1 - beta^2) $],
    [Size of all relativistic effects. For small speed $gamma approx 1 + beta^2\/2$: at 1000 km/h it differs from 1 by only 4 × 10⁻¹³. Protons in the Large Hadron Collider (6.8 TeV) reach $gamma approx 7250$.],
    [Grows slowly at first, then without limit.]),
  fig-card("36A-03", "Time dilation: the light clock",
    [$ Delta t = gamma Delta tau quad arrow.l quad (c Delta t)^2 = (c Delta tau)^2 + (v Delta t)^2 $],
    [Proper time $Delta tau$ is read on one clock that is present at both events; $Delta t$ is the time in a frame where that clock moves. Fast muons from cosmic rays reach the ground only because their inner clock runs slow.],
    [One tick is one round trip of light between two mirrors.]),
  fig-card("36A-04", "Length contraction",
    [$ L = L_0/gamma $],
    [$L_0$ is the length in the rest frame of the object. A moving object is shorter along its direction of motion when both ends are measured at the same time. Width and height do not change. The crew notices nothing.],
    [The same rocket at four speeds, drawn to scale.]),
  fig-card("36A-05", "Proper time & twin paradox",
    [$ tau = integral_(t_1)^(t_2) sqrt(1 - v(t)^2/c^2) dif t $],
    [Time shown by a clock on any path. The straight path between two events takes the longest time. The twins are not equal: only the traveler turns around. Confirmed with atomic clocks in airplanes (1971) and in storage rings.],
    [Trip at 0.8$c$ to a star 4 light-years away and back.]),
)
#page-footer([Valid for frames that do not accelerate and without gravity; for gravity see 36C. $c = 299 thin 792 thin 458$ m/s exactly.])
