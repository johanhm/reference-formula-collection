// The same currency identities drive both the profiles and the reverse index.
#import "/src/style/page.typ": page-style, page-header, page-footer
#import "nordic.typ": countries, currencies, flag, source
#show: page-style
#set document(title: "Currencies · Nordic selection")
#set text(lang: "en", size: 10pt)
#let list-one = "https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html"
#let issues = (
  DKK: ("Danmarks Nationalbank", "https://www.nationalbanken.dk/en/what-we-do/notes-and-coins/danish-coins-today", "½   1   2   5   10   20"),
  EUR: ("Eurosystem", "https://www.ecb.europa.eu/euro/coins/html/index.en.html", "1, 2, 5, 10, 20, 50 cents   €1   €2"),
  ISK: ("Central Bank of Iceland", "https://cb.is/payments/banknotes-and-coin/", "1   5   10   50   100"),
  NOK: ("Norges Bank", "https://www.norges-bank.no/en/topics/notes-and-coins/legal-tender-notes-coins", "1   5   10   20"),
  SEK: ("Sveriges Riksbank", "https://www.riksbank.se/en-gb/payments--cash/notes--coins/coins/valid-coins/", "1   2   5   10"),
)
#let heading(title, sub) = [
  #grid(columns:(1fr,auto), align: bottom, text(size: 14pt,weight:"bold", title), text(size:9pt, style:"italic", sub))
  #v(1.8mm)
  #line(length:100%,stroke:.8pt)
]
#let table-style = (stroke: (x, y) => (bottom: if y == 0 {.6pt} else {.3pt + luma(150)}), inset: (x: 1.7mm, y: 2.65mm))
#page-header("ATTACHMENTS", "Currencies", "ECO04 / TAB07", [Nordic selection · Six places · Five currencies])
#v(4.5mm)
#heading("By currency", [ISO 4217 · List One · 17 September 2026])
#table(..table-style, columns:(20mm, 1fr, 24mm, 27mm, 57mm),
  align:(left, left, center, center, left),
  [*Code*], [*Currency*], [*Numeric*], [*Minor digits*], [*Used in this selection*],
  ..currencies.pairs().map(((key, c)) => (
    text(size:12pt, weight:"bold",key), c.name, c.number, str(c.digits),
    countries.filter(p => p.money == key).map(p => p.name).join(", "))).flatten())
#v(3mm)
*Minor digits* give the decimal places in the ISO currency unit. The smallest circulating coin can be worth more than the smallest accounting unit. Always keep all three digits of a numeric code, including leading zeros.
#v(1fr)
#heading("By country or territory", [ISO 3166-1 · UN M49 · ISO 4217])
#table(..table-style, columns:(24mm, 1fr, 21mm, 21mm, 23mm, 27mm),
  align: (center+horizon, left+horizon, center+horizon, center+horizon, center+horizon, right+horizon),
  [*Flag*], [*Place*], [*Alpha-2*], [*Alpha-3*], [*M49*], [*Currency*],
  ..countries.map(p => (flag(p, 6.5mm), strong(p.name), p.iso, p.code, p.number, strong(p.money))).flatten())
#v(3mm)
*Two flags, one currency.* #link("https://www.nationalbanken.dk/en/what-we-do/notes-and-coins/faroese-banknote-series")[The Faroe Islands have a distinct series of banknotes and use the same coins as Denmark. Both entries point to the Danish krone.] Country and currency codes identify different things even when the numbers happen to match.
#v(1fr)
#heading("Cash in circulation", [Selected standard coins · Values in the named currency])
#table(..table-style, columns:(20mm, 66mm, 1fr),
  [*Code*], [*Monetary authority*], [*Coin denominations*],
  ..currencies.keys().map(k => {
    let (bank, url, coins) = issues.at(k)
    (strong(k), link(url,bank), coins.replace("   ", "    ·    "))
  }).flatten())
#v(3mm)
#link("https://www.ecb.europa.eu/euro/cash_strategy/issuance/html/index.en.html")[*The euro.* National central banks put banknotes into circulation. Euro area countries issue the coins. A common face shows the value, while the other face carries a national design.] The country on the coin need not be the country where it is spent.
#v(1fr)
#page-footer([#link(list-one)[SIX · ISO 4217 Maintenance Agency]  /  #link(source.codes)[UN Statistics Division]  /  Select a monetary authority for its coin reference. See Countries.pdf for profiles.])
