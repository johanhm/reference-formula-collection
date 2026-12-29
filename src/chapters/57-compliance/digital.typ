#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("BUSINESS, PEOPLE & SAFETY", "Software, Data & Battery Rules", "57C", "Cybersecurity · vehicle software · AI · personal data · battery passport")
#sheet(
  wide-card("57C-01", "Digital product rules of the European Union",
    [$ "today: safe product" -> "also secure, repairable, explained" $],
    [Software is now treated like a machine part: it needs a risk analysis, a file, a CE mark and care after the sale. The General Data Protection Regulation has applied since 25 May 2018. Dates can move: check them for your project.],
    [First day of application, state of December 2026.]),
  fig-card("57C-02", "Cybersecurity of vehicles",
    [$ "risk" = "impact" times "ease of attack" $],
    [UN Regulation No. 155 asks for a cybersecurity management system, No. 156 for a software update management system. The authority audits the carmaker, who passes the duties on to suppliers (ISO/SAE 21434).],
    [Work continues after the sale.]),
  fig-card("57C-03", "Cyber Resilience Act",
    [$ T_"support" >= 5 thin "years, or the expected use" $],
    [For nearly all products with software. Duties: no known holes at the sale, no standard password, encryption, free security updates, list of all software parts (SBOM). Attacks must be reported quickly. Vehicles have their own rules.],
    [Reporting an attacked weakness; who checks the product.]),
  fig-card("57C-04", "Artificial intelligence: AI Act",
    [$ "duties" prop "risk for people" $],
    [The use decides, not the method. High risk needs risk management, good training data, records, human control and accuracy tests. Whoever sells a system under the own name has the duties of the maker.],
    [Four levels with examples.]),
  fig-card("57C-05", "Personal data in a project (GDPR)",
    [$ "fine" <= max(20 thin upright("M€"), thin 4% thin "of world sales") $],
    [Questions before the first line of code: which data, why, on what legal basis, who sees it, when is it deleted? High risk, such as tracking people, needs a written impact assessment first. Principles and 72-hour rule: see 55C.],
    [Roles and their connections.]),
  wide-card("57C-06", "Battery passport",
    [$ "state of health" = C_"now"/C_"rated" $],
    [Digital record behind a QR code, needed from 18 February 2027 for batteries of electric vehicles, e-bikes and scooters, and industrial batteries above 2 kWh. The company that sells the finished battery in the EU is responsible.],
    [Left: three levels of access. Right: minimum share of recycled metal in new batteries.]),
)
#page-footer([Encryption and passwords: see 39G. Open-source licenses: see 39F. Machine learning: see 47. Battery circuits and ratings: see 30. Full titles of all rules: see 62E.])
