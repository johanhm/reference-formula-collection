#import "../../style/page.typ": page-header, page-footer, card
#let fcard(n,title,formula,facts,fig,caption) = card(n,title,formula,facts,image("../../../assets/chapters/40/" + fig + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("COMPUTING","Discrete Math & Information","40","Counting · graphs · logic · coding")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 fcard("01", "Power sets", [$ abs(P(S))=2^n "for" abs(S)=n $], [Each of n distinct elements is either included or not. Empty set and whole set are subsets. Domain: finite n≥0.], "powerset", [Number of subsets versus size of base set]),
 fcard("02", "Permutations & combinations", [$ P(n,k)=(n!)/((n-k)!), quad binom(n,k)=n!/(k!(n-k)!) $], [Distinct objects, sampling without replacement; order matters for permutations but not combinations. Integers $0<=k<=n$.], "combinatorics", [Number of orderings versus selections of three]),
 fcard("03", "Graph degree", [$ sum_(v in V) deg(v)=2 abs(E) $], [For finite undirected graph, each edge contributes two endpoints; self-loop counts twice. Directed graph total in-degree equals total out-degree.], "graph", [Undirected graph; each edge counted twice]),
 fcard("04", "Boolean algebra", [$ A and (B or C)=(A and B) or (A and C) $], [For Boolean values 0 and 1, AND is multiplication, OR is max, NOT flips bits. De Morgan identities in chapter 01.], "boolean", [Two-input AND gate flow]),
 fcard("05", "Shannon entropy", [$ H(X)=-sum_i p_i log_2 p_i $], [Discrete distribution, $sum p_i=1$ and $0 log 0=0$ by limit. Entropy ≥0; for m equiprobable outcomes H=log₂m.], "entropy", [Binary entropy, maximum at p=½]),
 fcard("06", "Mutual information", [$ I(X;Y)=H(X)+H(Y)-H(X,Y) $], [Discrete jointly distributed variables; nonnegative, zero iff independent. Conditional entropy $H(X ∣ Y)=H(X,Y)-H(Y)$.], "information", [Information diagram: overlapping uncertainty]),
 fcard("07", "Hamming distance", [$ d_H (x,y)=sum_(i=1)^n 1_(x_i!=y_i) $], [Equal-length strings over same alphabet. Code with minimum distance d detects up to d−1 errors and corrects up to floor((d−1)/2).], "hamming", [Each unequal coordinate contributes one]),
 fcard("08", "Modular arithmetic", [$ a equiv b "mod" m <=> m divides a-b $], [Positive integer modulus m. Residues can be represented by 0 to m−1; preserve congruence under addition and multiplication.], "modulo", [Residue classes modulo 8]),
)
#page-footer([See chapter conditions and reference index; plotted examples are explanatory, not engineering design data.])
