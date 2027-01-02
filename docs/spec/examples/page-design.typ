// How the pages look. This file decides the layout when other samples differ.
// 1 cards today and after, 2 cards without a formula, 3 learning paths, 4 countries
#import "/src/style/page.typ": fig-card, fitted-formula, page-footer, page-header, page-style
#show: page-style

// ---------------------------------------------------------------- the card
#let gray = luma(90)
// One closing note, only when it earns its place.
#let note(kind, body) = {
  set text(size: 8.15pt)
  if kind == "Safety" {
    grid(columns: (auto, 1fr), column-gutter: 1.8mm, align: (center + horizon, left + horizon),
      box(fill: black, inset: (x: 1.3mm, y: 0.95mm), text(fill: white, size: 7.4pt, weight: "bold", tracking: .5pt)[SAFETY]), body)
  } else [#text(weight: "bold", kind) #h(0.6mm) #body]
}
#let card2(id, title, formula, idea, facts, picture, origin: none, caption: none, closing: none) = block(width: 100%, height: 65.8mm, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 0mm))[
  #grid(columns: (1fr, auto), align: (left + bottom, right + bottom), text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: gray)[#if origin != none [#origin #h(1.6mm)] #id])
  #v(0.65mm) #line(length: 100%, stroke: 0.5pt + black) #v(0.8mm)
  #block(width: 100%, height: 12.5mm, inset: 0pt, align(horizon, fitted-formula(formula)))
  #block(width: 100%, height: 11.6mm, inset: 0pt)[#set text(size: 8.15pt); #if idea != none { text(weight: "bold", idea) } #facts]
  #align(center, image("page-design/" + picture, width: 100%))
  #if caption != none { v(.6mm); align(center, text(size: 7.2pt, style: "italic", caption)) }
  #if closing != none { v(.9mm); closing }
]

