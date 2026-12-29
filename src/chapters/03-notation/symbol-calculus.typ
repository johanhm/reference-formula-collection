#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Functions & Calculus Signs", "03C", "Limits · derivatives · integrals · vector operators")
#set text(size: 11pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.95mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
Most calculus signs are built from a few parts: $dif$ and $partial$ for small changes, $integral$ for a sum of infinitely many small parts, and $nabla$ for the change in all directions of space.
#v(1.5mm)
#table(columns: (32mm, 47mm, 1fr),
  table.header([Symbol], [Name], [How to read it · example]),
  [$f(x)$, #h(1mm) $f: A -> B$], [function; mapping], [$f(x) = x^2$ is the rule; $f: RR -> RR$ names inputs and outputs.],
  [$g compose f$], [composition, “$g$ after $f$”], [$f(x) = x + 1$, $g(x) = 2x$: $(g compose f)(3) = g(4) = 8$.],
  [$f^(-1) (y)$], [inverse function], [$f(x) = 2x + 1$ has the inverse $f^(-1) (y) = (y - 1)\/2$. It is not $1\/f$.],
  [$x -> a$], [$x$ tends to $a$], [$x$ comes as close to $a$ as you like, but need not reach it.],
  [$lim_(x -> a) f(x)$], [limit], [$lim_(x -> 0) (sin x)\/x = 1$, with $x$ in radians.],
  [$Delta x$], [finite difference], [$Delta x = x_2 - x_1$, a real, measurable change. Greek capital delta.],
  [$dif x$, #h(1mm) $dif y$], [differential], [Change along the tangent: $y = x^2$ gives $dif y = 2x dif x$.],
  [$upright(d) y\/upright(d) x$, #h(1mm) $f'(x)$], [derivative], [$y = x^2$ gives $f'(x) = 2x$; the slope at $x = 3$ is 6.],
  [$partial f\/partial x$], [partial derivative], [$f = x^2 y$ gives $partial f\/partial x = 2 x y$; $y$ is treated as a constant.],
  [$upright(d)^2 y\/upright(d) x^2$, #h(1mm) $f''$], [second derivative], [$y = x^3$ gives $f' = 3x^2$ and $f'' = 6x$. Positive means curved upwards.],
  [$dot(x)$, #h(1mm) $dot.double(x)$], [first, second time derivative], [Position $x$ [m], velocity $dot(x)$ [m/s], acceleration $dot.double(x)$ [m/s²].],
  [$integral f(x) dif x$], [indefinite integral], [$integral 2x dif x = x^2 + C$: all functions whose derivative is $2x$.],
  [$integral_a^b f(x) dif x$], [definite integral], [$integral_0^2 x dif x = 2$: area above the axis minus area below it.],
  [$integral.double$, #h(1mm) $integral.triple$], [surface; volume integral], [$integral.double_A dif A$ is an area, $integral.triple_V rho dif V$ the mass of a body with density $rho$.],
  [$integral.cont$], [integral over a closed path], [$integral.cont bold(H) dot dif bold(l) = I$: around a closed loop, back to the start.],
  [$sum$, #h(1mm) $product$], [sum; product], [$sum_(k=1)^3 k = 1 + 2 + 3 = 6$ and $product_(k=1)^4 k = 24$.],
  [$nabla f$, #h(1mm) $"grad" f$], [gradient (nabla or del)], [Vector that points uphill: $f = x^2 + y^2$ gives $nabla f = (2x, 2y)$.],
  [$nabla dot bold(v)$, #h(1mm) $"div" bold(v)$], [divergence], [Outflow per volume, a number: $bold(v) = (x, y, z)$ gives 3.],
  [$nabla times bold(v)$, #h(1mm) $"curl" bold(v)$], [curl], [Local rotation, a vector: $bold(v) = (-y, x, 0)$ gives $(0, 0, 2)$.],
  [$nabla^2 f$, #h(1mm) $Delta f$], [Laplacian], [Sum of all second derivatives: $f = x^2 + y^2 + z^2$ gives 6.],
  [$delta x$], [variation, small deviation], [A small imagined change, for example of a whole path.],
  [$O(g)$, #h(1mm) $o(g)$], [order of growth], [$3n + 2 = O(n)$: at most like $n$. $n = o(n^2)$: slower than $n^2$.],
)
#v(3mm)
#text(size: 11pt, weight: "bold")[The same derivative in four notations]
#v(1.2mm)
#table(columns: (1.2fr, 1fr, 1fr, 1.1fr, 1.9fr),
  table.header([Named after], [First], [Second], [Value at $a$], [Typical use]),
  [Leibniz], [$upright(d) y\/upright(d) x$], [$upright(d)^2 y\/upright(d) x^2$], [$lr(upright(d) y\/upright(d) x|)_(x = a)$], [units, chain rule, integrals],
  [Lagrange], [$f'(x)$], [$f''(x)$], [$f'(a)$], [functions of one variable],
  [Newton], [$dot(y)$], [$dot.double(y)$], [$dot(y)(t_0)$], [time: mechanics, control],
  [Operator], [$D y$, #h(1mm) $partial_x f$], [$D^2 y$, #h(1mm) $partial_x^2 f$], [$(D y)(a)$], [differential equations, fields],
)
#v(3mm)
#text(size: 11pt, weight: "bold")[Which “d” is it?]
#v(1.2mm)
#set text(size: 10.2pt)
#table(columns: (0.9fr, 1fr, 1.05fr, 1.3fr, 1fr, 1.2fr), align: horizon + center,
  table.header([$Delta$], [$dif$], [$partial$], [$delta$], [$nabla$], [$"D"\/"D"t$]),
  [finite\ change], [one\ variable], [one of several variables], [imagined change; small amount of heat or work], [all directions\ of space], [following a moving fluid particle],
)
#set text(size: 11pt)
#v(2mm)
*Units:* $upright(d) y\/upright(d) x$ has the unit of $y$ divided by the unit of $x$, and $integral y dif x$ the unit of $y$ times the unit of $x$. This is a quick check for every formula.
#v(1fr)
#page-footer([Difference, differential and integral as pictures: see 03A. Rules of calculus: see 09. Vector operators: see 10.])
