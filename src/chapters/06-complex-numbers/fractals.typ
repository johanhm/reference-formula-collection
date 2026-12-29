#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MATHEMATICS", "Fractals & Chaos", "06B", "Simple rules · endless detail · self-similarity")
#sheet(
  wide-card("06B-01", "Mandelbrot & Julia sets", rows: 2,
    [$ z_(n+1) = z_n^2 + c, quad z_0 = 0, quad abs(z_n) <= 2 "for all" n $],
    [The Mandelbrot set holds every complex number $c$ for which this repetition never runs away. Once $abs(z) > 2$ it always escapes. The border has dimension 2 and shows new detail at every scale, with small copies of the whole set.],
    [Each square marks the window of the next picture. Black: stays bounded. Gray: the darker, the longer the escape takes.]),
  fig-card("06B-02", "Koch curve & fractal dimension",
    [$ D = (ln N)/(ln s) = (ln 4)/(ln 3) approx 1.262 $],
    [$N$ copies, each $s$ times smaller, make the whole. Every step multiplies the length by $4\/3$, so the edge becomes infinitely long around a finite area. Coastlines behave alike: a shorter ruler gives a longer coast.],
    [The snowflake is built from three Koch curves.]),
  fig-card("06B-03", "Sierpinski triangle",
    [$ D = (ln 3)/(ln 2) approx 1.585, quad A_n = (3/4)^n A_0 $],
    [Remove the middle quarter of every triangle, again and again: the area goes to zero while the pattern stays. Odd numbers in Pascal's triangle form the same picture. Used in multiband antennas and as a test for recursion.],
    [Each corner is an exact copy at half the size.]),
  fig-card("06B-04", "Barnsley fern",
    [$ bold(x)_(n+1) = A_k bold(x)_n + bold(b)_k, quad k "random" $],
    [Four simple maps (shift, turn, shrink), chosen at random with probabilities 1, 85, 7 and 7%, draw a natural leaf from 28 numbers. The set that stays unchanged under all maps together is called the attractor.],
    [About one million computed points.]),
  fig-card("06B-05", "Order, doubling & chaos",
    [$ x_(n+1) = r x_n (1 - x_n), quad delta = 4.669... $],
    [Growth with limited food. For $r < 3$ one steady value; then the period doubles 2, 4, 8 … until chaos starts at $r approx 3.57$: exact rule, yet unpredictable. The ratio $delta$ of the steps is the same for many systems.],
    [Long-term values of $x$ for each growth rate $r$.]),
)
#page-footer([Images are computed from the formulas on the cards. Complex plane: see 06A. Nonlinear systems and phase portraits: see 11.])