// ---------------------------------------------------------------- 1 now and after
#let head(t, s) = pad(x: 1.8mm)[#text(size: 13pt, weight: "bold", t) #h(1.5mm) #text(size: 8.3pt, s)]
#grid(columns: (1fr, 1fr), column-gutter: 2mm, head("Now", "as printed today"), head("After", "same size, same look, easier to take in"))
#v(1.2mm) #line(length: 100%, stroke: 1.05pt + black) #v(.4mm)
#grid(columns: (1fr, 1fr), column-gutter: 2mm,
  fig-card("24A-03", "Buoyancy & floating",
    [$ F_B = rho_f g V_"disp", quad V_"disp"/V = rho_s/rho_f $],
    [The upward force equals the weight of the displaced fluid (Archimedes). A floating body sinks in until the weights balance: ice in sea water to 89%. It is stable if the metacenter $M$ lies above the center of gravity $G$.],
    [Tilting moves the center of buoyancy $B$ sideways and turns the body back.]),
  card2("24A-03", "Buoyancy & floating", origin: [Archimedes, 3rd century BC],
    [$ F_B = rho_f g V_"disp", quad V_"disp"/V = rho_s/rho_f $],
    [The push upward equals the weight of the fluid pushed away.],
    [A body floats where this push carries its weight. $rho_f$ fluid, $rho_s$ mean density of the body [kg/m³]. Stable if metacenter $M$ is above center of gravity $G$.],
    "after-buoyancy.svg",
    closing: note("Trivia")[Ships have a separate load mark for fresh water, where they lie deeper.]),
  fig-card("07B-05", "Eigenvalues & eigenvectors",
    [$ A bold(v) = lambda bold(v) quad (bold(v) != 0), quad det(A - lambda I) = 0 $],
    [An eigenvector keeps its direction; $lambda$ is its stretch and can be negative or complex (rotation). For 2 × 2: $lambda = t\/2 plus.minus sqrt(t^2\/4 - d)$ with trace $t$ and determinant $d$. Gives natural frequencies, principal stresses and stability.],
    [$A$ with rows (1.5, 0.5) and (0.5, 1.5). Thick arrows only change length.]),
  card2("07B-05", "Eigenvalues & eigenvectors", origin: [named by Hilbert, 1904],
    [$ A bold(v) = lambda bold(v) quad (bold(v) != 0), quad det(A - lambda I) = 0 $],
    [An eigenvector keeps its line, only its length changes.],
    [The factor is the eigenvalue $lambda$. Negative flips it, complex means rotation. For 2 × 2: $lambda = t\/2 plus.minus sqrt(t^2\/4 - d)$ with trace $t$ and determinant $d$.],
    "after-eigen.svg",
    closing: note("Used in")[natural frequencies, principal stresses, stability of control loops, data reduction (PCA) and ranking of web pages.]),
  fig-card("37C-03", "Photoelectric effect",
    [$ K_"max" = h f - phi.alt, quad e V_"stop" = K_"max" $],
    [One photon frees one electron. $phi.alt$ is the work function of the metal [J or eV]. Frequency sets the energy of each electron, intensity only their number. Einstein's evidence for photons (1905).],
    [Equal slope $h$ for every metal; the threshold differs.]),
  card2("37C-03", "Photoelectric effect", origin: [Einstein 1905, Nobel Prize 1921],
    [$ K_"max" = h f - phi.alt, quad e V_"stop" = K_"max" $],
    [One photon frees one electron.],
    [Frequency $f$ sets the energy of each electron, brightness only their number. The work function $phi.alt$ is the energy to leave the metal [J or eV]. $V_"stop"$ is the voltage that just stops the fastest.],
    "after-photo.svg",
    caption: [Same slope $h$ for every metal. Zinc needs ultraviolet, however bright the light.]),
  fig-card("58A-06", "Electric current through the body",
    [$ I = U/Z, quad Z approx 1 "to" 2 thin "k"Omega "at 230 V" $],
    [Current and time decide, not voltage alone. Above about 10 mA the hand cannot let go. Limits for touch in dry rooms: 50 V AC or 120 V DC. High-voltage systems in vehicles start at 30 V AC or 60 V DC.],
    [Simplified from IEC 60479-1 (title in 62), hand to feet.]),
  card2("58A-06", "Electric current through the body", origin: [IEC 60479-1, simplified],
    [$ I = U/Z, quad Z approx 1 "to" 2 thin "k"Omega "at 230 V, hand to feet" $],
    [Current and time decide, not voltage alone.],
    [Above about 10 mA the hand cannot let go. Limits for touch in dry rooms: 50 V AC or 120 V DC. High voltage in vehicles starts at 30 V AC or 60 V DC.],
    "after-shock.svg",
    closing: note("Safety")[Cut the power before you touch the person. Always get medical care after current through the body. Emergency: 112.]),
)
#page-footer([Page design demo. Cards 24A-03, 07B-05, 37C-03 and 58A-06 at real size. Advice after an electric shock: Elsäkerhetsverket, checked 2027-01-02.])

