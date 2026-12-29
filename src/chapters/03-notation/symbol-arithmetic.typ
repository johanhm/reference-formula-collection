#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Numbers & Relations", "03B", "Arithmetic · equality · inequalities · brackets")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "Common mathematical marks are often shorthand for a more basic operation or a composite relation. Do not assign a single meaning to signs that differ by context.")
#v(2mm)
#table(columns: (24mm, 52mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Name / meaning"), text(weight: "bold", "Read it / example")),
  text(size: 13pt, "+, −"), text("addition / subtraction; unary sign"), text("7 + 3 = 10; 7 − 3 = 4; −x is the additive inverse of x."),
  text(size: 13pt, "×, ·, juxtaposition"), text("multiplication"), text("2 × 3 = 2·3 = 6. 2x means two times x; × also has vector/set meanings."),
  text(size: 13pt, "÷, /, fraction bar"), text("division"), text("6 ÷ 3 = 6/3 = 2; denominator must be nonzero."),
  text(size: 13pt, "aⁿ / a⁻¹"), text("power / reciprocal"), text("2³ = 2·2·2 = 8; a⁻¹ = 1/a for nonzero scalar a."),
  text(size: 13pt, "√ / ⁿ√"), text("root (radical)"), text("√9 = 3, not ±3. For real odd roots, ³√(−8) = −2."),
  text(size: 13pt, "± / ∓"), text("plus or minus / paired opposite"), text("x = ±2 means x = 2 or −2. In (a ± b)(a ∓ b), pair opposite signs."),
  text(size: 13pt, "= / ≠"), text("equal / not equal"), text("2 + 3 = 5; 2 ≠ 3. Slash negates equality."),
  text(size: 13pt, "< / >"), text("less / greater than"), text("3 < 5; 5 > 3. Pointed end faces the smaller quantity."),
  text(size: 13pt, "≤ / ≥"), text("less/greater than or equal"), text("x ≤ 3 allows x = 3. Combines strict order with equality."),
  text(size: 13pt, "≈ / ≃"), text("approximately equal / similar"), text("π ≈ 3.14. Exact meaning of ≃ depends on field (e.g. equivalence)."),
  text(size: 13pt, "≡ / :="), text("identity or congruence / defined as"), text("(x+1)² ≡ x²+2x+1; f(x) := x². Modular: 7 ≡ 1 (mod 3)."),
  text(size: 13pt, "∝"), text("proportional to"), text("F ∝ a at fixed mass means F = ka for a constant k."),
  text(size: 13pt, "∼"), text("asymptotic equivalence / relation"), text("sin x ∼ x as x → 0: their ratio tends to 1. Also distribution/relations."),
  text(size: 13pt, "|x| / ‖v‖"), text("absolute value / norm"), text("|−3| = 3; ‖(3,4)‖₂ = 5. Bars can also denote determinant/cardinality."),
  text(size: 13pt, "⌊x⌋ / ⌈x⌉"), text("floor / ceiling"), text("⌊−1.2⌋ = −2; ⌈−1.2⌉ = −1. Not truncation."),
  text(size: 13pt, "( ), [ ], { }"), text("grouping / intervals / collections"), text("(a,b) excludes endpoints: [a,b] includes them. {a,b} is a set."),
  text(size: 13pt, "n!, (n choose k)"), text("factorial / binomial coefficient"), text("4! = 4·3·2·1 = 24; choose 2 of 4 gives 6 unordered choices."),
  text(size: 13pt, "a | b"), text("divides / conditional bar"), text("3 | 12: 12 is an integer multiple of 3; not 3/12."),
  text(size: 13pt, "ℕ, ℤ, ℚ, ℝ, ℂ"), text("natural, integer, rational, real, complex"), text("ℤ includes −2; ℚ includes 1/3; ℝ includes √2; ℂ includes i. Define whether 0 ∈ ℕ."),
  text(size: 13pt, "∞, …"), text("infinity / continuation"), text("∞ is not an ordinary real number. … means omitted terms following a stated pattern.")
)

#v(2mm)
#text(weight: "bold")[Compound relations:] $a<=b <=> (a<b) or (a=b)$. A strict relation plus its equality case gives the corresponding non-strict one.
#v(1mm)
#text(weight: "bold")[Powers and roots:] $sqrt(a^2)=abs(a)$ for real a. The radical specifies the principal non-negative root; solving $x^2=a^2$ generally yields $x=plus.minus a$.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
