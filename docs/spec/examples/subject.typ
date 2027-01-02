// Standalone A4 design proof. Never included by book.typ.
// All diagrams are vector primitives. See ../review.md for sources and scope.
#import "/src/style/page.typ": page-style, page-header, page-footer, sheet
#show: page-style
#set text(lang: "en")
#let ink = .55pt + black
#let rule = .35pt + luma(125)
#let shade = luma(238)
#let flag(body) = text(size: 7.5pt, weight: "bold", tracking: .45pt, upper(body))
#let route(lead, body) = block(width: 100%, height: 9mm, inset: (x: 1.8mm, top: 1.9mm))[
  #grid(columns: (auto, 1fr), column-gutter: 3mm, align: horizon,
    flag(lead), text(size: 9.2pt, body))
  #v(1.7mm)
  #line(length: 100%, stroke: rule)
]

// Same A4 grid and row pitch as the book. Each row makes a comparison.
#let idea(id, title, kind, main, scope, figure, note, context-note) = block(
  width: 100%, height: 65.8mm, breakable: false, inset: (x: 1.8mm, top: 1.6mm),
)[
  #grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
    [#text(size: 11pt, weight: "bold", title)#label("subject-" + id)], flag(kind))
  #v(.8mm)
  #line(length: 100%, stroke: ink)
  #block(width: 100%, height: 12.6mm, align(center + horizon, text(size: 11.6pt, main)))
  #block(width: 100%, height: 9.5mm, text(size: 8.65pt, scope))
  #block(width: 100%, height: 25.2mm, align(center + horizon, figure))
  #block(width: 100%, height: 5.2mm, align(center + horizon, text(size: 8.1pt, style: "italic", note)))
  #block(width: 100%, inset: (top: 1mm), text(size: 8.65pt, context-note))
]

#let feature(id, title, kind, figure, detail) = block(
  width: 100%, height: 54mm, breakable: false, inset: (x: 1.8mm, top: 2mm),
)[
  #grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
    [#text(size: 11pt, weight: "bold", title)#label("subject-" + id)], flag(kind))
  #v(.8mm)
  #line(length: 100%, stroke: ink)
  #v(2mm)
  #grid(columns: (1fr, 1fr), column-gutter: 5.6mm, align: horizon,
    figure, text(size: 9pt, detail))
]

// Coordinates are mm on a 90 × 25 mm canvas.
#let sketch(body) = block(width: 90mm, height: 25mm)[
  #set text(size: 8.25pt)
  #body
]
#let at(x, y, body) = place(top + left, dx: x * 1mm, dy: y * 1mm, body)
#let plot-label(x, y, w, body) = at(x, y, box(width: w * 1mm, align(center, body)))
#let seg(x, y, dx, dy, stroke: ink) = at(x, y, line(end: (dx * 1mm, dy * 1mm), stroke: stroke))
#let dot-at(x, y) = at(x - .55, y - .55, circle(radius: .55mm, fill: black))
#let right(x, y, len) = {
  seg(x, y, len - 1, 0, stroke: .85pt)
  at(x + len - 2.4, y - .85, polygon(fill: black, (0pt, 0pt), (2.4mm, .85mm), (0pt, 1.7mm)))
}
#let depth(x, y, length) = {
  seg(x, y, 0, length)
  for yy in (y, y+length) { seg(x - 1, yy, 2, 0) }
}
#let tank(x, y, w, h) = {
  at(x, y, rect(width: w * 1mm, height: h * 1mm, stroke: none, fill: shade))
  seg(x, y, w, 0)
  seg(x, y+h, w, 0, stroke: 1pt)
  for xx in (x, x+w) { seg(xx, y - 3, 0, h+3, stroke: 1pt) }
}
#let pipe() = {
  at(4, 2, polygon(fill: shade, stroke: none,
    (0mm, 0mm), (29mm, 0mm), (46mm, 5mm), (82mm, 5mm),
    (82mm, 15mm), (46mm, 15mm), (29mm, 20mm), (0mm, 20mm)))
  for k in (0, 1) {
    seg(4, 2+20*k, 29, 0, stroke: 1pt)
    seg(33, 2+20*k, 17, 5-10*k, stroke: 1pt)
    seg(50, 7+10*k, 36, 0, stroke: 1pt)
  }
  right(11, 12, 12)
  right(55, 12, 24)
}