#pagebreak()
// ---------------------------------------------------------------- 2 without a formula
#head("Without a formula", "the idea takes the formula's place, nothing else changes")
#v(1.2mm) #line(length: 100%, stroke: 1.05pt + black) #v(.4mm)
#let main(body) = align(center, block(width: 100%, text(size: 11pt, weight: "bold", body)))
#grid(columns: (1fr, 1fr), column-gutter: 2mm,
  card2("CSC18A-01", "Interface", main[A promise about what a part does, not how.], none,
    [The caller knows only the promise, so the part behind it can be replaced. Java, C\# and Go say `interface`, Swift says `protocol`, Python `Protocol` and Rust `trait`.],
    "kind-interface.svg", closing: note("Used in")[plug-ins, drivers and databases, and for testing a program without the real hardware.]),
  card2("LSE03A-02", "Offer and acceptance", origin: [Contracts Act 1915:218, 1–7 §§], main[A contract is made when the yes \ reaches the other side in time.], none,
    [The offer binds the one who made it until the time to answer is over. A yes with changes is a no and a new offer (6 §). You can take an offer back only until the other side has read it (7 §).],
    "kind-contract.svg", closing: note("Example")[The offer is open until Friday. A yes that arrives on Monday is a new offer, and the seller may say no.]),
  card2("HIS10B-04", "The right to vote in Sweden", origin: [Riksdag, 1909 to 1989], main[The vote became general step by step.], none,
    [Women got the vote through an agreement in 1918 and two decisions, in 1919 and 1921, because the constitution had to change. Until 1989 adults could be placed under guardianship and lose the vote.],
    "kind-vote.svg", caption: [Source: Sveriges riksdag, Kampen om rösträtten.]),
  card2("COO02A-03", "Browning food", origin: [Maillard, 1912], main[Food browns when its surface is dry \ and hotter than about 140 °C.], none,
    [Water keeps the surface near 100 °C until it has boiled away. Then amino acids and sugars react and give color and taste (the Maillard reaction). That is why boiled food stays pale.],
    "kind-browning.svg", closing: note("Safety")[Brown outside is not done inside. Poultry and minced meat need 70 °C in the center. Use a thermometer.]),
)
#v(3.5mm)
#head("The parts of a card", "what each line is for, and when it may be left out")
#v(1.2mm) #line(length: 100%, stroke: 1.05pt + black) #v(1mm)
#set text(size: 8.15pt)
#table(columns: (27mm, 1fr, 62mm, 24mm), stroke: none, inset: (x: 1.8mm, y: 1.15mm), fill: (_, y) => if y > 0 and calc.even(y) { luma(240) },
  table.header([*Part*], [*What it does*], [*Example*], [*Needed*]), table.hline(stroke: .5pt),
  [*Title*], [The name people search for], [Buoyancy & floating], [always],
  [*Source*], [Who and when, the prize, or the law or standard. A few words in gray], [Einstein 1905, Nobel Prize 1921], [if it is known],
  [*Main line*], [The formula, or the idea in one sentence], [$F_B = rho_f g V_"disp"$], [always],
  [*Text*], [First the idea in bold, then symbols with units, conditions and limits], [*One photon frees one electron.*], [always],
  [*Picture*], [Shows the idea. Names and symbols stand next to the thing they name, never in a list beside it], [see above], [always],
  [*Safety*], [What can hurt someone and what to do. White on black, so it is found first], [Cut the power before you touch …], [if it can hurt],
  [*Example*], [One everyday case in plain words, without numbers], [The offer is open until Friday …], [by judgment],
  [*Used in*], [Where you meet it, when the idea is abstract], [Natural frequencies, stability …], [by judgment],
  [*Trivia*], [Something fun to remember that is about the idea itself], [Ships have a load mark of their own …], [by judgment],
  [*Caption*], [What to look for in the picture, when something in it is easy to miss], [Same slope $h$ for every metal.], [by judgment],
)
#v(1.4mm)
#pad(x: 1.8mm)[A card ends with *one* of the last five, or with none. Safety always goes first. Otherwise choose the one that helps most. Trivia that has nothing to do with the idea is left out.]
#v(3.5mm)
#head("Why this should be easier to learn from", "effect sizes from summaries of many studies: 0.2 is small, 0.5 medium, 0.8 large")
#v(1.2mm) #line(length: 100%, stroke: 1.05pt + black) #v(1mm)
#table(columns: (1fr, 1fr, 47mm), stroke: none, inset: (x: 1.8mm, y: 1.15mm), fill: (_, y) => if y > 0 and calc.even(y) { luma(240) },
  table.header([*What changes on the card*], [*What research found*], [*Where*]), table.hline(stroke: .5pt),
  [Labels move from a list into the picture], [Words next to the part they explain help. Effect 0.63], [Noetel and others 2022, 29 reviews],
  [The idea stands first and in bold], [Marking what matters helps. Effect 0.43], [Noetel and others 2022],
  [The last line is always about the idea], [Interesting but unrelated extras hurt, most of all on paper and beside a diagram. Leaving them out: 0.33], [Sundararajan and Adesope 2020, 58 studies],
)
#v(1.4mm)
#pad(x: 1.8mm)[No study has tested this exact card. Who and when has no proven effect on memory. It is there for lookup, so it is kept small.]
#v(1fr)
#page-footer([Law: Contracts Act, checked 2027-01-02. Cooking temperature: Livsmedelsverket. The code numbers are examples.])

