#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("BUSINESS, PEOPLE & SAFETY", "Compliance & Approval", "57A", "From rule to product · self-declaration · proof · audits · markets")
#sheet(
  wide-card("57A-01", "The way to a product that may be sold",
    [$ "compliance" = "rules met" + "proof" $],
    [Compliance means: the product meets all laws of its market and you can prove it. Laws are mandatory. Standards are voluntary, but a law or a customer contract can make them mandatory, and they are the easiest proof.],
    [Collecting the rules late is expensive: a new housing or circuit board costs months.]),
  wide-card("57A-02", "Which rule for which product?",
    [$ "rules" = f("product", "use", "market") $],
    [Go through the columns with your product. Several rules can apply at once, and all must be met before the CE mark is allowed. REACH, the EU rule for chemicals, applies to everything made of material. Full titles: see 62E.],
    [Black: applies. White: applies in some cases. Main rules, simplified; state of December 2026.]),
  fig-card("57A-03", "Declare yourself or ask a test body?",
    [$ "risk" arrow.t quad => quad "outside control" arrow.t $],
    [For most products the maker declares conformity alone: test, write, sign, mark. CE is therefore a promise of the maker, not a quality seal. For higher risks a notified body, named by the state, checks design, production or both.],
    [Three ways, from low to high risk.]),
  fig-card("57A-04", "Technical file & declaration",
    [$ "no file" = "no proof" $],
    [The declaration of conformity is one page: product, laws, standards with year, place, date, signature. Behind it stands the technical file. An authority may ask for it for 10 years after the last sale, so store it safely.],
    [Contents of the file.]),
  fig-card("57A-05", "Audits: what is checked?",
    [$ P_"found" = 1 - (1 - p)^n $],
    [Auditors ask: is it planned, is it done, does it work, can you show it? $p$ share of faulty records, $n$ samples: at 5% faults, 59 samples find one with 95%. A major finding blocks the certificate until it is solved.],
    [Certification cycle of three years.]),
  fig-card("57A-06", "Other markets",
    [$ "one product" != "one approval" $],
    [Plan the markets before the design: voltages, radio bands and labels differ. FMVSS: vehicle safety rules, FCC: radio rules of the USA. Check export control too: some chips, encryption and sensors need a license.],
    [Usual ways, simplified; check before selling.]),
)
#page-footer([Safety of machines, explosion protection and dangerous goods: see 58. Liability: see 55C. Quality tools in the supply chain: see 30R8. No legal advice.])
