#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "Logic & Set Symbols", "01C", "How to read mathematical statements")
#set text(size: 10.6pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.9mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#v(1.5mm)
A slash through a symbol negates it. A double arrow means that both directions hold. The turned A stands for “*A*\ll” and the reversed E for “*E*\xists”.
#v(1.5mm)
#table(columns: (33mm, 52mm, 1fr),
  table.header([Symbol], [Name], [How to read it · example]),
  [$not P$], [not $P$ (negation)], [True exactly when $P$ is false. If $P$ is “$3 > 2$”, then $not P$ is false.],
  [$P and Q$], [$P$ and $Q$ (conjunction)], [True only when both are true.],
  [$P or Q$], [$P$ or $Q$ (disjunction)], [True when at least one is true. Both may be true.],
  [$P xor Q$], [exclusive or (XOR)], [True when exactly one of the two is true.],
  [$P => Q$], [$P$ implies $Q$; if $P$, then $Q$], [$x > 2 => x > 0$. $P$ is sufficient for $Q$; $Q$ is necessary for $P$.],
  [$P <=> Q$], [$P$ if and only if $Q$ (iff)], [$n$ is even $<=>$ $n = 2k$ for some integer $k$. Both implications hold.],
  [$forall$], [for all, for every], [$forall x in RR : x^2 >= 0$. Every real number has a square of at least zero.],
  [$exists$, #h(1mm) $exists.not$], [there exists; there is no], [$exists x in RR : x^2 = 4$ is true; $exists.not x in RR : x^2 = -1$ is true as well.],
  [$exists!$], [there is exactly one], [$exists! x in RR : x + 3 = 7$, namely $x = 4$.],
  [$x in A$, #h(1mm) $x in.not A$], [is, is not an element of], [$2 in {1, 2, 3}$ but $4 in.not {1, 2, 3}$.],
  [$A subset.eq B$, #h(1mm) $A subset B$], [subset; proper subset], [${1} subset.eq {1, 2}$. Here $subset$ excludes $A = B$; some authors allow it.],
  [$A supset.eq B$, #h(1mm) $A supset B$], [superset; proper superset], [${1, 2} supset.eq {1}$. Same as $B subset.eq A$ and $B subset A$.],
  [$A subset.eq.not B$], [not a subset of], [${1, 4} subset.eq.not {1, 2}$, because 4 is missing on the right.],
  [$A union B$], [union: in $A$ or in $B$], [${1, 2} union {2, 3} = {1, 2, 3}$. An element is never listed twice.],
  [$A inter B$], [intersection: in both], [${1, 2} inter {2, 3} = {2}$. Disjoint sets have an empty intersection.],
  [$A without B$, #h(1mm) $A^c$], [difference; complement], [${1, 2} without {2, 3} = {1}$. $A^c = U without A$ needs a stated universe $U$.],
  [$emptyset$ #h(1mm) or #h(1mm) ${}$], [empty set], [Has no elements. $emptyset subset.eq A$ for every $A$. It is not the number 0.],
  [${x in A | P(x)}$], [set of all $x$ in $A$ such that …], [${x in ZZ | x > 0}$ is the set of positive integers.],
  [$abs(A)$, #h(1mm) $cal(P)(A)$], [number of elements; power set], [$A = {a, b}$: $abs(A) = 2$ and $cal(P)(A) = {emptyset, {a}, {b}, {a, b}}$.],
  [$A times B$], [Cartesian product], [${1, 2} times {a} = {(1, a), (2, a)}$, the set of all ordered pairs.],
  [$therefore$, #h(1mm) $because$], [therefore; because], [$P$ and $P => Q$, $therefore$ $Q$. Marks for the steps of an argument.],
  [$Gamma tack.r P$, #h(1mm) $Gamma tack.r.double P$], [provable from; follows from], [$tack.r$: a formal proof from $Gamma$ exists. $tack.r.double$: $P$ is true whenever $Gamma$ is.],
)
#v(3mm)
#text(size: 11pt, weight: "bold")[One operation in logic, sets, hardware and code]
#v(1mm)
#show raw: set text(size: 9.6pt)
#table(columns: (1.05fr, 1fr, 1fr, 1fr, 1.55fr, 1.35fr, 1.5fr), align: horizon,
  table.header([Operation], [Logic], [Sets], [Boolean], [Output is 1 when], [C, C++], [Python]),
  [NOT], [$not P$], [$A^c$], [$overline(P)$], [the input is 0], [`!p`], [`not p`],
  [AND], [$P and Q$], [$A inter B$], [$P dot Q$], [both inputs are 1], [`p && q`], [`p and q`],
  [OR], [$P or Q$], [$A union B$], [$P + Q$], [at least one is 1], [`p || q`], [`p or q`],
  [XOR], [$P xor Q$], [$A triangle.t.small B$], [$P xor Q$], [the inputs differ], [`p != q`], [`p != q`],
  [NAND], [$not(P and Q)$], [$(A inter B)^c$], [$overline(P dot Q)$], [not both are 1], [`!(p && q)`], [`not (p and q)`],
  [NOR], [$not(P or Q)$], [$(A union B)^c$], [$overline(P + Q)$], [both inputs are 0], [`!(p || q)`], [`not (p or q)`],
)
#v(3mm)
#text(size: 11pt, weight: "bold")[Rules of Boolean algebra]
#v(1mm)
#table(columns: (0.6fr, 1fr, 1fr, 1fr, 1fr, 2.1fr, 1.45fr), align: horizon,
  table.header([Rule], [Neutral], [Dominant], [Repeated], [Opposite], [Distribution], [Absorption]),
  [AND], [$P dot 1 = P$], [$P dot 0 = 0$], [$P dot P = P$], [$P dot overline(P) = 0$], [$P (Q + R) = P Q + P R$], [$P (P + Q) = P$],
  [OR], [$P + 0 = P$], [$P + 1 = 1$], [$P + P = P$], [$P + overline(P) = 1$], [$P + Q R = (P + Q)(P + R)$], [$P + P Q = P$],
)
#v(2mm)
*In code*, the table of operations holds for true/false values. The bitwise operators `~`, `&`, `|`, `^` act on each bit of an integer separately. \
*Reading a full statement:* $forall x in RR : (x > 2 => x > 0)$ is read “for every real number $x$: if $x$ is greater than 2, then $x$ is positive”. Its negation is $exists x in RR : (x > 2 and x <= 0)$, which is false.
#v(1fr)
#page-footer([Truth tables and set diagrams: see 01A. Inference, functions and proof: see 01B. Gate symbols: see 61B.])
