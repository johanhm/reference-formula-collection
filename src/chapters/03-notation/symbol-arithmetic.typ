#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Numbers & Relations", "03B", "Arithmetic · equality · inequalities · brackets · number rules")
#set text(size: 11pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 2.05mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
Many signs have more than one meaning. Look at what stands around them: numbers, sets, vectors or functions.
#v(1.5mm)
#table(columns: (36mm, 50mm, 1fr),
  table.header([Symbol], [Name], [How to read it · example]),
  [$a + b$, #h(1mm) $a - b$], [sum; difference], [$7 + 3 = 10$ and $7 - 3 = 4$. A minus sign flips: $-(-5) = 5$.],
  [$a dot b$, #h(1mm) $a times b$, #h(1mm) $a b$], [product], [$2 dot 3 = 2 times 3 = 6$. Between letters the sign is often left out: $2x$.],
  [$a\/b$, #h(1mm) $a div b$], [quotient, ratio, fraction], [$6\/3 = 2$. The denominator $b$ must not be zero.],
  [$a^n$, #h(1mm) $a^(-n)$], [power; reciprocal power], [$2^3 = 2 dot 2 dot 2 = 8$ and $2^(-3) = 1\/8$, for $a != 0$.],
  [$sqrt(a)$, #h(1mm) $root(n, a)$], [square root; $n$th root], [$sqrt(9) = 3$, never $-3$. A cube root may be negative: $root(3, -8) = -2$.],
  [$plus.minus$, #h(1mm) $minus.plus$], [plus or minus; minus or plus], [$x = plus.minus 2$ means $x = 2$ or $x = -2$. Use all upper or all lower signs.],
  [$a = b$, #h(1mm) $a != b$], [equal; not equal], [$2 + 3 = 5$, but $2 != 3$.],
  [$a < b$, #h(1mm) $a > b$], [less than; greater than], [$3 < 5$ and $5 > 3$. The small end points to the smaller number.],
  [$a <= b$, #h(1mm) $a >= b$], [at most; at least], [$x <= 3$ includes $x = 3$. It means $x < 3$ or $x = 3$.],
  [$a << b$, #h(1mm) $a >> b$], [much smaller; much larger], [$R_"in" >> R_"source"$: at least 10 times, so that the small one can be ignored.],
  [$a approx b$], [approximately equal], [$pi approx 3.14$. State how accurate the approximation is.],
  [$equiv$, #h(1mm) $:=$], [identical; defined as], [$(x + 1)^2 equiv x^2 + 2x + 1$ for all $x$. $7 equiv 1 thin (mod 3)$. $f(x) := x^2$.],
  [$y prop x$], [proportional to], [$y = k x$ with a constant $k$. Twice the $x$ gives twice the $y$.],
  [$f tilde g$], [asymptotically equal], [$sin x tilde x$ for $x -> 0$: the ratio tends to 1. In statistics: see 03D.],
  [$abs(x)$, #h(1mm) $norm(bold(v))$], [absolute value; norm (length)], [$abs(-3) = 3$ and $norm((3, 4)) = 5$. For sets, $abs(A)$ is the size.],
  [$floor(x)$, #h(1mm) $ceil(x)$], [floor; ceiling], [Round down or up to an integer: $floor(-1.2) = -2$ and $ceil(-1.2) = -1$.],
  [$(a, b)$, #h(1mm) $[a, b]$, #h(1mm) ${a, b}$], [open, closed interval; set], [$(0, 1)$ excludes 0 and 1, $[0, 1]$ does not. ${0, 1}$ has only two elements.],
  [$n!$, #h(1mm) $binom(n, k)$], [factorial; “$n$ choose $k$”], [$4! = 4 dot 3 dot 2 dot 1 = 24$. 2 of 4 objects: $binom(4, 2) = 6$ choices.],
  [$a | b$], [$a$ divides $b$], [$3 | 12$ because $12 = 4 dot 3$. This is a statement, not the number $3\/12$.],
  [$NN, ZZ, QQ, RR, CC$], [number systems], [Natural (here with 0), integer, rational, real, complex.],
  [$oo$, #h(1mm) $dots$], [infinity; and so on], [$oo$ is not a number. Dots continue a clear pattern.],
)
#v(3mm)
#grid(columns: (1.25fr, 1fr), gutter: 6mm,
[
  #text(size: 11pt, weight: "bold")[Rules for powers, roots & fractions]
  #v(1.2mm)
  #table(columns: (1fr, 1fr), inset: (x: 1.5mm, y: 1.5mm), fill: none,
    [$a^m a^n = a^(m + n)$], [$sqrt(a b) = sqrt(a) sqrt(b)$ #h(1.5mm) ($a, b >= 0$)],
    [$a^m \/ a^n = a^(m - n)$], [$sqrt(a^2) = abs(a)$],
    [$(a^m)^n = a^(m n)$], [$root(n, a^m) = a^(m\/n)$ #h(1.5mm) ($a > 0$)],
    [$a\/b + c\/d = (a d + b c)\/(b d)$], [$(a\/b) \/ (c\/d) = (a d)\/(b c)$],
  )
  #v(1mm)
  No such rule for sums: $sqrt(a + b) != sqrt(a) + sqrt(b)$ and $(a + b)^2 != a^2 + b^2$.
],
[
  #text(size: 11pt, weight: "bold")[Order of operations]
  #v(1.5mm)
  Brackets first, then powers, then products and quotients, then sums. Equal ranks run from left to right: $8 - 3 - 2 = 3$ and $8 \/ 4 dot 2 = 4$. But $-3^2 = -9$ and $2^(3^2) = 2^9 = 512$.
  #v(3mm)
  #text(size: 11pt, weight: "bold")[Significant digits]
  #v(1.5mm)
  0.004 70 has three: 4, 7 and the final 0. A product is only as precise as its least precise factor: $2.0 times 3.142 = 6.3$.
])
#v(1fr)
#page-footer([Constants, sums and intervals with figures: see 03A. Identities and equations: see 04C.])
