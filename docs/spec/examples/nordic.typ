// Fixed comparison years. See collections.md for methods and source links.
// Dimensions follow Nordic Cooperation. Populations are people, areas are km².
#let base = "https://www.norden.org/en/information/"
#let source = (
  nordic: base + "facts-about-nordic-countries",
  codes: "https://unstats.un.org/unsd/methodology/M49",
  faith: "https://www.pewresearch.org/wp-content/uploads/sites/20/2025/06/PR_2025.06.09_global-religious-change_appendix-b.pdf",
  cinema: "https://unic-cinemas.org/fileadmin/user_upload/Publications/2025/UNIC_Annual_Report_2025.pdf#page=17",
  iceland: "https://nordiskfilmogtvfond.com/news/stories/nordic-box-office-numbers-down-in-2024-but-optimism-for-years-ahead",
)
#let currencies = (
  DKK: (name: "Danish krone", number: "208", digits: 2),
  EUR: (name: "Euro", number: "978", digits: 2),
  ISK: (name: "Icelandic króna", number: "352", digits: 0),
  NOK: (name: "Norwegian krone", number: "578", digits: 2),
  SEK: (name: "Swedish krona", number: "752", digits: 2),
)
#let places = (
  (
    id: "place:denmark", name: "Denmark", local: "Danmark", code: "DNK", iso: "DK",
    airport: "Copenhagen", iata: "CPH", icao: "EKCH", number: "208",
    capital: "Copenhagen", money: "DKK",
    field: rgb(210, 16, 52), cross: white, parts: (12, 4, 21, 12), rim: 0,
    colors: "White cross on red",
    state: "Constitutional monarchy", house: "Folketing", seats: 179,
    languages: "Danish. The alphabet ends in Æ, Ø and Å.",
    events: (("1849", "Constitution limits royal power."),
             ("1953", "Parliament becomes unicameral.")),
    history: "https://www.thedanishparliament.dk/democracy/the-constitutional-act",
    faith: (76.9, 16.6, 4.2), tickets: "9.8",
  ),
  (
    id: "place:faroe-islands", name: "Faroe Islands", local: "Føroyar", code: "FRO", iso: "FO",
    airport: "Vágar", iata: "FAE", icao: "EKVG", number: "234",
    capital: "Tórshavn", money: "DKK",
    field: white, cross: rgb(244,41,65), parts: (6, 4, 12, 6), rim: 1, edging: rgb(0,103,197),
    colors: "Red on white, blue trim",
    state: "Danish Realm · Home rule", house: "Løgting", seats: 33,
    languages: "Faroese is the official language.",
    events: (("1940", "Britain recognizes the Faroese ensign."),
             ("1948", "Home rule begins.")),
    history: "https://www.government.fo/en/foreign-relations/constitutional-status/the-home-rule-act/",
    first-event: "https://www.government.fo/en/foreign-relations/representations-of-the-faroe-islands-abroad/the-representation-of-the-faroe-islands-in-london/flag-of-the-faroe-islands/",
    faith: none, tickets: none,
  ),
  (
    id: "place:finland", name: "Finland", local: "Suomi · Finland", code: "FIN", iso: "FI",
    airport: "Helsinki-Vantaa", iata: "HEL", icao: "EFHK", number: "246",
    capital: "Helsinki", money: "EUR",
    field: white, cross: rgb(0, 82, 165), parts: (5, 3, 10, 4), rim: 0,
    colors: "Blue cross on white",
    state: "Parliamentary republic", house: "Eduskunta", seats: 200,
    languages: "Finnish and Swedish are both national languages.",
    events: (("1917", "Independence declared."),
             ("1919", "Republic established.")),
    history: "https://finland.fi/life-society/main-outlines-of-finnish-history/",
    faith: (72.3, 25.0, 1.6), tickets: "6.8",
  ),
  (
    id: "place:iceland", name: "Iceland", local: "Ísland", code: "ISL", iso: "IS",
    airport: "Keflavík", iata: "KEF", icao: "BIKF", number: "352",
    capital: "Reykjavík", money: "ISK",
    field: rgb(0,82,165), cross: rgb(215,31,41), parts: (7, 4, 14, 7), rim: 1,
    colors: "Red on blue, white trim",
    state: "Parliamentary republic", house: "Alþingi", seats: 63,
    languages: "Icelandic is a West Nordic language.",
    events: (("1918", "Sovereignty under the Danish crown."),
             ("1944", "Republic proclaimed on 17 June.")),
    history: "https://study.iceland.is/practical-guide",
    faith: (74.9, 19.8, 1.2), tickets: "0.9", tickets-source: source.iceland,
  ),
  (
    id: "place:norway", name: "Norway", local: "Norge · Noreg", code: "NOR", iso: "NO",
    airport: "Oslo Gardermoen", iata: "OSL", icao: "ENGM", number: "578",
    capital: "Oslo", money: "NOK",
    field: rgb("#ba0c2f"), cross: rgb("#00205b"), parts: (6, 4, 12, 6), rim: 1,
    colors: "Blue on red, white trim",
    state: "Constitutional monarchy", house: "Storting", seats: 169,
    languages: "Norwegian. Written forms include Bokmål and Nynorsk.",
    events: (("1814", "Constitution adopted at Eidsvoll."),
             ("1905", "Union with Sweden ends.")),
    history: "https://www.stortinget.no/no/english/about-the-storting/historical-highlights/milestones-in-norways-democratic-history/",
    faith: (71.4, 22.5, 4.1), tickets: "8.2",
  ),
  (
    id: "place:sweden", name: "Sweden", local: "Sverige", code: "SWE", iso: "SE",
    airport: "Stockholm Arlanda", iata: "ARN", icao: "ESSA", number: "752",
    capital: "Stockholm", money: "SEK",
    field: rgb(0, 85, 155), cross: rgb(255, 206, 0), parts: (5, 2, 9, 4), rim: 0,
    colors: "Yellow cross on blue",
    state: "Constitutional monarchy", house: "Riksdag", seats: 349,
    languages: "Swedish and five national minority languages.",
    events: (("1523", "Gustav Vasa elected king on 6 June."),
             ("1974", "Instrument of Government adopted.")),
    history: "https://www.riksdagen.se/en/how-the-riksdag-works/the-history-of-the-riksdag/the-instrument-of-government-50-years/",
    faith: (60.8, 28.9, 8.1), tickets: "10.3",
  ),
)