#pagebreak()
// ---------------------------------------------------------------- 3 learning paths
#include "learning-paths.typ"

#pagebreak()
// ---------------------------------------------------------------- 4 countries
#let pop = json("population.json").observations
#let num(n) = { let s = str(n); let out = (); while s.len() > 3 { out.insert(0, s.slice(-3)); s = s.slice(0, -3) }; out.insert(0, s); out.join(sym.space.nobreak.narrow) }
#let flag(field, cross, parts, rim: 0, edging: none) = {
  let (a, b, c, d) = parts; let w = a + b + c; let h = d * 2 + b; let u = 25mm / w
  box(width: w * u, height: h * u, fill: field, stroke: .4pt + black, clip: true, {
    for (e, col) in ((rim, edging), (0, cross)) { if col != none {
      place(dx: (a - e) * u, rect(width: (b + 2 * e) * u, height: h * u, fill: col)); place(dy: (d - e) * u, rect(width: w * u, height: (b + 2 * e) * u, fill: col)) } } })
}
// One time axis for every country, 1500 to 2025, so the lines can be compared.
#let timeline(events) = layout(size => {
  let x(y) = (y - 1500) / 525 * size.width
  box(width: 100%, height: 18.5mm, {
    place(dy: 4mm, line(length: 100%, stroke: .8pt))
    for y in (1500, 1600, 1700, 1800, 1900, 2000) { place(dx: x(y), dy: 3.3mm, line(angle: 90deg, length: 1.4mm, stroke: .5pt)); place(dx: x(y) - 5mm, dy: 0mm, box(width: 10mm, align(center, text(size: 6.8pt, fill: gray, str(y))))) }
    for (i, (y, body)) in events.enumerate() {
      let w = 60mm; let late = x(y) > size.width * 0.5; let low = 6.2mm + i * 3.9mm
      place(dx: x(y), dy: 4mm, line(angle: 90deg, length: low - 4mm + 2.4mm, stroke: .5pt))
      place(dx: x(y) - .9mm, dy: 3.1mm, circle(radius: .9mm, fill: black))
      place(dx: if late { x(y) - w - 1.2mm } else { x(y) + 1.2mm }, dy: low, box(width: w, align(if late { right } else { left }, text(size: 8.15pt)[#body *#y*])))
    }
  })
})
#let country(key, map, name, local, codes, flag-art, facts, events, faith) = {
  let row = pop.find(o => o.place == key)
  block(width: 100%, height: 85.5mm, breakable: false, inset: (x: 1.8mm, top: 1.6mm), {
    grid(columns: (1fr, auto), align: (left + bottom, right + bottom), [#text(size: 13pt, weight: "bold", name) #h(1.5mm) #text(size: 9pt, style: "italic", local)], text(size: 7.1pt, fill: gray, codes))
    v(.65mm); line(length: 100%, stroke: .5pt); v(1.4mm)
    grid(columns: (72mm, 1fr), column-gutter: 5mm,
      align(center, box(height: 73mm, width: 100%, clip: true, align(center + horizon, image("maps/" + map + ".svg", width: 100%, height: 100%, fit: "contain")))),
      {
        grid(columns: (25mm, 1fr, 1fr, 1fr), column-gutter: 5mm, align: (left + horizon, left + horizon, left + horizon, left + horizon), flag-art,
          ..(([People], num(row.population)), ([Land, km²], num(row.land)), ([People per km²], str(calc.round(row.population / row.land, digits: 1)))).map(((l, v)) => [#text(size: 7.1pt, fill: gray, l) #linebreak() #text(size: 13pt, weight: "bold", v)]))
        v(2.6mm)
        set text(size: 8.15pt)
        table(columns: (22mm, 1fr), stroke: none, inset: (x: 0mm, y: .82mm), ..facts.map(((k, v)) => (strong(k), v)).flatten())
        v(2mm)
        timeline(events)
        v(1.2mm)
        text(weight: "bold", size: 8.15pt)[Religion, 2020]; v(.8mm)
        let rest = calc.round(100 - faith.sum(), digits: 1)
        let parts = (("Christian", faith.at(0), luma(70), white), ("no religion", faith.at(1), luma(200), black), ("Muslim", faith.at(2), luma(240), black), ("other", rest, white, black))
        grid(columns: parts.map(p => p.at(1) * 1fr), ..parts.map(p => rect(width: 100%, height: 4.3mm, fill: p.at(2), stroke: .5pt, inset: 0mm, if p.at(1) > 12 { align(center + horizon, text(size: 7.4pt, fill: p.at(3))[#p.at(0) #p.at(1)%]) })))
        v(.5mm); align(right, text(size: 7.2pt)[#parts.slice(2).map(p => p.at(0) + " " + str(p.at(1)) + "%").join(", ")])
      })
  })
}
#page-header("COUNTRIES", "Northern Europe", "Attachment", "One layout, one scale of time, one place for each fact")
#v(1mm)
#country("place:sweden", "SWE", "Sweden", "Sverige", "SE   SWE   752", flag(rgb(0, 85, 155), rgb(255, 206, 0), (5, 2, 9, 4)),
  (("Capital", [Stockholm]), ("Government", [Constitutional monarchy. Parliament: Riksdag, 349 seats]), ("Languages", [Swedish, and five national minority languages]), ("Money", [Swedish krona, SEK]), ("Main airport", [Stockholm Arlanda, ARN])),
  ((1523, [Gustav Vasa elected king]), (1809, [New Instrument of Government]), (1974, [Today's Instrument of Government])), (60.8, 28.9, 8.1))
#country("place:norway", "NOR", "Norway", "Norge, Noreg", "NO   NOR   578", flag(rgb(186, 12, 47), rgb(0, 32, 91), (7, 2, 13, 7), rim: 1, edging: white),
  (("Capital", [Oslo]), ("Government", [Constitutional monarchy. Parliament: Storting, 169 seats]), ("Languages", [Norwegian, written as Bokmål and Nynorsk, and Sámi]), ("Money", [Norwegian krone, NOK]), ("Main airport", [Oslo Gardermoen, OSL])),
  ((1814, [Constitution]), (1905, [Union with Sweden ends])), (71.4, 22.5, 4.1))
#country("place:denmark", "DNK", "Denmark", "Danmark", "DK   DNK   208", flag(rgb(210, 16, 52), white, (12, 4, 21, 12)),
  (("Capital", [Copenhagen]), ("Government", [Constitutional monarchy. Parliament: Folketing, 179 seats]), ("Languages", [Danish]), ("Money", [Danish krone, DKK]), ("Main airport", [Copenhagen, CPH])),
  ((1849, [Constitution limits royal power]), (1953, [One-chamber parliament])), (76.9, 16.6, 4.2))
#page-footer([Maps: Natural Earth; Flanders Marine Institute (2023), CC BY 4.0. Dark gray: territorial sea. Light gray: economic zone. Population and land 2025: national statistics offices. Religion: Pew.])
