#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Logic & Set Symbols", "01C", "How to read mathematical statements")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "A sign represents an operation, relation, or quantifier. In logic, a diagonal slash often negates a relation, and a double arrow expresses both directions. The turned A and reversed E are different from ordinary letters.")
#v(2mm)
#table(columns: (24mm, 52mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Symbol"), text(weight: "bold", "Name / meaning"), text(weight: "bold", "Read it / example")),
  text(size: 13pt, "¬P"), text("not P (negation)"), text("If P: 3 > 2, then ¬P is false. Negation reverses truth."),
  text(size: 13pt, "P ∧ Q"), text("P and Q (conjunction)"), text("True only when both P and Q are true."),
  text(size: 13pt, "P ∨ Q"), text("P or Q (inclusive disjunction)"), text("True if at least one is true, including both."),
  text(size: 13pt, "P ⊕ Q"), text("exclusive or (XOR)"), text("True when exactly one is true. Not the same as ∨."),
  text(size: 13pt, "P ⇒ Q"), text("P implies Q"), text("x > 2 ⇒ x > 0. Q is necessary for P; P is sufficient for Q."),
  text(size: 13pt, "P ⇔ Q"), text("if and only if (equivalence)"), text("n is even ⇔ n = 2k for some integer k. Requires both implications."),
  text(size: 13pt, "∀"), text("for every / universal quantifier"), text("∀ x ∈ ℝ: x² ≥ 0. Think of a turned A for “all”."),
  text(size: 13pt, "∃"), text("there exists / existential quantifier"), text("∃ x ∈ ℝ: x² = 4. Think of a reversed E for “exists”."),
  text(size: 13pt, "∄"), text("there does not exist"), text("A crossed-out ∃: ∄ x ∈ ℝ: x² = −1."),
  text(size: 13pt, "∃!"), text("there exists exactly one"), text("∃! x ∈ ℝ: x + 3 = 7; the only witness is 4."),
  text(size: 13pt, "∈ / ∉"), text("is / is not an element of"), text("2 ∈ {1, 2, 3}, but 4 ∉ {1, 2, 3}. Slash negates ∈."),
  text(size: 13pt, "⊆ / ⊂"), text("subset / proper subset"), text("{1} ⊆ {1, 2}. We use ⊂ for strict inclusion; some authors use it non-strictly."),
  text(size: 13pt, "⊇ / ⊃"), text("superset / proper superset"), text("{1, 2} ⊇ {1}; direction is opposite to ⊆. Strictness as above."),
  text(size: 13pt, "⊄ / ⊈"), text("not a proper subset / not a subset"), text("{1, 4} ⊈ {1, 2}; the diagonal stroke negates the relation."),
  text(size: 13pt, "∪"), text("union (logical OR)"), text("{1, 2} ∪ {2, 3} = {1, 2, 3}. x ∈ A ∪ B ⇔ x ∈ A ∨ x ∈ B."),
  text(size: 13pt, "∩"), text("intersection (logical AND)"), text("{1, 2} ∩ {2, 3} = {2}; membership requires both."),
  text(size: 13pt, "∖ / Aᶜ"), text("difference / complement"), text("{1, 2} ∖ {2, 3} = {1}. Complement Aᶜ = U ∖ A, with universe U."),
  text(size: 13pt, "∅"), text("empty set"), text("No elements; ∅ ⊆ A for any set A. Not the number 0."),
  text(size: 13pt, "{x | P(x)}"), text("set-builder notation"), text("{x ∈ ℤ | x > 0}: positive integers; | reads “such that”."),
  text(size: 13pt, "|A| / ℘(A)"), text("cardinality / power set"), text("If A = {a,b}, |A| = 2 and ℘(A) = {∅,{a},{b},{a,b}}."),
  text(size: 13pt, "×"), text("Cartesian product of sets"), text("{1,2} × {a} = {(1,a),(2,a)}. Ordered pairs, not multiplication numbers."),
  text(size: 13pt, "∴ / ∵"), text("therefore / because"), text("P and P ⇒ Q, ∴ Q. These marks organize an argument, not operations."),
  text(size: 13pt, "⊢ / ⊨"), text("provable / logically entailed"), text("Γ ⊢ P means a formal proof from Γ; Γ ⊨ P means P holds in every model of Γ.")
)

#v(2mm)
#text(weight: "bold")[Read a composite statement]
$ forall x in RR : (x>2 => x>0) $
For every real number x, if x exceeds 2, then x is positive. Negating the entire claim yields $exists x in RR : (x>2 and not(x>0))$, which is false. Replace the universal quantifier by an existential and negate the implication.
#v(1mm)
#text(weight: "bold")[De Morgan from simpler signs:] $not(P and Q) <=> not P or not Q$. Negation changes AND to OR when pushed through the brackets.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
