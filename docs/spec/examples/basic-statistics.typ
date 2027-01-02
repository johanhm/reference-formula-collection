#import "/src/style/page.typ": page-header, page-footer
#import "nordic.typ": countries, series, source, grouped, one-decimal
#let section(name, note) = [
  #grid(columns: (1fr, auto), align: bottom, text(size: 13pt, weight: "bold", name), text(size: 9pt, style: "italic", note))
  #v(1.7mm)
  #line(length: 100%, stroke: .65pt)
  #v(2.2mm)
]
#let bar(value, cap) = box(width: 100%, height: 2.6mm, fill: luma(237))[
  #rect(width: value / cap * 100%, height: 2.6mm, fill: luma(58))
]
#let ordered = countries.sorted(key: c => -c.pop)
#let ranked = countries.sorted(key: c => -c.density)
#let comparison(data, value, display, limit, unit) = [
  #grid(columns: (22mm, 1fr, 17mm), column-gutter: 2mm, row-gutter: 3.2mm,
    align: (left + horizon, horizon, right + horizon),
    [*Place*], grid(columns:(1fr, auto), [0], [#limit]), [*#unit*],
    ..data.map(c => ([#c.name], bar(value(c), limit), display(value(c)))).flatten())
]
#page-header("COMPILED TABLES", "Basic statistics", "TAB10", [Nordic selection · Six places])
#v(3.2mm)
#section("Population and density", [#series.period · Bars start at zero])
#grid(columns:(1fr,1fr), column-gutter: 8mm,
  comparison(ordered, c => c.pop / 1e6, n => str(calc.round(n, digits: 3)), 12, [Million]),
  comparison(ranked, c => c.density, one-decimal, 150, [Per km²]))
#v(3.7mm)
#text(size:9.6pt)[*Denmark ranks first by density.* Sweden has more residents, but its land area is much larger. The Faroes move from last by population to second by density. Each panel ranks the same six places using a different measure.]
#v(1fr)
#section("Geography and institutions", [Population · #series.period  /  Seats · 2025])
#table(
  columns: (1fr, 30mm, 29mm, 32mm, 34mm, 19mm),
  align: (left, right, right, right, center, right),
  inset: (x: 1.2mm, y: 1.8mm),
  stroke: (x,y) => (bottom: if y == 0 { .55pt } else { .28pt + luma(165) }),
  [*Place*], [*People*], [*Land · km²*], [*People / km²*], [*Legislature*], [*Seats*],
  ..countries.map(c => (strong(c.name), grouped(c.pop), grouped(c.land), one-decimal(c.density), c.house, str(c.seats))).flatten())
#v(2.4mm)
Area excludes inland water. Boundaries follow the reporting source. Denmark excludes Greenland and the Faroes. The Løgting is the Faroese legislature under home rule. The other five assemblies are national parliaments.
#v(1fr)
#section("Religious affiliation", [Pew Research Center · Estimated share of residents in 2020])
#let tones = (luma(28), luma(119), luma(183), luma(232))
#let names = ("Christian", "Unaffiliated", "Muslim", "Other")
#grid(columns: (24mm, 1fr, 22mm, 24mm, 17mm, 15mm), align: (left, horizon, right, right, right, right),
  row-gutter: 3.4mm, column-gutter: 1.1mm,
  [*Place*], grid(columns: (1fr, auto), [0%], [100%]),
  ..names.enumerate().map(((i, name)) => [#box(width: 2mm, height: 2mm, fill: tones.at(i)) #name]),
  ..countries.filter(c => c.faith != none).map(c => {
    let v = c.faith + (100 - c.faith.sum(),)
    (strong(c.name), grid(columns: v.map(x => x * 1fr),
      ..tones.map(t => rect(width: 100%, height: 3.2mm, fill: t, stroke: .2pt + white))),
      ..v.map(n => [#one-decimal(n)%]))
  }).flatten())
#v(3.3mm)
“Other” is the residual share, including rounding. The survey series has no separate Faroese estimate. Affiliation measures identification. Church membership and attendance can give different results.
#v(1fr)
#section("Reading a comparison", [Methods · #series.owner.course / SOC03])
#grid(columns:(1fr, 1fr), column-gutter:7mm, [
  *Combine counts before dividing.* For areas with matching boundaries and dates, add the populations and divide by the combined land area. An unweighted average gives a small island the same influence as a large country.
], [
  *Check the denominator.* A share counts members of a group within a specified population. A difference between two percentage shares is measured in percentage points. Missing observations stay outside the comparison.
])
#v(1fr)
#page-footer([Sources · #link(source.nordic)[Nordic Cooperation] · #link(source.faith)[Pew Research Center]  /  See Countries.pdf for dates, capitals and maps.])
