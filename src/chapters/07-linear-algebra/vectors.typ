#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Vectors & Linear Spaces","07A","Euclidean operations · orthogonality · basis")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/07/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
g("07.01","Vector addition",[$ bold(a)+bold(b)=(a_i+b_i)_(i=1)^n $],
[Components in the same basis. Scalar multiplication changes magnitude and reverses direction if scalar is negative.],"addition",[Parallelogram rule; resultant diagonal.]),
g("07.02","Dot product and norm",[$ bold(a) dot bold(b)=sum_(i=1)^n a_i b_i=norm(a)norm(b)cos theta $],
[Real Euclidean orthonormal basis; $norm(a)=sqrt(a dot a)$. Orthogonality: $a dot b=0$.],"projection",[Dot product measures the parallel component.]),
g("07.03","Projection",[$ "proj"_b a=(a dot b)/(b dot b) b $],
[Real Euclidean vectors, $b!=0$. Residual $a-"proj"_b a$ is perpendicular to $b$.],"projection",[Orthogonal component shown dashed.]),
c("07.04","Cross product",[$ (a times b)_i=epsilon_(i j k)a_j b_k $],
[$a,b in RR^3$ in right-handed orthonormal coordinates. Result normal by right-hand rule; magnitude $norm(a)norm(b) abs(sin theta)$.],
[Components: $(a_2 b_3-a_3 b_2, a_3 b_1-a_1 b_3, a_1 b_2-a_2 b_1)^T$.\
Area of parallelogram $norm(a times b)$.\
Scalar triple product $a dot (b times c)=det(a,b,c)$ gives signed oriented volume.\
$a times (b times c)=b(a dot c)-c(a dot b)$.\
Noncommutative: $a times b=-(b times a)$.]),
c("07.05","Span, basis and dimension",[$ "span"(v_1,dots,v_k)={sum_(j=1)^k c_j v_j} $],
[Span consists of all linear combinations over the field of the vector space.],
[Independence: $sum_j c_j v_j=0$ implies all $c_j=0$.\
A basis is independent and spans the space. Dimension is number of basis vectors (finite spaces).\
Coordinates depend on basis, not the underlying vector.]),
g("07.06","Basis transformations",[$ x_"old"=B x_"new" $],
[Columns of nonsingular $B$ are new basis vectors in old coordinates; $x_"new"=B^(-1)x_"old"$.],"basis",[Same vector, two coordinate systems.]),
c("07.07","Inner products and inequalities",[$ abs(⟨ u,v ⟩)<=norm(u)norm(v) $],
[Cauchy–Schwarz for an inner-product norm. Here complex inner product $⟨ u,v ⟩=u^dagger v$.],
[$norm(u+v)<=norm(u)+norm(v)$ (triangle).\
$norm(u)_1=sum_i abs(u_i)$; $norm(u)_infinity=max_i abs(u_i)$.\
$norm(u)_2=sqrt(u^dagger u)$.\
Equality in Cauchy–Schwarz iff linearly dependent.]),
c("07.08","Gram–Schmidt orthonormalization",[$ w_k=v_k-sum_(j<k) (q_j^dagger v_k)q_j $],
[Independent input columns in an inner-product space; normalize $q_k=w_k/norm(w_k)$.],
[Produces orthonormal $q_k$ spanning the same successive subspaces.\
Modified Gram–Schmidt or Householder QR is preferable for numerical stability.\
If a residual is zero, the input column is linearly dependent; don't divide by zero.])
)
#page-footer([Unless stated otherwise, vectors are columns in a real Euclidean orthonormal basis.])
