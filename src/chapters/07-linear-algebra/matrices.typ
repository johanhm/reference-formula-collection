#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Matrices & Factorizations","07B","Linear systems · spectral decomposition · least squares")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/07/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("07.09","Matrix operations",[$ (A B)_(i j)=sum_(k=1)^n A_(i k) B_(k j) $],
[$A$ is $m times n$, $B$ is $n times p$; product $m times p$. Generally $A B!=B A$.],
[$(A B)^T=B^T A^T$; $(A B)^dagger=B^dagger A^dagger$.\
$tr(A)=sum_i A_(i i)$ for square matrices.\
$tr(A B)=tr(B A)$ for conforming products.\
Identity $I$ has diagonal 1, off-diagonal 0.]),
g("07.10","Determinant and inverse",[$ det(mat(a,b;c,d))=a d-b c $],
[Signed area scale in 2D; signed volume scale in 3D. Inverse exists iff square matrix has nonzero determinant.],"det",[Linear map of square into parallelogram; area factor 2.]),
c("07.11","Rank and linear systems",[$ A x=b, quad dim ker A=n-"rank"(A) $],
[$A$ maps $RR^n$ to $RR^m$. Rank = dimension of image = number of independent columns.],
[Consistent iff $b$ belongs to column space.\
Unique solution iff consistent and $ker A={0}$.\
For nonsingular square $A$, $x=A^(-1)b$; solve by factorization, not explicit inverse.\
Row reduction: interchange, scale by nonzero scalar, add multiples of other rows.]),
g("07.12","Eigenvalues and eigenvectors",[$ A v=lambda v, quad det(A-lambda I)=0 $],
[$v!=0$; square matrix. Eigenvector directions are invariant; eigenvalue can be negative, zero or complex.],"eigen",[Diagonal map with eigenvalues 2 and 0.5.]),
c("07.13","Diagonalization",[$ A=V Lambda V^(-1) $],
[Requires full set of linearly independent eigenvectors (columns of $V$). Hermitian matrices admit orthonormal eigenbasis and real eigenvalues.],
[$A^k=V Lambda^k V^(-1)$ for nonnegative integers.\
$A$ symmetric (real): $A=Q Lambda Q^T$.\
Positive definite: $x^T A x>0$ for all nonzero real $x$ when $A$ symmetric; equivalent to all eigenvalues positive.]),
c("07.14","LU, QR and Cholesky",[$ P A=L U, quad A=Q R, quad A=L L^T $],
[LU with row pivoting; QR with orthonormal columns and upper triangular $R$; Cholesky for real symmetric positive definite $A$.],
[$P$ permutation; $L$ lower, $U$ upper triangular. LU solves repeated right-hand sides via substitution.\
QR is suitable for least squares with full column rank. Cholesky is efficient with SPD systems.\
Pivoting avoids division by zero and reduces numerical error.]),
g("07.15","Least squares",[$ hat(x)=arg min_x norm(A x-b)_2^2 $],
[Normal equations $A^T A hat(x)=A^T b$ (real); unique for full column rank. QR/SVD often preferable.],"least_squares",[Residuals on fitted line minimize squared vertical errors.]),
g("07.16","Singular value decomposition",[$ A=U Sigma V^dagger $],
[Any real/complex rectangular matrix; $U,V$ unitary, $Sigma$ rectangular diagonal with singular values $sigma_j>=0$ sorted descending.],"svd",[A maps unit circle to ellipse; radii are singular values.])
)
#page-footer([SVD gives pseudoinverse $A^+=V Sigma^+ U^dagger$; invert only nonzero singular values.])
