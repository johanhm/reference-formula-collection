#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Logic, Sets & Axioms", "01A", "Definitions · logical structure · mathematical reasoning")
#set text(size: 10pt)
#set par(leading: 0.5em, spacing: 0.5mm)
#let section(title, content) = block(width: 100%, breakable: false, below: 4mm)[
 #text(size: 11pt, weight: "bold", title)
 #v(0.7mm)
 #line(length: 100%, stroke: .5pt)
 #v(1mm)
 #content
]
#let term(name, desc) = [#text(weight: "bold", name) — #desc #linebreak()]
#let set-diagram = [
  #align(center)[#box(width: 47mm, height: 23mm)[
    #place(dx: 4mm, dy: 2mm, circle(radius: 9mm, stroke: 0.8pt, fill: luma(235)))
    #place(dx: 17mm, dy: 2mm, circle(radius: 9mm, stroke: 0.8pt))
    #place(dx: 8mm, dy: 8mm, text(size: 9pt)[$A$])
    #place(dx: 28mm, dy: 8mm, text(size: 9pt)[$B$])
    #place(dx: 19mm, dy: 9mm, text(size: 7pt)[$A ∩ B$])
  ]]
]
#grid(columns:(1fr,1fr),gutter:5mm,
[
 #section("Axioms, definitions and proof", [
   #term("Axiom", "Premise assumed in a formal system; not proved inside that system.")
   #term("Definition", "Precise assignment of meaning to a symbol or concept.")
   #term("Theorem", "Statement deduced from axioms and earlier results by valid proof.")
   #term("Lemma", "Supporting theorem used in a proof.")
   #term("Corollary", "Result following directly from a theorem.")
   #term("Conjecture", "Claim proposed but not yet proved.")
   #term("Counterexample", "A valid instance that makes a universal claim false.")
   #v(2mm)
   #align(center)[$ "Axioms" arrow.r "Definitions" arrow.r "Proof" arrow.r "Theorem" $]
 ])
 #section("Propositional logic", [
   Let $P$ and $Q$ be propositions. $not P$ is negation; $P and Q$ conjunction; $P or Q$ disjunction; $P => Q$ implication.
   #v(1mm)
   #table(columns: (1fr,1fr,1fr,1fr,1fr),inset: 1mm,stroke: .35pt,align: center,
    [*$P$*],[*$Q$*],[$P and Q$],[$P or Q$],[$P => Q$],
    [T],[T],[T],[T],[T],
    [T],[F],[F],[T],[F],
    [F],[T],[F],[T],[T],
    [F],[F],[F],[F],[T])
   $P <=> Q$ means $P => Q$ and $Q => P$. \
   Contrapositive: $(P => Q) <=> (not Q => not P)$.
 ])
 #section("Logical identities", [
   $not(P and Q) <=> not P or not Q$ \
   $not(P or Q) <=> not P and not Q$ \
   $P and (Q or R) <=> (P and Q) or (P and R)$
   #v(1mm)
   Law of excluded middle: $P or not P$ is true in classical logic. Law of non-contradiction: $not(P and not P)$.
 ])
 #section("Proof methods", [
   #term("Direct proof", "Deduce the conclusion from the hypothesis.")
   #term("Contraposition", "Prove the logically equivalent contrapositive.")
   #term("Contradiction", "Assume the negation and derive an inconsistency.")
   #term("Induction", "Prove a base case, then prove the implication from case n to case n+1.")
   #align(center)[$ P(0) and (forall n in NN : (P(n)=>P(n+1))) $]
   #align(center)[$ => forall n in NN : P(n) $]
 ])
],[
 #section("Sets and membership", [
   #term("Set", "Collection of distinct objects, called elements.")
   $x in A$ means $x$ is an element of $A$; $A subset.eq B$ means every element of $A$ is in $B$. $emptyset$ is the empty set.
   #set-diagram
   $A ∪ B = {x | x in A or x in B}$ \
   $A ∩ B = {x | x in A and x in B}$ \
   $A ∖ B = {x | x in A and x ∉ B}$ 
 ])
 #section("Quantifiers", [
   Universal: $forall x in A : P(x)$ (all elements). \
   Existential: $exists x in A : P(x)$ (at least one). \
   Uniqueness: $exists! x in A : P(x)$ (exactly one).
   #v(1mm)
   $not (forall x : P(x)) <=> exists x : not P(x)$ \
   $not (exists x : P(x)) <=> forall x : not P(x)$
 ])
 #section("Number systems",[
   $NN$ natural numbers (here includes 0). \
   $ZZ$ integers; $QQ$ rational numbers. \
   $RR$ real numbers; $CC$ complex numbers.
   #v(1mm)
   #align(center)[$ NN subset ZZ subset QQ subset RR subset CC $]
   #v(1mm)
   Rational: $p/q$ for $p,q in ZZ$, $q!=0$. Irrational: a real number not in $QQ$.
 ])
 #section("Relations and mappings", [
   Cartesian product: $A times B={(a,b) | a in A, b in B}$. \
   Relation: a subset of $A times B$. Function $f: A -> B$ assigns exactly one output to each input. A bijection is both injective (distinct inputs have distinct outputs) and surjective (every element of the codomain is reached).
 ])
 #section("Selected real-field axioms", [
   For $a,b,c in RR$, addition and multiplication are closed, associative and commutative.
   #v(1mm)
   $a+0=a$; $a dot 1=a$; $0!=1$ (identities). \
   $a+(-a)=0$; $a a^(-1)=1$ if $a!=0$. \
   $a(b+c)=a b+a c$ (distributivity).
   #v(1mm)
   The real number system is additionally ordered and complete. For example, $a<b => a+c<b+c$ and $0<c => a c<b c$ if $a<b$. The least-upper-bound property states that every nonempty subset of $RR$ bounded above has a supremum in $RR$. These selected properties are not an exhaustive construction of the reals.
 ])
 ])
#v(2mm)
#section("Equality and order", [
  Equality is reflexive ($a=a$), symmetric ($a=b => b=a$), and transitive ($a=b and b=c => a=c$). Real order obeys trichotomy: exactly one of $a<b$, $a=b$, or $a>b$ holds. The non-strict order is antisymmetric: $a<=b and b<=a => a=b$.
])
#v(1fr)
#page-footer([Convention: truth values T/F. These are selected foundations, not an exhaustive axiom system.])
