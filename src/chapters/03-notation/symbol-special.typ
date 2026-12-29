#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Specialized Mathematical Marks", "03F", "Complex numbers · transforms · geometry · computing")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "These symbols recur in engineering and applied mathematics. An accented or modified letter often distinguishes a related quantity; it does not necessarily encode a universal operation.")
#v(2mm)
#table(columns: (24mm, 52mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Name / meaning"), text(weight: "bold", "Read it / example")),
  text(size: 13pt, "Re z / Im z"), text("real / imaginary part"), text("z=3+4i ⇒ Re z=3 and Im z=4."),
  text(size: 13pt, "z̄ / z*"), text("complex conjugate"), text("3+4i becomes 3−4i; z·z̄=|z|²."),
  text(size: 13pt, "arg z / ∠"), text("complex argument / angle"), text("arg(1+i)=π/4 in principal convention."),
  text(size: 13pt, "i, j"), text("imaginary unit"), text("i²=−1; electrical engineering often uses j to avoid current i."),
  text(size: 13pt, "ℱ[f] / ℒ[f]"), text("Fourier / Laplace transform"), text("Fourier transforms time/space dependence to frequency; Laplace uses complex s."),
  text(size: 13pt, "F⁻¹"), text("inverse transform"), text("Recover original function when the inversion assumptions hold; not reciprocal."),
  text(size: 13pt, "f ∗ g"), text("convolution"), text("Convolution combines shifted products by summing or integrating; ∫f(τ)g(t−τ)dτ."),
  text(size: 13pt, "δ(t)"), text("Dirac delta distribution"), text("∫f(t)δ(t−a)dt=f(a) under suitable test-function conditions."),
  text(size: 13pt, "u(t), H(t)"), text("unit step (Heaviside)"), text("0 for t<0, 1 for t>0. Value at 0 is convention-dependent."),
  text(size: 13pt, "mod / ≡"), text("modulo arithmetic"), text("17 mod 5=2; 17 ≡ 2 (mod 5)."),
  text(size: 13pt, "gcd / lcm"), text("greatest common divisor / least common multiple"), text("gcd(12,18)=6; lcm(12,18)=36."),
  text(size: 13pt, "≔ / ↦"), text("definition / maps to"), text("f(x) ≔ x²; x ↦ x² describes the rule assigning x its square."),
  text(size: 13pt, "→ / ← / ↔"), text("direction / mapping / correspondence"), text("A→B describes a map; logical implication uses ⇒ here."),
  text(size: 13pt, "∀, ∃, ¬"), text("quantifiers / negation"), text("See dedicated logic guide 01C; these symbols form compound statements."),
  text(size: 13pt, "⟂, ∥, ∠"), text("geometry"), text("Lines at 90° are perpendicular; parallel lines share direction."),
  text(size: 13pt, "ℏ"), text("reduced Planck constant"), text("ℏ=h/(2π). A modified h distinguishes the reduced constant."),
  text(size: 13pt, "° / ′ / ″"), text("angle and angular subdivisions"), text("1°=60′=3600″. Primes also denote derivatives and transformed coordinates."),
  text(size: 13pt, "‰ / % / ppm"), text("per mille / percent / parts per million"), text("1‰=10⁻³, 1%=10⁻² and 1 ppm=10⁻⁶; all dimensionless ratios."),
  text(size: 13pt, "∥f∥∞ / sup"), text("supremum norm / least upper bound"), text("For f=x on [0,1], sup |f|=1; max is attained here."),
  text(size: 13pt, "∂Ω / Ω"), text("boundary / domain"), text("For Ω a disk, ∂Ω is its circular boundary. Ω is also sample space or ohm.")
)

#v(2mm)
#text(weight: "bold")[Example: a complex conjugate from its components]
$ z=a+i b, quad overline(z)=a-i b, quad z overline(z)=a^2+b^2=abs(z)^2 $
Conjugation changes the sign of the imaginary component. The overbar also denotes averages in statistics; read the local definition.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
