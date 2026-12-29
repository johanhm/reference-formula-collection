#import "/src/style/page.typ": page-header, page-footer, sheet, panel
#page-header("REFERENCE APPENDICES", "Logic, Control & Software Symbols", "61B", "Gates · block diagrams · flowcharts · UML")
#sheet(
  panel("61B-01", "Logic elements",
    [Left: rectangular symbol of IEC 60617, "Graphical symbols for diagrams". Right: distinctive shape of IEEE 91, "Graphic Symbols for Logic Functions". A small circle means inversion.]),
  panel("61B-02", "Control block diagrams",
    [Signals flow along the arrows; each block states output divided by input. IEC 60050-351, "International Electrotechnical Vocabulary — Part 351: Control technology", defines the terms.]),
  panel("61B-03", "Flowcharts",
    [ISO 5807, "Information processing — Documentation symbols and conventions for data, program and system flowcharts, program network charts and system resources charts".]),
  panel("61B-04", "Unified Modeling Language (UML)",
    [Object Management Group UML 2, also ISO/IEC 19505, "Information technology — Object Management Group Unified Modeling Language (OMG UML)". Arrowheads carry the meaning.]),
)
#page-footer([Learning sheet of common symbols, redrawn. Boolean algebra: see 40B. Block diagram algebra: see 33A. Full titles: see 62.])
