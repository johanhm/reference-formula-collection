#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("BUSINESS, PEOPLE & SAFETY", "Communication as a Signal Chain", "52A", "Encode · channel · noise · decode · feedback")
#sheet(
  wide-card("52A-01", "Talking to people, seen by an engineer", rows: 2,
    [$ "understood" = "sent" - "lost in noise" - "wrongly decoded" $],
    [What counts is the picture that arrives, not the words that were sent. The sender is responsible for the whole chain. The electronic terms are an analogy to remember the rules by, not a measured law of human behavior.],
    [An open loop without feedback cannot correct its error: the most common fault in projects.]),
  fig-card("52A-02", "Working memory",
    [$ "new items at once" approx 4 plus.minus 1 $],
    [Empirical finding for unfamiliar items without rehearsal; the older rule was 7 ± 2. Known patterns count as one item, so experts hold more. Group slides, menus and arguments; put the rest in writing.],
    [Same number of items, different order.]),
  fig-card("52A-03", "Choosing the channel",
    [$ "unclear or emotional" -> "talk", quad "clear fact" -> "write" $],
    [Talk to agree, then write down what was agreed: decision, owner, date. Never settle a conflict by e-mail. Tone and face are missing in text, so it is read colder than meant.],
    [Qualitative map.]),
  fig-card("52A-04", "Number of communication paths",
    [$ N = (n (n-1))/2 $],
    [Exact count of pairs among $n$ people. Twice the people means about four times the paths. Hence small teams, one contact person per group and one shared place for information.],
    [Every line can carry a misunderstanding.]),
  fig-card("52A-05", "Forgetting & repetition",
    [$ Q = 1.84 / ((log_10 t)^1.25 + 1.84) $],
    [We forget fast at first, then slowly. $Q$ is the share of study time saved when the same list is learned again after $t$ minutes. Repeating with days between slows forgetting. In projects: repeat the goal often.],
    [Dots: Ebbinghaus tested himself with nonsense syllables, 1885.]),
)
#page-footer([Shannon's capacity and coding theorems: see 40B. Guidance: ISO 24495-1 and ISO 10018, full titles in 62.])