// The two printed views share one dated series and one density calculation.
#let series = json("population.json")
#let density = series.measures.density
#assert(density.operation == "ratio")
#assert(series.observations.len() == places.len())
#assert(places.map(c => c.id).dedup().len() == places.len())
#let countries = places.map(c => {
  let matches = series.observations.filter(row => row.place == c.id)
  assert(matches.len() == 1, message: "Expected one observation for " + c.id)
  let row = matches.first()
  assert(row.land > 0 and row.population >= 0)
  if "inland_water" in row {
    assert(row.land == row.total_area - row.inland_water)
  }
  c + (pop: row.population, land: row.land, facts: row.source,
    density: row.at(density.numerator) / row.at(density.denominator))
})

// The outer cross includes the white edging, if present.
#let flag(c, h) = {
  let (left-side, band, fly, top-side) = c.parts
  let u = h / (2 * top-side + band)
  let w = (left-side + band + fly) * u
  let stripe(inset, color) = {
    let thick = (band - 2 * inset) * u
    place(top + left, dx: (left-side + inset) * u,
      rect(width: thick, height: h, fill: color, stroke: none))
    place(top + left, dy: (top-side + inset) * u,
      rect(width: w, height: thick, fill: color, stroke: none))
  }
  box(width: w, height: h, fill: c.field, {
    if c.rim > 0 { stripe(0, c.at("edging", default: white)) }
    stripe(c.rim, c.cross)
    place(top + left, rect(width: w, height: h, stroke: .32pt + luma(65)))
  })
}
#let small(body) = text(size: 7.3pt, weight: "bold", tracking: .45pt, upper(body))
#let minor = .32pt + luma(145)
#let metric(name, value) = [
  #text(size: 8pt, fill: luma(60), name)
  #v(.95mm)
  #text(size: 12.5pt, weight: "bold", value)
]
#let grouped(n) = {
  let s = str(n)
  let a = ()
  while s.len() > 3 {
    a.push(s.slice(-3))
    s = s.slice(0, -3)
  }
  (a + (s,)).rev().join(" ")
}
#let one-decimal(n) = {
  let t = str(calc.round(n, digits: 1))
  if t.contains(".") { t } else { t + ".0" }
}
#let religion(c) = {
  let values = c.faith + (100 - c.faith.sum(),)
  let names = ("Christian", "Unaffiliated", "Muslim", "Other")
  let tones = (luma(30), luma(126), luma(188), luma(232))
  grid(columns: (1fr, auto), align: bottom, small("Religious affiliation"), [#text(size: 8pt)[2020 · %]])
  v(1.2mm)
  grid(columns: values.map(n => n * 1fr), ..tones.map(
    shade => rect(width: 100%, height: 2.45mm, fill: shade, stroke: .2pt + white)))
  v(1.1mm)
  grid(columns: (auto, 1fr, auto, 1fr, auto, 1fr, auto), align: left,
    ..names.enumerate().map(((i, name)) => text(size: 8.15pt)[#box(width: 1.75mm, height: 1.75mm, fill: tones.at(i)) #name *#one-decimal(values.at(i))*]).intersperse([]))
}
#let profile(c, paired: true) = block(width: 100%, breakable: false)[
  #set text(size: 9pt)
  #metadata(c.code)#label("country-"+c.code)
  #grid(columns: (1fr, auto), align: horizon,
    [
      #link(c.facts, text(size: 17pt, weight: "bold", c.name))
      #h(1.8mm)#text(size: 9pt, style: "italic", c.local)
      #v(2.4mm)
      #text(size: 9.2pt)[Capital  *#c.capital*  ·  #currencies.at(c.money).name (#c.money)]
      #v(2.1mm)
      #link(source.codes, small("ISO " + c.iso + " / " + c.code + "   ·   M49 " + c.number))
    ], if paired { link(label("flag-"+c.code), flag(c, 14mm)) } else { flag(c, 14mm) })
  #v(1.7mm)
  #line(length: 100%, stroke: .65pt)
  #v(1.35mm)
  #grid(columns: (1fr, 1fr, auto), metric("Population · " + series.period, grouped(c.pop)),
    metric("Land area · km²", grouped(if c.land < 10000 { c.land } else { int(calc.round(c.land / 100)) * 100 })),
    metric("People per km²", one-decimal(c.density)))
  #v(1.45mm)
  #line(length: 100%, stroke: minor)
  #v(1.45mm)
  #grid(columns: (1fr, 34mm), column-gutter: 1.8mm, [
    #set text(size: 8.6pt)
    #small("Busiest airport") #h(1.2mm) #text(size: 7.7pt)[2024]
    #v(1mm)
    #link("https://ourairports.com/airports/"+c.icao+"/")[*#c.iata / #c.icao*  #c.airport]
    #v(2.1mm)
    #small("Government") #h(1.2mm) #text(size: 7.7pt)[2025]
    #v(1mm)
    *#c.state* \
    #c.house, #c.seats seats
    #v(2.1mm)
    #grid(columns: (8.5mm, 1fr), row-gutter: .8mm, ..c.events.enumerate().map(((i, (year, event))) => (
      strong(year), link(if i == 0 { c.at("first-event", default: c.history) } else { c.history }, event),
    )).flatten())
    #v(1.7mm)
    #text(size: 8.2pt)[*Language*  #c.languages]
  ], {
    let area = image("maps/"+c.code+".svg",width: 34mm)
    if paired { area } else { link(<seas>, area) }
  })
  #v(1.65mm)
  #block(width: 100%, height: 10.1mm)[
    #if c.faith == none [
      #small("Religious affiliation")
      #v(1mm)
      #link("https://www.faroeislands.fo/people-society/religion")[Most residents belong to the Faroese Evangelical Lutheran Church. No separate estimate in the 2020 comparison.]
    ] else {
      link(source.faith, block(width: 100%, religion(c)))
    }
  ]
  #v(1.1mm)
  #line(length: 100%, stroke: minor)
  #v(1.2mm)
  #if c.tickets != none [
    #link(c.at("tickets-source", default: source.cinema))[*Cinema* #h(1mm) #c.tickets million admissions in 2024]
  ] else [
    #link("https://www.faroeislands.fo/the-big-picture/national-symbols/national-day/")[*Festival* #h(1mm) Ólavsøka falls on 29 July, the national day.]
  ]
]
