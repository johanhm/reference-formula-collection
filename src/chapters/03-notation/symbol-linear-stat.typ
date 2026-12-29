#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Vectors, Matrices & Probability", "03D", "Linear algebra · statistics · index notation")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "Vector marks and decorated letters extend scalar notation. Do not confuse a dot product with elementwise or matrix multiplication, or an expectation E with the existential quantifier ∃.")
#v(2mm)
#table(columns: (24mm, 52mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Name / meaning"), text(weight: "bold", "Read it / example")),
  text(size: 13pt, "aᵢ, Aᵢⱼ"), text("indexed element / matrix entry"), text("a₃ is component 3; A₂₃ is row 2, column 3."),
  text(size: 13pt, "v⃗ / bold v"), text("vector"), text("v=(3,4) represents two components in a specified basis."),
  text(size: 13pt, "v·w / ⟨v,w⟩"), text("dot or inner product"), text("(1,2)·(3,4)=11. Inner product generalizes this operation."),
  text(size: 13pt, "v×w"), text("cross product"), text("For a right-handed Cartesian basis, eₓ×eᵧ=e_z. Used in 3D."),
  text(size: 13pt, "⊗"), text("tensor / Kronecker product"), text("a⊗b has entries aᵢ bⱼ. For a=(1,2), b=(3,4), entries 3,4;6,8."),
  text(size: 13pt, "⊙"), text("elementwise product"), text("(1,2)⊙(3,4)=(3,8); not the dot product."),
  text(size: 13pt, "Aᵀ / A* / A†"), text("transpose / conjugate / adjoint"), text("Transpose swaps rows and columns; dagger is conjugate transpose here. * varies."),
  text(size: 13pt, "A⁻¹ / A⁺"), text("matrix inverse / pseudoinverse"), text("A A⁻¹=I for invertible square A. A⁺ is the Moore–Penrose pseudoinverse here."),
  text(size: 13pt, "det A / |A|"), text("determinant"), text("For a 2×2 matrix with rows (a,b), (c,d), det A=ad−bc."),
  text(size: 13pt, "tr A / rank A"), text("trace / rank"), text("tr is sum of diagonal entries; rank dimension of image."),
  text(size: 13pt, "λ, v"), text("eigenvalue, eigenvector"), text("A v=λv with v≠0; λ is scalar scaling of a particular direction."),
  text(size: 13pt, "⊥ / ∥"), text("perpendicular / parallel"), text("(1,0) ⊥ (0,1); (1,1) ∥ (2,2). ∥ can also mean parallel circuit."),
  text(size: 13pt, "δᵢⱼ"), text("Kronecker delta"), text("1 for i=j, 0 otherwise; identity matrix entries."),
  text(size: 13pt, "εᵢⱼₖ"), text("Levi-Civita symbol"), text("+1 for even permutations of (1,2,3), −1 for odd, 0 for repeated indices."),
  text(size: 13pt, "P(A), P(A|B)"), text("probability / conditional probability"), text("For P(B)>0, P(A|B)=P(A∩B)/P(B). Vertical bar means given."),
  text(size: 13pt, "E[X] / μ"), text("expectation / mean"), text("For equally likely X=1 or 3, E[X]=2. E is not the quantifier ∃."),
  text(size: 13pt, "Var(X) / σ²"), text("variance"), text("E[(X−E[X])²]. Standard deviation σ=√Var(X)."),
  text(size: 13pt, "Cov(X,Y) / ρ"), text("covariance / correlation"), text("Cov=E[(X−μₓ)(Y−μᵧ)]; ρ=Cov/(σₓσᵧ) if both σ>0."),
  text(size: 13pt, "x̄ / x̂"), text("sample mean / estimate"), text("For observations 2, 4, 6, x̄=4. Hat denotes an estimate or a unit vector by context."),
  text(size: 13pt, "X ∼ N(μ,σ²)"), text("is distributed as"), text("X has a normal distribution with mean μ and variance σ²."),
  text(size: 13pt, "H(X), I(X;Y)"), text("entropy / mutual information"), text("Fair coin entropy 1 bit (log base 2); I measures shared information.")
)

#v(2mm)
#text(weight: "bold")[Construct a matrix operation from scalar products:] for matrices $A$ ($m times n$) and $B$ ($n times p$),
$ (A B)_(i j)=sum_(k=1)^n A_(i k) B_(k j) $
Each entry is the dot product of a row and a column. For a row (1,2) and a column (3,4), the entry is 11.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
