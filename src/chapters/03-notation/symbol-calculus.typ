#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Functions & Calculus Signs", "03C", "Limits · differentiation · integration · vector operators")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "Composite calculus symbols often build on simpler ones: d is ordinary differentiation, ∂ is partial differentiation, ∇ combines spatial partial derivatives, and the integral accumulates contributions.")
#v(2mm)
#table(columns: (24mm, 52mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Name / meaning"), text(weight: "bold", "Read it / example")),
  text(size: 13pt, "f(x), f: A → B"), text("function / mapping"), text("f(x)=x². f: ℝ → ℝ names its domain and codomain."),
  text(size: 13pt, "g ∘ f"), text("composition"), text("f(x)=x+1, g(x)=2x ⇒ (g∘f)(3)=g(4)=8."),
  text(size: 13pt, "f⁻¹(x)"), text("inverse function"), text("If f(x)=2x+1, f⁻¹(y)=(y−1)/2. Not 1/f(x)."),
  text(size: 13pt, "x → a"), text("approaches (limit)"), text("x → 0 means x approaches 0, not necessarily equals 0."),
  text(size: 13pt, "lim"), text("limit"), text("lim as x→0 of sin(x)/x = 1 (radians)."),
  text(size: 13pt, "Δx"), text("finite increment"), text("x₂−x₁; a finite change. Greek capital Delta."),
  text(size: 13pt, "dx, dy"), text("differential"), text("First-order change: y=x² ⇒ dy=2x dx."),
  text(size: 13pt, "dy/dx, f′(x)"), text("ordinary derivative"), text("y=x² ⇒ dy/dx=2x; local slope at x=3 is 6."),
  text(size: 13pt, "∂f/∂x"), text("partial derivative"), text("f(x,y)=x²+y² ⇒ ∂f/∂x=2x, holding y fixed."),
  text(size: 13pt, "d²y/dx², f″"), text("second derivative"), text("If y=x³, y′=3x² and y″=6x."),
  text(size: 13pt, "ẋ, ẍ"), text("time derivatives"), text("Position x(t)=t² ⇒ ẋ=2t and ẍ=2. Dots denote time derivatives by convention."),
  text(size: 13pt, "∫ f(x) dx"), text("indefinite integral"), text("∫ 2x dx = x² + C. A family of antiderivatives."),
  text(size: 13pt, "∫ₐᵇ f(x) dx"), text("definite integral"), text("∫₀² x dx = 2, signed area above minus below x-axis."),
  text(size: 13pt, "∬ / ∭"), text("double / triple integral"), text("∬ over a rectangle of 1 dA gives its area; ∭ 1 dV gives volume."),
  text(size: 13pt, "∮"), text("closed line integral"), text("The circle on the integral indicates a closed integration path."),
  text(size: 13pt, "∑ / ∏"), text("summation / product"), text("∑ from k=1 to 3 of k = 6; ∏ from k=1 to 4 of k = 24."),
  text(size: 13pt, "∇f"), text("gradient (nabla)"), text("f=x²+y² ⇒ ∇f=(2x,2y); direction of greatest increase."),
  text(size: 13pt, "∇·v / ∇×v"), text("divergence / curl"), text("v=(x,y,z) ⇒ ∇·v=3, ∇×v=0; dot/cross are vector products."),
  text(size: 13pt, "∇²f"), text("Laplacian"), text("∇·∇f = sum of pure second spatial partial derivatives in Cartesian coordinates."),
  text(size: 13pt, "δx / δF"), text("variation or small change"), text("δ signals a variation, e.g. changing an entire trial path; meaning defined locally."),
  text(size: 13pt, "O(g), o(g)"), text("big-O / little-o"), text("As n→∞, 3n+2=O(n); n=o(n²). Big-O is a bound, not exact equality.")
)

#v(2mm)
#text(weight: "bold")[Derivation of the Laplacian in Cartesian coordinates:]
$ nabla f=(partial f/partial x,partial f/partial y,partial f/partial z) $
$ nabla dot nabla f=partial^2 f/partial x^2+partial^2 f/partial y^2+partial^2 f/partial z^2 $
The dot joins gradient with divergence. For $f=x^2+y^2+z^2$, the result is 6. Coordinates that are not Cartesian require metric factors.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
