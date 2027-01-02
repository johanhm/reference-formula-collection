// One-page planning diagram. Kept outside the reader's reference and attachments.
#import "/src/style/page.typ": page-style, page-header, page-footer
#show: page-style
#set text(lang: "en", size: 9.5pt)
#set document(title: "Library plan · Subject metadata and PDF bundles")

#let rule = .45pt + luma(130)
#let heading(title) = [
  #text(size: 14pt, weight: "bold", title)
  #v(1.7mm)
  #line(length: 100%, stroke: .7pt)
  #v(2.2mm)
]
#let branch(title, entries, pitch: 6.35mm) = block(width: 100%, breakable: false)[
  #text(size: 11pt, weight: "bold", title)
  #v(.8mm)
  #for (i, entry) in entries.enumerate() {
    let last = i == entries.len() - 1
    block(width: 100%, height: pitch)[
      #place(top + left, dx: 1.1mm, line(end: (0mm, if last {pitch / 2} else {pitch}), stroke: rule))
      #place(top + left, dx: 1.1mm, dy: pitch / 2, line(length: 3.2mm, stroke: rule))
      #block(width: 100%, height: pitch, inset: (left: 5.5mm), align(horizon, entry))
    ]
  }
]
#let file(name, info, built: false) = grid(columns: (44mm, 1fr), align: horizon,
  [#text(weight: "bold", size: 9.3pt, name)#if built [ #super[●]]],
  text(size: 8.6pt, info))
#page-header("SPECIFICATION", "Library plan", "Design review", [One teaching route · Multiple ways to look up a fact])
#v(3.2mm)
#text(size: 12pt)[*Reference.pdf* #super[●]  #h(2mm) Subjects, diagrams, symbols, standards, essential tables, basic statistics and index]
#v(2.4mm)
#text(size: 9.6pt)[Read the principle in the book. Open a guide to identify an item, a table to compare it or the atlas to see its distribution.]
#v(5.2mm)
#grid(columns: (76mm, 1fr), column-gutter: 7mm,
  block(height: 202mm)[
    #heading("How we store it")
    #branch("Curriculum", (
      [Source → domain → course → subject],
      [Teaching card, visual and application],
      [Required and recommended background],
      [Terms, symbols and relevant standards],
      [Links to records and measures],
    ))
    #v(1fr)
    #branch("Shared records", (
      [*Entities*  Places, species, models, firms],
      [*Links*  Part of, made by, variant of],
      [*Measures*  Definition, unit, denominator],
      [*Observations*  Value, place and date],
      [*Geography*  Borders and map layers],
      [*Assets*  Images, drawings and rights],
      [*Sources*  Edition, scope and license],
    ))
    #v(1fr)
    #branch("Edition", (
      [Select data versions and coverage],
      [Choose profiles, charts, tables and maps],
      [Order the sections and build local indexes],
    ))
    #v(1fr)
    #line(length: 100%, stroke: rule)
    #v(2.8mm)
    #text(size: 11.5pt, weight: "bold")[One fact in four places]
    #v(2mm)
    *Population density*  ·  HGE02 \
    People divided by matching land area.
    #v(2.4mm)
    #branch("Nordic sample", (
      [*Book*  Ranked bars and values #super[●]],
      [*Countries*  Profile figure #super[●]],
      [*World statistics*  Trends by year],
      [*World atlas*  Shading by area],
    ))
    #v(2.3mm)
    #text(size: 8.9pt, style:"italic")[To see variation within a country, use a population grid with a stated resolution.]
  ],
  block(height: 202mm)[
    #heading("What readers can download")
    #branch("Learning", (file("Learning-paths.pdf", "What to learn first, and a table", built: true),))
    #v(1fr)
    #branch("Places", (
      file("Countries.pdf", "Profiles, capitals, land and sea borders", built: true),
      file("Regions.pdf", "Continents, regions and provinces"),
      file("Time-zones.pdf", "Zone maps and clock changes"),
      file("Airports-and-ports.pdf", "Facilities, codes and traffic"),
      file("World-heritage.pdf", "Sites, history and location maps"),
    ))
    #v(1fr)
    #branch("Society and economy", (
      file("Languages-and-scripts.pdf", "Names, writing systems and use"),
      file("Currencies.pdf", "Issuers, codes, notes and coins", built: true),
      file("Companies.pdf", "Groups, brands and dated rankings"),
    ))
    #v(1fr)
    #branch("Maps and statistics", (
      file("World-atlas.pdf", "People, government and resources"),
      file("World-statistics.pdf", "Indicators, trends and coverage"),
    ))
    #v(1fr)
    #branch("Nature and agriculture", (
      file("Animals.pdf", "Identification plates and ranges"),
      file("Plants.pdf", "Plants, flowers, leaves and fruit"),
      file("Crops.pdf", "Fruits, grains and other crops"),
    ))
    #v(1fr)
    #branch("Vehicles", (
      file("Cars.pdf", "Generations, profiles and chassis"),
      file("Aircraft.pdf", "Families, variants and airframes"),
      file("Tanks.pdf", "Historic models and silhouettes"),
    ))
    #v(1fr)
    #branch("Science", (
      file("Substances.pdf", "Properties and conditions"),
      file("Planetary-systems.pdf", "Stars, planets and orbits"),
    ))
  ])
#v(1fr)
#line(length:100%, stroke:.65pt)
#v(2.5mm)
#text(size: 11.5pt, weight:"bold")[Inside the world atlas]
#v(2mm)
#grid(columns: (1fr, 1fr, 1fr), column-gutter: 5mm,
  [*People*  Population density, language use, affiliation and cultural participation.],
  [*Government*  Institutions, electoral systems, regions and maritime limits.],
  [*Resources*  Oil, metals, forest cover, soil properties and crop suitability.])
#v(1fr)
#page-footer([●  A design sample exists. Other files are proposals. The groups are optional bundles of independent PDFs in the attachments folder.])
