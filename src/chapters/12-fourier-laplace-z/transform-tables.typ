#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card
#let table-panel(id, title, note, body) = block(width: 100%, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 1mm))[
  #grid(columns: (1fr, auto), align: (left, right),
    text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: luma(90), id))
  #v(0.65mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(0.8mm)
  #text(size: 8.15pt, note)
  #v(1.8mm)
  #body
]
#let rule(y) = if y == 1 { 0.8pt + black } else { 0.3pt + luma(150) }
#let pic(name) = image("/assets/chapters/12/12C-" + name + ".svg", height: 8.7mm)
#let pair(name, time, fourier, laplace, sequence, zt) = (pic(name + "-t"), time, pic(name + "-f"), fourier, laplace, sequence, zt)
#let D = $z^2 - 2 z cos theta + 1$
#page-header("MATHEMATICS", "Transform Tables", "12C", "One signal in four descriptions · working rules")
#table-panel("12C-01", "Transform pairs",
  [Laplace and Z entries belong to the causal signal, that is $f(t) = 0$ for $t < 0$ (pulse and triangle start at $t = 0$). Fourier entries belong to the signal drawn at the left. $a > 0$ [1/s], $T$ sampling interval [s], $theta = omega_0 T$, $r = e^(-a T)$, $omega_s = 2 pi\/T$.],
  {
    show math.equation: set text(size: 9pt)
    show math.equation.where(block: false): math.display
    table(columns: (24mm, 1.12fr, 24mm, 1.85fr, 1.35fr, 0.8fr, 1.6fr), inset: (x: 1.1mm, y: 0.55mm), align: horizon, stroke: (x, y) => (top: if y > 0 { rule(y) }),
      table.header(..([$f(t)$], [Time signal], [$abs(F(omega))$], [Fourier $F(omega)$], [Laplace $F(s)$], [Sequence], [Z transform]).map(h => text(size: 8pt, weight: "bold", h))),
      ..pair("impulse", $delta(t)$, $1$, $1$, $delta[n]$, $1$),
      ..pair("step", $u(t)$, $pi delta(omega) + 1\/(i omega)$, $1/s$, $1$, $z/(z-1)$),
      ..pair("ramp", $t u(t)$, $i pi delta'(omega) - 1\/omega^2$, $1/s^2$, $n T$, $(T z)/(z-1)^2$),
      ..pair("decay", $e^(-a t) u(t)$, $1/(a + i omega)$, $1/(s+a)$, $r^n$, $z/(z-r)$),
      ..pair("critical", $t e^(-a t) u(t)$, $1/(a + i omega)^2$, $1/(s+a)^2$, $n T r^n$, $(T r z)/(z-r)^2$),
      ..pair("sine", $sin omega_0 t$, $i pi [delta(omega + omega_0) - delta(omega - omega_0)]$, $omega_0/(s^2 + omega_0^2)$, $sin n theta$, $(z sin theta)/(#D)$),
      ..pair("cosine", $cos omega_0 t$, $pi [delta(omega - omega_0) + delta(omega + omega_0)]$, $s/(s^2 + omega_0^2)$, $cos n theta$, $(z (z - cos theta))/(#D)$),
      ..pair("damped", $e^(-a t) sin(omega_0 t) u(t)$, $omega_0/((a + i omega)^2 + omega_0^2)$, $omega_0/((s+a)^2 + omega_0^2)$, $r^n sin n theta$, $(z r sin theta)/(z^2 - 2 z r cos theta + r^2)$),
      ..pair("pulse", [pulse, length $tau$, height 1], $tau op("sinc") (omega tau\/(2 pi))$, $(1 - e^(-s tau))/s$, [$N$ ones], $(1 - z^(-N))/(1 - z^(-1))$),
      ..pair("triangle", [triangle, base $2 tau$, height 1], $tau op("sinc")^2 (omega tau\/(2 pi))$, $((1 - e^(-s tau))^2)/(tau s^2)$, [—], [—]),
      ..pair("gauss", $e^(-t^2\/(2 sigma^2))$, $sigma sqrt(2 pi) e^(-sigma^2 omega^2\/2)$, [—], [—], [—]),
      ..pair("comb", $sum_n delta(t - n T)$, $omega_s sum_k delta(omega - k omega_s)$, $1/(1 - e^(-s T))$, $1$, $z/(z-1)$),
    )
  })
#table-panel("12C-02", "Working rules",
  [Left the operation on the signal, right what happens to its transform. The rules for a derivative and a step ahead contain the initial values.],
  {
    show math.equation: set text(size: 9pt)
    table(columns: (1.15fr, 1.6fr, 1.5fr, 1.75fr), inset: (x: 1.1mm, y: 1.05mm), align: horizon, stroke: (x, y) => (top: if y > 0 { rule(y) }),
      table.header(..([Operation], [Fourier], [Laplace], [Z (sequence $x[n]$)]).map(h => text(size: 8pt, weight: "bold", h))),
      [sum $alpha f + beta g$], $alpha F + beta G$, $alpha F + beta G$, $alpha X + beta Y$,
      [delay by $t_0 > 0$ or $m$ samples], $e^(-i omega t_0) F(omega)$, $e^(-s t_0) F(s)$, $z^(-m) X(z)$,
      [damping or modulation], $e^(i omega_0 t) f <-> F(omega - omega_0)$, $e^(-a t) f <-> F(s + a)$, $r^n x[n] <-> X(z\/r)$,
      [time scaling, $c > 0$], $f(c t) <-> 1/c F(omega\/c)$, $f(c t) <-> 1/c F(s\/c)$, [no direct rule: resample],
      [derivative or step ahead], $f' <-> i omega F$, $f' <-> s F - f(0^-)$, $x[n+1] <-> z X - z x[0]$,
      [integral or running sum], $F\/(i omega) + pi F(0) delta(omega)$, $F\/s$, $X dot z\/(z - 1)$,
      [multiply by time or index], $t f <-> i thin dif F\/dif omega$, $t f <-> -dif F\/dif s$, $n x[n] <-> -z thin dif X\/dif z$,
      [convolution], $f * g <-> F G$, $f * g <-> F G$, $x * y <-> X Y$,
      [product], $f g <-> 1/(2 pi) (F * G)$, [contour integral, rarely used], [contour integral, rarely used],
      [energy or final value], $integral abs(f)^2 dif t = 1/(2 pi) integral abs(F)^2 dif omega$, $f(oo) = lim_(s -> 0) s F$, $x[oo] = lim_(z -> 1) (z - 1) X$,
    )
  })
#sheet(
  fig-card("12C-03", "Back transform by partial fractions",
    [$ F(s) = N(s)/((s - p_1)(s - p_2)) = A_1/(s - p_1) + A_2/(s - p_2), quad A_k = lim_(s -> p_k) (s - p_k) F(s) $],
    [Split a fraction into simple poles $p_k$; each part is one line of the table: $A_k e^(p_k t)$. The degree of $N$ must be below that of the denominator. A double pole needs two terms, $A\/(s - p) + B\/(s - p)^2$.],
    [Example $2\/[s(s + 1)(s + 2)]$ becomes $1 - 2 e^(-t) + e^(-2 t)$.]),
  fig-card("12C-04", "Circuit elements in the s-domain",
    [$ Z_R = R, quad Z_L = s L, quad Z_C = 1/(s C) $],
    [Replace every element by its impedance [Ω] and use Ohm's law, dividers and node equations as in a resistor network. The stored start current or voltage becomes a source in series. With $s = i omega$ the same formulas give AC analysis.],
    [Energy storage at $t = 0$ appears as a source.]),
)
#page-footer([$"sinc"(x) = sin(pi x)\/(pi x)$; $delta$ impulse, $u$ unit step. Infinite spectra are cut off in the sketches. Final values: see 12B-04. Some books place the factor $1\/(2 pi)$ differently.])
