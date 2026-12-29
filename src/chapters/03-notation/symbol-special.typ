#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Specialized Mathematical Marks", "03F", "Complex numbers · transforms · number theory · geometry · accents")
#set text(size: 11pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.9mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
Signs from signal processing, number theory, geometry and physics that appear all over the book.
#v(1.5mm)
#table(columns: (32mm, 50mm, 1fr),
  table.header([Symbol], [Name], [How to read it · example]),
  [$"Re" z$, #h(1mm) $"Im" z$], [real part; imaginary part], [$z = 3 + 4 i$ has $"Re" z = 3$ and $"Im" z = 4$ (not $4 i$).],
  [$overline(z)$, #h(1mm) $z^*$], [complex conjugate], [$3 + 4 i$ becomes $3 - 4 i$; $z overline(z) = abs(z)^2 = 25$.],
  [$arg z$, #h(1mm) $angle z$], [argument, phase], [$arg(1 + i) = pi\/4 = 45 degree$. Engineers write $z = 1.41 angle 45 degree$.],
  [$i$, #h(1mm) $j$], [imaginary unit], [$i^2 = -1$. Electrical engineers use $j$, because $i$ is a current.],
  [$cal(F){f}$, #h(1mm) $cal(L){f}$], [Fourier; Laplace transform], [From time to frequency $omega$ or to $s = sigma + i omega$, see 12.],
  [$cal(F)^(-1)$, #h(1mm) $cal(L)^(-1)$], [inverse transform], [Goes back to the time function. It is not a reciprocal.],
  [$f * g$], [convolution], [$(f * g)(t) = integral f(tau) g(t - tau) dif tau$: filter output.],
  [$delta(t)$], [Dirac delta, unit impulse], [Area 1 at $t = 0$. Picks one value: $integral f(t) delta(t - a) dif t = f(a)$.],
  [$u(t)$, #h(1mm) $H(t)$], [unit step (Heaviside)], [0 for $t < 0$ and 1 for $t > 0$; the switch-on function.],
  [$a mod n$], [remainder], [$17 mod 5 = 2$. For negative numbers, programming languages differ.],
  [$gcd$, #h(1mm) $"lcm"$], [greatest common divisor;\ least common multiple], [$gcd(12, 18) = 6$ and $"lcm"(12, 18) = 36$.],
  [$x |-> x^2$], [is mapped to], [The rule itself, without giving the function a name.],
  [$->$, #h(1mm) $=>$], [goes to, maps to; implies], [$A -> B$ is a mapping, $P => Q$ a logical statement, see 01C.],
  [$perp$, #h(1mm) $parallel$, #h(1mm) $angle$], [perpendicular; parallel; angle], [$angle A B C$ is the angle at the middle point $B$.],
  [$tilde.equiv$, #h(1mm) $tilde.op$], [congruent; similar (geometry)], [Same shape and size; same shape, but another size.],
  [$1 degree$, #h(1mm) $1'$, #h(1mm) $1''$], [degree, arcminute, arcsecond], [$1 degree = 60' = 3600''$.],
  [%, #h(1mm) ‰, #h(1mm) ppm], [percent, per mille,\ parts per million], [$10^(-2)$, $10^(-3)$ and $10^(-6)$. From 4% to 5% is one percentage point but 25% more.],
  [$sup$, #h(1mm) $inf$, #h(1mm) $norm(f)_oo$], [least upper, greatest lower bound; maximum norm], [$norm(f)_oo = sup abs(f(x))$: the peak value of a signal.],
  [$arg max_x f(x)$], [position of the maximum], [$f(x) = 3 - (x - 2)^2$: $max f = 3$, but $arg max f = 2$.],
  [$Omega$, #h(1mm) $partial Omega$], [region; its boundary], [For a disk $Omega$, the boundary $partial Omega$ is the circle around it.],
  [$planck$], [reduced Planck constant], [$planck = h\/(2 pi)$, said “h-bar”, see 37.],
)
#v(3mm)
#text(size: 11pt, weight: "bold")[Marks on a letter]
#v(1.2mm)
#table(columns: (0.7fr, 2.3fr, 0.7fr, 2.3fr),
  table.header([Mark], [Usual meaning], [Mark], [Usual meaning]),
  [$overline(x)$], [mean value; conjugate; NOT in logic], [$x'$], [derivative; second version of $x$],
  [$hat(x)$], [estimate; amplitude; unit vector $hat(bold(n))$], [$x^*$], [optimum; conjugate; reference value],
  [$tilde(x)$], [approximation; median; scaled variable], [$x_0$], [start value; value at rest or at a reference point],
  [$dot(x)$], [time derivative; flow rate, as in $dot(m)$ [kg/s]], [$x_oo$], [final value; value far away],
  [$arrow(x)$], [vector], [$x^((n))$], [$n$th derivative; $n$th step of an iteration],
)
#v(1fr)
#page-footer([Complex numbers: see 06. Transforms: see 12. Convolution and filters: see 32. Upper and lower bounds: see 01B.])
