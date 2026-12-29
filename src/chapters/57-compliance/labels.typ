#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("BUSINESS, PEOPLE & SAFETY", "Part Numbers & Labels", "57D", "Numbering · revision · traceability · nameplate · bar codes")
#sheet(
  wide-card("57D-01", "Two ways to number parts",
    [$ N = 10^n quad "numbers with" n "digits" $],
    [A part number names one kind of part, for ever: never reuse it. Use 7 to 10 digits. Avoid leading zeros and forms like 12E5, because spreadsheets change them, and the letters I, O, Q and S, which look like 1, 0 and 5.],
    [Many companies mix: number without meaning, plus a readable name.]),
  fig-card("57D-02", "New revision or new number?",
    [$ "same number" <=> "same form, fit, function" $],
    [Form: shape and look. Fit: connection to neighbors. Function: what it does. If a mechanic can take the old or the new part from the same box without thinking, only the revision changes. If not, give a new number.],
    [Decision for every change.]),
  fig-card("57D-03", "Which number is what?",
    [$ "part number" + "serial number" = "one unique piece" $],
    [Traceability: from a broken piece back to its batch, material and test data, and forward to all sisters. The smaller the batch in your records, the cheaper the recall. Software has a part number and a version too (39F).],
    [Six numbers that people mix up.]),
  wide-card("57D-04", "A nameplate explained",
    [$ h_"letter" >= "distance"/200 $],
    [Visible, readable and permanent for the whole life. Usual test: rub 15 s with water, then 15 s with solvent. Outside or near oil use laser marking or metal plates. If the part is too small, print on package and paper.],
    [Invented example; the square code is real and can be scanned.]),
  fig-card("57D-05", "What must be on the label?",
    [$ "label" = "who" + "what" + "limits" + "marks" $],
    [The law of the product decides, then the customer: carmakers add their own part number, supplier code and test status. Use symbols of ISO 7010 and IEC 60417 instead of text where possible; warnings need the language of the user.],
    [Main points in the European Union, simplified.]),
  fig-card("57D-06", "Bar codes & check digit",
    [$ c = (-sum_i w_i d_i) mod 10, quad w = 1, 3, 1, 3 ... $],
    [The check digit finds every single wrong digit and most swapped neighbors. Data Matrix is usual on small parts, QR for people with phones, Code 128 on boxes. Keep a white border and also print the text below.],
    [Example with a number for internal use.]),
)
#page-footer([Drawings and title blocks: see 61C. Version numbers of software: see 39F. Dangerous goods labels: see 58C. Bill of materials and stock: see 51B.])