#page-header("UNIVERSITY", "Pressure, floating and flow", "07 Engineering, manufacturing and construction", "Fluid Mechanics · Design proof")
#route("Choose a model")[
  At rest, use *depth or displacement*. #h(4mm) In motion, use *continuity* for flow rate and *Bernoulli* for pressure or speed.
]
#sheet(
  idea("hydrostatic", "Hydrostatic pressure", "At rest",
    [$ p - p_"s" = rho g h $],
    [Measure depth $h$ [m] down from the surface at pressure $p_"s"$ [Pa].
    Liquid density $rho$ [kg/m³] and gravity $g$ [m/s²] are constant.],
    sketch({
      tank(12, 5, 58, 18)
      plot-label(17, .7, 48, [free surface · $p_"s"$])
      seg(12, 18, 58, 0, stroke: (thickness: .45pt, dash: "dashed"))
      dot-at(25, 18)
      dot-at(58, 18)
      plot-label(17, 12.5, 16, [$p$])
      plot-label(50, 12.5, 16, [$p$])
      depth(74, 5, 13)
      plot-label(75, 10, 14, [$h$])
    }),
    [Both points lie at the same depth in the same liquid.],
    [*Tank level* #h(1mm) A bottom sensor can infer liquid depth from the pressure difference if the density is known.]),
  idea("floating", "Buoyancy and floating", "At rest",
    [$ F_B = rho g V_"disp" quad quad V_"disp" / V = rho_b / rho $],
    [Buoyancy [N] equals displaced liquid weight. For floating equilibrium use mean body density $rho_b$ and liquid density $rho$. Ignore air and surface tension.],
    sketch({
      tank(10, 7, 44, 16)
      at(20, 4, rect(width: 24mm, height: 15mm, fill: white, stroke: 1pt))
      at(20.3, 7, rect(width: 23.4mm, height: 11.7mm, fill: luma(213), stroke: none))
      seg(20, 7, 24, 0, stroke: (thickness: .55pt, dash: "dashed"))
      plot-label(19, .2, 26, [block · $V$])
      plot-label(21, 11, 22, [$V_"disp"$])
      depth(57, 7, 12)
      plot-label(58, 11, 31, [submerged])
      plot-label(59, 2.7, 29, [above water])
      seg(44, 5.5, 15, 0, stroke: rule)
    }),
    [Shading inside the block marks the volume below water [m³].],
    [*Ships* #h(1mm) A ship sits deeper in fresh water than in denser seawater. It must displace a larger volume to support the same weight.]),
  idea("continuity", "Continuity", "Mass balance",
    [$ Q = A_1 overline(c)_1 = A_2 overline(c)_2 $],
    [Steady flow of constant density in one full pipe without branches or leaks.
    $Q$ is volume flow [m³/s], $A$ area [m²] and $overline(c)$ mean axial speed [m/s].],
    sketch({
      pipe()
      plot-label(5, 5.6, 26, [large area $A_1$])
      plot-label(5, 15.1, 26, [slow $overline(c)_1$])
      plot-label(50, 2.6, 36, [small area $A_2$])
      plot-label(50, 18.6, 36, [fast $overline(c)_2$])
    }),
    [A smaller area carries the same volume per second at higher speed.],
    [*Nozzles* #h(1mm) Inside a garden hose nozzle, water speeds up as the passage narrows. The total flow can change when a nozzle is fitted.]),
  idea("bernoulli", "Bernoulli equation", "Energy balance",
    [$ p + 1/2 rho c^2 + rho g z = "constant" $],
    [One streamline, steady flow, constant density, no friction or shaft work.
    $p$ is static pressure [Pa], $c$ local speed [m/s], $z$ elevation [m].],
    sketch({
      for (y, name, split) in ((3, [inlet], 45), (13, [throat], 24)) {
        plot-label(0, y + 2, 14, name)
        at(16, y, rect(width: 72mm, height: 7mm, stroke: ink))
        at(16, y, rect(width: split * 1mm, height: 7mm, stroke: ink, fill: shade))
        plot-label(16, y+2, split, [static $p$])
        plot-label(16+split, y+2, 72-split, [dynamic $rho c^2 \/ 2$])
      }
      plot-label(16, 21.5, 72, [total pressure [Pa] · schematic])
    }),
    [Along a level streamline, static pressure falls as speed rises.],
    [*History* #h(1mm) Daniel Bernoulli linked pressure and speed in his book _Hydrodynamica_ (1738).]),
  idea("pitot", "Pitot tube", "Measure speed",
    [$ c = sqrt(2(p_0 - p)\/rho) $],
    [The port faces the flow. Compare stagnation pressure $p_0$ with static pressure $p$ [Pa] at the same level. Bernoulli’s assumptions apply.],
    sketch({
      for yy in (9, 15) { seg(45, yy, 38, 0, stroke: 1pt) }
      seg(83, 9, 0, 6, stroke: 1pt)
      at(45, 9.25, rect(width: 37.7mm, height: 5.5mm, fill: shade, stroke: none))
      right(5, 12, 15)
      right(25, 12, 15)
      plot-label(4, 6, 18, [flow $c$])
      dot-at(23, 12)
      seg(23, 11.5, 0, -6, stroke: rule)
      plot-label(12, 1, 22, [static $p$])
      dot-at(45, 12)
      seg(45, 12.5, 0, 6, stroke: rule)
      plot-label(27, 20, 36, [stagnation $p_0$])
      plot-label(55, 10.4, 24, [probe])
    }),
    [The port stops the flow. The equation gives the upstream speed.],
    [*From rivers to aircraft* #h(1mm) Henri Pitot presented his river instrument in 1732. A pitot-static system now measures airspeed.]),
  idea("outflow", "Tank outflow", "Torricelli’s law",
    [$ c = sqrt(2 g h) $],
    [Small outlet on a large, open tank. The jet and surface are at atmospheric pressure. Neglect losses and surface speed. $c$ is jet speed [m/s].],
    sketch({
      tank(16, 5, 38, 18)
      at(53.5, 17, rect(width: 1mm, height: 3mm, fill: white, stroke: none))
      plot-label(15, .7, 40, [free surface])
      plot-label(21, 10.2, 28, [water])
      depth(11, 5, 13.5)
      plot-label(2, 10.4, 7, [$h$])
      right(54, 18.5, 28)
      plot-label(55, 13.4, 26, [jet speed $c$])
      plot-label(54, 20.7, 30, [outlet center])
    }),
    [The vertical drop to the outlet sets the ideal jet speed.],
    [*Draining* #h(1mm) As a rain barrel empties, its jet slows. A wider outlet can deliver more water per second at the same ideal speed.]),
)
#feature("venturi", "Venturi flowmeter", "Application · continuity and Bernoulli",
  block(width: 90mm, height: 41mm)[
    #set text(size: 8.5pt)
    #for k in (0, 1) {
      let y = 21+14*k
      seg(2, y, 22, 0, stroke: 1pt)
      seg(24, y, 13, 4-8*k, stroke: 1pt)
      seg(37, 25+6*k, 15, 0, stroke: 1pt)
      seg(52, 25+6*k, 29, 8*k - 4, stroke: 1pt)
      seg(81, y, 7, 0, stroke: 1pt)
    }
    #for (x, y, bottom) in ((13, 4, 21), (44, 13, 25)) {
      at(x - 1.5, y, rect(width: 3mm, height: (bottom - y)*1mm + .3mm, fill: shade, stroke: none))
      for dx in (-1.5, 1.5) { seg(x + dx, 1, 0, bottom - 1) }
      seg(x - 1.5, y, 3, 0, stroke: .8pt)
    }
    #for y in (4, 13) { seg(if y == 4 {14.5} else {45.5}, y,
      if y == 4 {46} else {15}, 0, stroke: (thickness: .4pt, dash: "dashed")) }
    #depth(60, 4, 9)
    #plot-label(61, 7, 14, [$Delta h$])
    #plot-label(15, 11, 24, [open tubes])
    #plot-label(3, 16, 11, [$p_1$])
    #plot-label(44, 19, 13, [$p_2$])
    #plot-label(6, 36.5, 15, [inlet $A_1$])
    #plot-label(32, 33.2, 25, [throat $A_2$])
    #plot-label(64, 36.5, 26, [outlet])
    #right(6, 28, 12)
    #right(32, 28, 26)
    #right(74, 28, 12)
  ],
  [
    *Use* #h(1mm) Measure liquid flow through a full pipe. The narrow throat raises speed and lowers static pressure. The liquid stands lower in its tube.
    #v(2.5mm)
    #align(center, text(size: 11pt)[$ p_1 - p_2 = rho g Delta h = rho/2 (c_2^2 - c_1^2) $])
    #v(2.5mm)
    *Read* #h(1mm) $Delta h$ [m] is the gap between liquid levels. Compare pressures at the pipe axis. The known areas link the speeds to flow rate.
    #v(2mm)
    *Limits* #h(1mm) Level pipe, same liquid in both tubes, steady ideal flow and uniform speed at each section. Real meters use a calibration factor.
  ])
#v(1fr)
#page-footer([Schematics · OpenStax, _University Physics_ I, ch. 14 · NASA Glenn, _Pitot-Static Tube_ · Université de Toulouse, _Le tube de Pitot_ · MacTutor, _Daniel Bernoulli_])

#pagebreak()
#let flow(..items) = block(width: 89mm, {
  set text(size: 8.6pt)
  grid(columns: (1fr, 6mm, 1fr, 6mm, 1fr), align: horizon,
    ..items.pos().enumerate().map(((i, elem)) => (
      if i > 0 { align(center, text(size: 12pt)[$arrow.r$]) },
      block(width: 100%, height: 15mm, inset: 1mm, stroke: (top: ink, bottom: rule),
        align(horizon + center, elem)),
    )).flatten().filter(v => v != none))
})
#let order(y, pattern, title) = {
  plot-label(0, y + 1.8, 20, title)
  for (i, name) in pattern.clusters().enumerate() {
    at(22+i*11, y, rect(width: 9mm, height: 6.5mm, stroke: ink,
      fill: if name == "A" { shade } else { white }, inset: 0pt, align(horizon + center, name)))
  }
}

#page-header("UNIVERSITY", "Learning and memory", "01 Education", "Learning How to Learn · Design proof")
#route("Study methods")[
  Trace a *mechanism* in a diagram. #h(4mm) Compare *similar cases* side by side. #h(4mm) Revisit ideas for *long-term recall*.
]
#sheet(
  idea("labels", "Spatial contiguity", "Layout",
    [Put the name beside the part it describes.],
    [When a diagram and its labels must be read together, placing them close helps the reader connect the words to the right features.],
    sketch({
      tank(13, 6, 43, 16)
      plot-label(14, 1.2, 41, [free surface])
      dot-at(35, 18)
      plot-label(17, 12.5, 36, [pressure sensor])
      depth(61, 6, 12)
      plot-label(62, 10.4, 25, [sensor depth])
      seg(56, 6, 5, 0, stroke: rule)
      seg(35, 18, 26, 0, stroke: (thickness: .4pt, dash: "dashed"))
    }),
    [A depth label beside the dimension shows exactly where it starts.],
    [*Used in* #h(1mm) Assembly drawings, anatomical plates and maps where a separate legend would force the eye back and forth.]),
  idea("explain", "Self-explanation", "Mechanism",
    [State the link between successive steps.],
    [Explain why one step follows from another. A useful explanation names the constraint that stays fixed and the feature that changes.],
    flow([*Constraint* \ Fixed volume \ flow rate], [*Geometry* \ Narrower \ passage], [*Result* \ Higher mean \ speed]),
    [A steady, incompressible flow passes through a pipe without leaks.],
    [*Design reviews* #h(1mm) An engineer can explain a nozzle choice by connecting its shape to the behavior of the fluid.]),
  idea("spacing", "Spacing", "Retention",
    [Spread study across separate occasions.],
    [Learning sessions separated by time often improve later recall. A useful gap depends in part on how long the information must last.],
    sketch({
      plot-label(1, 2, 19, [together])
      plot-label(1, 12, 19, [spaced])
      for (y, positions) in ((1.5, (23, 30, 37)), (11.5, (23, 50, 77))) {
        seg(22, y+2.6, 64, 0, stroke: rule)
        for x in positions {
          at(x, y, rect(width: 6mm, height: 5.2mm, fill: shade, stroke: ink))
        }
      }
      right(22, 21, 64)
      plot-label(0, 19.5, 21, [time])
    }),
    [Each box is a study period. The gaps are illustrative.],
    [*Languages* #h(1mm) Use a new phrase in conversation, return to it in a message, then listen for it in a later discussion.]),
  idea("mix", "Interleaving", "Discrimination",
    [Alternate similar categories during study.],
    [Seeing different categories in succession can reveal the features that distinguish them. Benefits vary with the material.],
    sketch({
      order(2, "AAABBB", [grouped])
      order(12, "ABABAB", [mixed])
      plot-label(21, 21, 67, [sequence of works by artists A and B])
    }),
    [Each letter represents a different work by the indicated artist.],
    [*Art history* #h(1mm) In a study of unfamiliar painters, mixing artists helped people identify the style of paintings they had never seen.]),
  idea("recall", "Free recall", "Retrieval",
    [Reconstruct an idea from memory.],
    [Retrieval means bringing knowledge back to mind. Free recall lets a person choose the order and wording of the material they reconstruct.],
    flow([*Study* \ Read a \ passage], [*Recall* \ Retell it \ unaided], [*Feedback* \ Compare with \ the source]),
    [Comparing afterward can expose a missing link in the account.],
    [*Presentations* #h(1mm) Rehearse the thread of an argument without the slides, then use the original notes to catch omissions.]),
  idea("delay", "Immediate and delayed recall", "Finding",
    [Repeated recall led on the delayed test.],
    [Students studied prose. Some spent the remaining periods rereading, others recalling. Researchers compared the groups at different delays.],
    block(width: 86mm, {
      set text(size: 8.7pt)
      table(columns: (1fr, 1.3fr), align: (left, left), stroke: none, inset: (x: 2mm, y: 1.6mm),
        [*Final recall test*], [*Highest average recall*],
        table.hline(stroke: ink),
        [Minutes later], [Repeated reading],
        table.hline(stroke: rule),
        [A week later], [Repeated recall],
      )
    }),
    [Roediger & Karpicke (2006), experiment 2. Different groups at each delay.],
    [*Implication* #h(1mm) A smooth rehearsal immediately after reading gives limited evidence about what will be available later.]),
)
#feature("savings", "Forgetting and relearning", "History · Hermann Ebbinghaus, 1885",
  block(width: 90mm, height: 36mm)[
    #set text(size: 8.65pt)
    #plot-label(0, 1, 90, [Time to reach the same performance standard])
    #for (y, title, len) in ((8, [First learning], 55), (19, [Relearning], 33)) {
      plot-label(0, y + 1.8, 21, title)
      at(24, y, rect(width: len * 1mm, height: 6.5mm, stroke: ink, fill: shade))
    }
    #seg(57, 22.25, 22, 0, stroke: rule)
    #for x in (57, 79) { seg(x, 19, 0, 6.5, stroke: rule) }
    #plot-label(56, 26.5, 24, [time saved])
    #right(24, 33, 61)
    #plot-label(0, 31.5, 21, [study time])
  ],
  [
    *The method* #h(1mm) Ebbinghaus learned lists of syllables, waited, and learned them again. His 1885 account measured memory through _savings_.
    #v(3mm)
    *Savings* #h(1mm) The fraction of the original study time saved when relearning to the same standard. The bars illustrate the comparison.
    #v(3mm)
    *Why it matters* #h(1mm) A forgotten list may still take less time to learn again. Recall and speed of relearning reveal different aspects of memory.
  ])
#v(1fr)
#page-footer([Schroeder & Cenkci (2018) · Bisra et al. (2018) · Cepeda et al. (2006) · Kornell & Bjork (2008) · Yang et al. (2021) · Murre & Dros (2015)])
