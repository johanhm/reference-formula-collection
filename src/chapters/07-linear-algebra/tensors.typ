#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS","Tensors & Conditioning","07C","Index notation · transformations · engineering use")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#let g(n,t,f,d,p,caption) = card(n,t,f,d,image("../../../assets/chapters/07/"+p+".svg",width:100%,height:33mm,fit:"contain"),caption)
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("07.17","Index notation",[$ a_i b_i=sum_(i=1)^3 a_i b_i $],
[Einstein summation convention: a repeated index is summed; free indices label the result. In these cards, Cartesian orthonormal coordinates.],
[$delta_(i j)=1$ if $i=j$, else 0 (Kronecker delta).\
$delta_(i j)a_j=a_i$.\
Levi-Civita $epsilon_(i j k)$: +1 for even permutations of (1,2,3), –1 for odd, 0 if repeated.\
$(a times b)_i=epsilon_(i j k)a_j b_k$.]),
c("07.18","Tensor products and contractions",[$ (a ⊗ b)_(i j)=a_i b_j $],
[A tensor is a multilinear object with prescribed component transformation laws; order is the number of indices.],
[Dyadic product: $a ⊗ b$ is order two.\
Single contraction: $C_(i j)=A_(i k) B_(k j)$.\
Double contraction: $A : B=A_(i j) B_(i j)$ in real Euclidean coordinates.\
Trace $A_(i i)$, Frobenius norm $sqrt(A : A)$.]),
g("07.19","Second-order tensor transformation",[$ T'=Q T Q^T $],
[Passive coordinate transformation between orthonormal frames: $v'=Q v$ with $Q Q^T=I$. General nonorthogonal frames require covariant/contravariant distinctions.],"tensor",[Same vector and tensor components in rotated axes.]),
c("07.20","Symmetric and skew parts",[$ A=S+W, quad S=(A+A^T)/2 $],
[$W=(A-A^T)/2$. Every real square matrix has this unique decomposition.],
[$S^T=S$, $W^T=-W$.\
$W_(i i)=0$; $S:W=0$.\
In continuum mechanics, the symmetric part of velocity gradient is rate-of-deformation; its skew part is spin tensor.\
A symmetric 3×3 tensor has six independent entries.]),
c("07.21","Isotropic and deviatoric parts",[$ T=(tr(T)/3) I + T' $],
[Cartesian three-dimensional second-order tensor. $T'$ is traceless. Do not confuse apostrophe here with a derivative.],
[In stress analysis, $sigma_m=tr(sigma)/3$; deviatoric $s=sigma-sigma_m I$.\
$tr(s)=0$. Principal stresses are eigenvalues of symmetric Cauchy stress.\
Pressure convention often $p=-sigma_m$ (tension positive).]),
c("07.22","Tensor invariants",[$ I_1=tr(T), quad I_3=det(T) $],
[For a real second-order 3D tensor; invariant under similarity transforms, including rotated orthonormal coordinates.],
[$I_2=(tr(T)^2-tr(T^2))/2$.\
Characteristic polynomial: $det(lambda I-T)=lambda^3-I_1 lambda^2+I_2 lambda-I_3$.\
For symmetric tensor, the principal invariants are elementary symmetric polynomials in its three eigenvalues.]),
g("07.23","Condition number",[$ kappa_2 (A)=sigma_"max"/sigma_"min" $],
[For nonsingular square $A$; singular matrix has infinite condition number. Measures worst-case amplification of relative input error.],"condition",[Unit circle deformed by a poorly conditioned map.]),
c("07.24","Pseudoinverse and rank deficiency",[$ A^+=V Sigma^+ U^dagger $],
[For SVD, reciprocate nonzero singular values and transpose the diagonal shape. In finite precision select a tolerance.],
[$x=A^+ b$ minimizes residual norm and has minimum Euclidean norm among least-squares solutions.\
$A A^+$ projects onto column space; $A^+ A$ onto row space.\
Use tolerance relative to largest singular value and problem scale; small singular values amplify noise.])
)
#page-footer([See mechanics chapter 19 for stress/strain applications, chapter 14 for numerical linear algebra.])
