#import "/src/style/page.typ": page-header, page-footer, sheet, wide-card
#page-header("MATHEMATICS", "Derivative & Integral Tables", "09C", "Standard functions · common forms · definite integrals")

// Heading like a card, followed by a look-up table.
#let table-panel(id, title, note, body, span: 2) = grid.cell(colspan: span, block(width: 100%, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 1.2mm))[
  #grid(columns: (1fr, auto), align: (left, right),
    text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: luma(90), id))
  #v(0.65mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(0.8mm)
  #text(size: 8.15pt, note)
  #v(0.8mm)
  #set text(size: 9.8pt)
  #body
])
#let rule = table.hline(stroke: 0.4pt)
#let lookup(columns, ..cells) = table(columns: columns, stroke: none, inset: (x: 0.8mm, y: 1.32mm), align: left + horizon, ..cells)

#sheet(
  wide-card("09C-01", "A function, its slope and its area",
    [$ F'(x) = f(x), quad integral_a^b f(x) dif x = F(b) - F(a) $],
    [Differentiating gives the slope, integrating gives the area, and each undoes the other. The motion below shows it: the height of one graph is the slope of the graph to its left, and the area under it is the change of that graph.],
    [Smooth start and stop over 4 m in 4 s. Steepest position, highest velocity and zero acceleration occur at the same moment.]),
  table-panel("09C-02", "Derivatives & antiderivatives",
    [Add a constant $C$ to every antiderivative. Angles in radians; $a, b$ are constants with $a != 0$, $b > 0$, $b != 1$.],
    grid(columns: (1fr, 1.2fr), column-gutter: 5mm,
      lookup((0.8fr, 1fr, 1.3fr),
        table.header([*$f(x)$*], [*$f'(x)$*], [*$integral f(x) dif x$*]), rule,
        [$x^n$], [$n x^(n-1)$], [$x^(n+1)\/(n+1)$, #h(1mm) $n != -1$],
        [$1\/x$], [$-1\/x^2$], [$ln abs(x)$],
        [$sqrt(x)$], [$1\/(2 sqrt(x))$], [$(2\/3) x^(3\/2)$],
        [$e^(a x)$], [$a e^(a x)$], [$e^(a x)\/a$],
        [$b^x$], [$b^x ln b$], [$b^x\/ln b$],
        [$ln x$], [$1\/x$], [$x ln x - x$],
        [$log_b x$], [$1\/(x ln b)$], [$(x ln x - x)\/ln b$],
        [$sin a x$], [$a cos a x$], [$-(cos a x)\/a$],
        [$cos a x$], [$-a sin a x$], [$(sin a x)\/a$],
        [$tan x$], [$1\/cos^2 x$], [$-ln abs(cos x)$],
        [$cot x$], [$-1\/sin^2 x$], [$ln abs(sin x)$],
        [$sin^2 x$], [$sin 2 x$], [$x\/2 - (sin 2 x)\/4$],
        [$cos^2 x$], [$-sin 2 x$], [$x\/2 + (sin 2 x)\/4$],
      ),
      lookup((0.8fr, 1fr, 1.65fr),
        table.header([*$f(x)$*], [*$f'(x)$*], [*$integral f(x) dif x$*]), rule,
        [$arcsin x$], [$1\/sqrt(1 - x^2)$], [$x arcsin x + sqrt(1 - x^2)$],
        [$arccos x$], [$-1\/sqrt(1 - x^2)$], [$x arccos x - sqrt(1 - x^2)$],
        [$arctan x$], [$1\/(1 + x^2)$], [$x arctan x - ½ ln(1 + x^2)$],
        [$sinh x$], [$cosh x$], [$cosh x$],
        [$cosh x$], [$sinh x$], [$sinh x$],
        [$tanh x$], [$1\/cosh^2 x$], [$ln cosh x$],
        [$"arsinh" x$], [$1\/sqrt(x^2 + 1)$], [$x "arsinh" x - sqrt(x^2 + 1)$],
        [$"arcosh" x$], [$1\/sqrt(x^2 - 1)$], [$x "arcosh" x - sqrt(x^2 - 1)$],
        [$"artanh" x$], [$1\/(1 - x^2)$], [$x "artanh" x + ½ ln(1 - x^2)$],
        [$x e^(a x)$], [$(1 + a x) e^(a x)$], [$(a x - 1) e^(a x)\/a^2$],
        [$abs(x)$], [$"sgn" x$, #h(1mm) $x != 0$], [$½ x abs(x)$],
        [$1\/(1 + e^(-x))$], [$f (1 - f)$], [$ln(1 + e^x)$],
        [$u(x) v(x)$], [$u' v + u v'$], [$u V - integral u' V dif x$, #h(1mm) $V' = v$],
      ))),
  table-panel("09C-03", "Common integrals", span: 1,
    [Constants $a > 0$ and $b$ real; valid where the terms are defined; add $C$.],
    lookup((1fr, 1.6fr),
      table.header([*integrand*], [*antiderivative*]), rule,
      [$display(1/(x^2 + a^2))$], [$display(1/a arctan x/a)$],
      [$display(1/(a^2 - x^2))$], [$display(1/(2 a) ln abs((a + x)/(a - x)))$],
      [$display(x/(x^2 + a^2))$], [$½ ln(x^2 + a^2)$],
      [$display(1/sqrt(a^2 - x^2))$], [$display(arcsin x/a)$],
      [$display(1/sqrt(x^2 plus.minus a^2))$], [$ln abs(x + sqrt(x^2 plus.minus a^2))$],
      [$sqrt(a^2 - x^2)$], [$½ x sqrt(a^2 - x^2) + ½ a^2 arcsin(x\/a)$],
      [$R = sqrt(x^2 plus.minus a^2)$], [$½ x R plus.minus ½ a^2 ln abs(x + R)$],
      [$x sin a x$], [$(sin a x)\/a^2 - (x cos a x)\/a$],
      [$x cos a x$], [$(cos a x)\/a^2 + (x sin a x)\/a$],
      [$e^(a x) sin b x$], [$display(e^(a x)/(a^2 + b^2)) (a sin b x - b cos b x)$],
      [$e^(a x) cos b x$], [$display(e^(a x)/(a^2 + b^2)) (a cos b x + b sin b x)$],
      [$x^n ln x$, #h(1mm) $n != -1$], [$display(x^(n+1)/(n + 1) (ln x - 1/(n + 1)))$],
    )),
  table-panel("09C-04", "Definite integrals & rules", span: 1,
    [$a > 0$, $b$ real; $m, n$ whole numbers ≥ 1.],
    lookup((1.05fr, 1fr),
      table.header([*integral*], [*value*]), rule,
      [$integral_0^oo x^n e^(-a x) dif x$], [$n!\/a^(n+1)$, #h(1mm) also for $n = 0$],
      [$integral_(-oo)^oo e^(-a x^2) dif x$], [$sqrt(pi\/a)$ #h(1mm) (Gauss)],
      [$integral_(-oo)^oo x^2 e^(-a x^2) dif x$], [$sqrt(pi\/a)\/(2 a)$],
      [$integral_0^oo e^(-a x) sin b x dif x$], [$b\/(a^2 + b^2)$],
      [$integral_0^oo e^(-a x) cos b x dif x$], [$a\/(a^2 + b^2)$],
      [$integral_0^oo display((sin a x)/x) dif x$], [$pi\/2$],
      [$integral_0^oo display(x^3/(e^x - 1)) dif x$], [$pi^4\/15$ #h(1mm) (heat radiation)],
      [$integral_0^(2 pi) sin^2 n x dif x$], [$pi$, #h(1mm) same for $cos^2 n x$],
      [$integral_0^(2 pi) sin m x sin n x dif x$], [0 for $m != n$ #h(1mm) (orthogonal)],
      rule,
      [$integral_(-a)^a f(x) dif x$], [0 if $f$ is odd; #h(0.5mm) $2 integral_0^a f dif x$ if even],
      [$integral_a^b f dif x + integral_b^c f dif x$], [$integral_a^c f dif x$],
      [$integral_a^b (alpha f + beta g) dif x$], [$alpha integral_a^b f dif x + beta integral_a^b g dif x$],
      [$integral_b^a f dif x$], [$-integral_a^b f dif x$],
    )),
)
#page-footer([Check any integral by differentiating it. Gamma, error and elliptic functions: see 60. Laplace and Fourier pairs: see 12.])
