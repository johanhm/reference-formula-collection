#import "../../style/page.typ": page-header, page-footer, card
#page-header("FOUNDATIONS", "Relations, Maps & Proof", "01B", "Selected rules of inference and structure")
#let c(n,t,f,d,s) = card(n,t,f,d,block(width:100%,height:32mm,inset:1mm)[#set text(size:9pt); #s],[])
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
c("01.01","Implication and inference",[$ P, P=>Q quad therefore Q $],
[Modus ponens. Modus tollens: from $P=>Q$ and $not Q$, infer $not P$.],
[*Sufficient:* $P$ implies $Q$. *Necessary:* $Q$ is required for $P$. The converse $Q=>P$ is not generally equivalent.\
Example: $x>2$ implies $x>0$; $x>0$ does not imply $x>2$.]),
c("01.02","Quantifier order",[$ forall x exists y : P(x,y) $],
[Changing quantifier order changes the claim; a witness may depend on the universally quantified variable.],
[For real numbers, $forall x exists y : y>x$ is true (choose $y=x+1$). The swapped claim $exists y forall x : y>x$ is false.\
Negating a universal quantifier gives an existential quantifier with negated predicate.]),
c("01.03","Set operations and cardinality",[$ abs(A∪B)=abs(A)+abs(B)-abs(A∩B) $],
[Finite sets only. Complement $A^c=U∖A$ relative to universe $U$.],
[$(A∪B)^c=A^c∩B^c$\
$(A∩B)^c=A^c∪B^c$\
$cal(P)(A)={B | B subset.eq A}$ (power set).\
For finite $A$, $abs(cal(P)(A))=2^abs(A)$.]),
c("01.04","Relations and equivalence",[$ a tilde b quad <=> quad f(a)=f(b) $],
[An equivalence relation is reflexive, symmetric and transitive. The induced classes partition the set.],
[$[a]={b | b tilde a}$. Classes are disjoint or equal.\
Example: integers modulo $m>0$: $a tilde b$ iff $m$ divides $a-b$.\
A partial order is reflexive, antisymmetric and transitive; unlike a total order, comparability is not required.]),
c("01.05","Function composition and inverse",[$ (g compose f)(x)=g(f(x)) $],
[If $f:A->B$ and $g:B->C$, composition maps $A$ to $C$.],
[Identity $id_A (x)=x$. A bijection $f$ admits inverse $f^(-1)$ such that $f^(-1) compose f=id_A$, $f compose f^(-1)=id_B$.\
A function can be one-to-one without being onto. Restrict its codomain to its image to obtain an onto map.]),
c("01.06","Bounds and extrema",[$ sup A = "least upper bound" $],
[If nonempty $A subset.eq RR$ is bounded above, $sup A$ exists; analogously $inf A$ for a lower bound.],
[Example: $A=(0,1)$ has $inf A=0$, $sup A=1$, but no minimum or maximum.\
An extremum, if attained, is a member of the set. An upper bound need not be the least upper bound.]),
c("01.07","Induction and recursion",[$ P(0) and (forall n>=0:P(n)=>P(n+1)) $],
[Induction concludes $forall n in NN:P(n)$. Strong induction assumes all preceding cases.],
[Example: $sum_(k=1)^n k=n(n+1)/2$. Base: both sides zero at $n=0$. Step: add $n+1$ to obtain $(n+1)(n+2)/2$.\
Recursion specifies successive values; induction proves a property of them.]),
c("01.08","Counterexamples and existence",[$ not(forall x:P(x)) <=> exists x:not P(x) $],
[One valid counterexample disproves a universal claim; checking finitely many cases does not establish an infinite claim.],
[Example: $x^2>=x$ fails at $x=1/2$.\
Existence proof: exhibit a witness or infer its existence. Uniqueness proof: show any two witnesses must coincide.\
A proof by contradiction derives a contradiction from assuming the claim false.])
)
#page-footer([Classical first-order logic; see 01A for truth tables and selected real-field axioms.])
