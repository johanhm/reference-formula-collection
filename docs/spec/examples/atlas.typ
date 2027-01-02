#import "/src/style/page.typ": page-header, page-footer
#import "nordic.typ": countries, profile, source
#let paired = sys.inputs.at("proof",default: "paired") != "countries"
#let credits = [Land from Natural Earth (public domain) · Marine limits adapted from #link("https://www.marineregions.org/sources.php")[Flanders Marine Institute (2023), v12/v4] · #link("https://creativecommons.org/licenses/by/4.0/")[CC BY 4.0]]
#let legend = grid(columns: (auto, auto, auto, auto, auto), column-gutter: 4mm, align: horizon,
  [#box(width: 6mm, height: .85mm, baseline: -0.5mm)[#line(length: 6mm, stroke: 1.3pt)] Land border],
  [#box(width: 6mm, height: .85mm, baseline: -0.5mm)[#line(length: 6mm, stroke: .5pt)] Coast],
  [#box(width: 5mm, height: 2mm, fill: luma(194)) Internal and territorial waters],
  [#box(width: 5mm, height: 2mm, fill: luma(237)) Offshore zone],
  [#box(width: 7mm, height: .85mm, baseline: -0.5mm)[#line(length: 7mm, stroke: (thickness: .75pt, dash: "dashed"))] EEZ limit])
#page-header("ATTACHMENTS", "Countries and territories", "TAB09",
  [Northern Europe · Nordic profiles]) <profiles>
#v(3.2mm)
#grid(columns: (1fr, 1fr), column-gutter: 6mm, row-gutter: 6mm, ..countries.map(c => profile(c, paired: paired)))
#v(1fr)
#line(length: 100%, stroke: .6pt)
#v(1.4mm)
#text(size: 9pt, legend)
#v(1.4mm)
#text(size: 8.1pt)[*Maps*  A dot marks the capital. A leader connects the plane to the busiest passenger airport (IATA / ICAO). EEZ means exclusive economic zone.]
#v(1.2mm)
#text(size: 8pt)[*Locations*  Capital points from Natural Earth and #link("https://www.geonames.org/2611396/torshavn.html")[GeoNames, Tórshavn] (#link("https://creativecommons.org/licenses/by/4.0/")[CC BY 4.0]). Airport points from #link("https://ourairports.com/data/")[OurAirports]. Map scales vary.]
#v(1.2mm)
#text(size: 8pt)[*Sources*  #link(source.nordic)[Nordic Cooperation] · #link(source.codes)[UN M49] · #link(source.faith)[Pew, 2020 affiliation estimates] · #link(source.cinema)[UNIC] · #link(source.iceland)[Nordisk Film & TV Fond] · #if paired [Flags link to the symbol page.] else [Select a map for regional borders.]]
#v(1.3mm)
#page-footer([#credits · For study only.])
#if not paired [
  #pagebreak()
  #page-header("ATTACHMENTS", "Land and maritime limits", "TAB09",
    [Northern Europe · Marine Regions 2023]) <seas>
  #v(3mm)
  #text(size: 9pt,legend)
  #v(2.5mm)
  #image("maps/Nordic.svg",width: 100%)
  #v(2mm)
  #text(size: 8.6pt,style: "italic")[The six profiles share a single scale here. Hatching marks joint regimes. DK marks Denmark.]
  #v(5mm)
  #set text(size: 10.2pt)
  #set par(leading: .42em)
  #line(length: 100%,stroke:.6pt)
  #v(2.4mm)
  #grid(columns: (1fr,1fr),column-gutter: 6mm,
    [
      #text(size: 12pt,weight: "bold")[From the shore to the baseline]
      #v(1.7mm)
      Water landward of the baseline is generally internal water. In a deeply indented coastline, a baseline can join points across an inlet. The coast follows the land, so the two lines may differ.
      #v(2mm)
      *Territorial sea.* A coastal state may claim up to 12 nautical miles from its baselines, subject to international rules. Its sovereignty extends to this belt, with rights of passage for other states.
    ],[
      #text(size: 12pt,weight: "bold")[Beyond the territorial sea]
      #v(1.7mm)
      The exclusive economic zone (EEZ) can reach 200 nautical miles from the baselines. It gives the coastal state specified rights over resources and certain activities. Other states retain navigation rights.
      #v(2mm)
      *Facing coasts.* Look at the narrow gap between Finland and Sweden, then compare the open Atlantic west of Iceland. Overlapping claims require delimitation. The outer line is rarely a simple buffer.
    ])
  #v(6mm)
  #line(length:100%,stroke:.4pt)
  #v(2mm)
  #text(size: 11pt, weight:"bold")[Border pairs · Selected examples]
  #v(2.2mm)
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 6mm,
    [*Sweden and Finland* \
     Follow the heavy land border south to the Gulf of Bothnia. The two countries also meet in the Baltic Sea.],
    [*Denmark and Norway* \
     The two countries share a maritime boundary in the Skagerrak. Their land areas are separated by water.],
    [*Iceland and the Faroes* \
     The open sea between them contains a narrow joint regime. Look northwest of the islands along the dashed line.])
  #v(4mm)
  #text(size: 11pt, weight:"bold")[Regional scope]
  #v(1.4mm)
  Denmark excludes Greenland and the Faroe Islands. The Faroese area is shown separately. Norway covers the mainland and its coastal islands, excluding Svalbard and Jan Mayen. Only the six selected areas and their joint regimes have marine shading.
  #v(2mm)
  *Limits of the data.* These are simplified research boundaries. Some segments use estimated median lines. Consult the responsible authorities for legal limits or navigation.
  #v(2.5mm)
  #text(size:8.5pt)[#link(<profiles>)[*Return to country profiles*]  ·  UN Convention on the Law of the Sea, #link("https://www.un.org/Depts/los/convention_agreements/texts/unclos/part2.htm")[Part II] and #link("https://www.un.org/Depts/los/convention_agreements/texts/unclos/part5.htm")[Part V] · #link("https://www.marineregions.org/disclaimer.php")[Map terms]]
  #v(1fr)
  #page-footer([#credits · Lambert azimuthal equal-area projection.])
]
