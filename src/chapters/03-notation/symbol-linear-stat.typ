#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Vectors, Matrices & Probability", "03D", "Linear algebra · index notation · statistics")
#set text(size: 11pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.95mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
Vectors and matrices are set in bold here; by hand, write an arrow or underline. The same sign can mean different products, so check the type of both factors first.
#v(1.5mm)
#table(columns: (34mm, 50mm, 1fr),
  table.header([Symbol], [Name], [How to read it · example]),
  [$v_i$, #h(1mm) $A_(i j)$], [element with index], [$v_3$ is the third component; $A_(23)$ stands in row 2, column 3.],
  [$bold(v)$, #h(1mm) $arrow(v)$], [vector], [$bold(v) = (3, 4)$ has the components 3 and 4 and the length 5.],
  [$bold(a) dot bold(b)$, #h(1mm) $chevron.l bold(a), bold(b) chevron.r$], [dot product, inner product], [$(1, 2) dot (3, 4) = 1 dot 3 + 2 dot 4 = 11$, a number.],
  [$bold(a) times bold(b)$], [cross product (3D only)], [$bold(e)_x times bold(e)_y = bold(e)_z$: a vector perpendicular to both (right-hand rule).],
  [$bold(a) times.o bold(b)$], [outer, tensor product], [All products $a_i b_j$ as a matrix. For matrices: Kronecker product.],
  [$bold(A) dot.o bold(B)$], [elementwise product], [$(1, 2) dot.o (3, 4) = (3, 8)$. In NumPy `A * B`, in MATLAB `A .* B`.],
  [$bold(A)^T$, #h(1mm) $bold(A)^dagger$], [transpose; adjoint], [$T$ swaps rows and columns; $dagger$ also takes the complex conjugate.],
  [$bold(A)^(-1)$, #h(1mm) $bold(A)^+$], [inverse; pseudoinverse], [$bold(A) bold(A)^(-1) = bold(I)$ for a regular square matrix. $bold(A)^+$ gives least squares.],
  [$det bold(A)$, #h(1mm) $abs(bold(A))$], [determinant], [$2 times 2$ with rows $(a, b)$ and $(c, d)$: $det bold(A) = a d - b c$.],
  [$"tr" bold(A)$, #h(1mm) $"rank" bold(A)$], [trace; rank], [Sum of the diagonal; number of independent rows (or columns).],
  [$bold(A) bold(v) = lambda bold(v)$], [eigenvalue and eigenvector], [$bold(v) != bold(0)$ keeps its direction and is only scaled by $lambda$.],
  [$bold(a) perp bold(b)$, #h(1mm) $bold(a) parallel bold(b)$], [perpendicular; parallel], [$(1, 0) perp (0, 1)$ and $(1, 1) parallel (2, 2)$. $R_1 parallel R_2$: resistors in parallel.],
  [$delta_(i j)$], [Kronecker delta], [1 if $i = j$, otherwise 0: the elements of the identity matrix.],
  [$epsilon_(i j k)$], [Levi-Civita symbol], [$+1$ for 123, 231, 312; $-1$ for 321, 213, 132; otherwise 0.],
  [$P(A)$, #h(1mm) $P(A | B)$], [probability; “of $A$ given $B$”], [$P(A | B) = P(A inter B)\/P(B)$ for $P(B) > 0$.],
  [$E[X]$, #h(1mm) $mu$], [expected value, mean], [Fair die: $E[X] = (1 + 2 + dots + 6)\/6 = 3.5$.],
  [$"Var"(X)$, #h(1mm) $sigma^2$], [variance], [$E[(X - mu)^2]$. The standard deviation $sigma$ has the same unit as $X$.],
  [$"Cov"(X, Y)$, #h(1mm) $rho$], [covariance; correlation], [$rho = "Cov"(X, Y)\/(sigma_X sigma_Y)$ lies between $-1$ and $+1$.],
  [$overline(x)$, #h(1mm) $s$], [sample mean; std. deviation], [Data 2, 4, 6: $overline(x) = 4$ and $s = 2$ (divided by $n - 1$).],
  [$X tilde cal(N)(mu, sigma^2)$], [is distributed as], [$X$ is normal with mean $mu$ and variance $sigma^2$ (not $sigma$).],
  [$H(X)$, #h(1mm) $I(X; Y)$], [entropy; mutual information], [A fair coin has 1 bit. $I$ is what $X$ and $Y$ tell about each other.],
)
#v(3mm)
#text(size: 11pt, weight: "bold")[Four ways to multiply] #h(2mm) with $bold(a) = (1, 2, 3)$ and $bold(b) = (4, 5, 6)$, and two $2 times 2$ matrices
#v(1.2mm)
#table(columns: (0.8fr, 1.35fr, 1.3fr, 1.35fr, 1.7fr), align: horizon + center,
  table.header([Dot], [Cross], [Elementwise], [Outer], [Matrix product]),
  [$bold(a) dot bold(b) = 32$], [$bold(a) times bold(b) = (-3, 6, -3)$], [$bold(a) dot.o bold(b) = (4, 10, 18)$],
  [$bold(a) times.o bold(b) = mat(4, 5, 6; 8, 10, 12; 12, 15, 18)$], [$mat(1, 2; 3, 4) mat(5, 6; 7, 8) = mat(19, 22; 43, 50)$],
)
#v(1.5mm)
*Matrix product:* $(bold(A) bold(B))_(i j) = sum_k A_(i k) B_(k j)$, row of $bold(A)$ times column of $bold(B)$; here $19 = 1 dot 5 + 2 dot 7$. $bold(A)$ needs as many columns as $bold(B)$ has rows, and in general $bold(A) bold(B) != bold(B) bold(A)$.
#v(3mm)
#text(size: 11pt, weight: "bold")[Population or sample?] #h(2mm) Greek letters for the true values, Latin letters for estimates from data
#v(1.2mm)
#table(columns: (1.2fr, 0.8fr, 0.8fr, 0.9fr, 1.2fr, 1fr, 1fr), align: horizon + center,
  table.header([], [Size], [Mean], [Variance], [Std. deviation], [Correlation], [Share]),
  [Population], [$N$], [$mu$], [$sigma^2$], [$sigma$], [$rho$], [$p$],
  [Sample], [$n$], [$overline(x)$], [$s^2$], [$s$], [$r$], [$hat(p)$],
)
#v(1fr)
#page-footer([Scalars, vectors and tensors as pictures: see 03A. Linear algebra: see 07. Probability and statistics: see 13. Information: see 40.])
