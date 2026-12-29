#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MATHEMATICS", "Coordinates & Operators", "10C", "Cylindrical · spherical · nabla formulas · identities")

// Heading like a card, followed by a look-up table.
#let table-panel(id, title, body) = grid.cell(colspan: 2, block(width: 100%, breakable: false, inset: (x: 1.8mm, top: 1.6mm, bottom: 1.6mm))[
  #grid(columns: (1fr, auto), align: (left, right),
    text(size: 10.1pt, weight: "bold", title),
    text(size: 7.1pt, fill: luma(90), id))
  #v(0.65mm)
  #line(length: 100%, stroke: 0.5pt + black)
  #v(0.6mm)
  #set text(size: 9.2pt)
  #body
])
#let rule = table.hline(stroke: 0.4pt)
#let fr(a, b) = $display(#a/#b)$
#let pd(a, b) = $display((partial #a)/(partial #b))$

#sheet(
  wide-card("10C-01", "Cylindrical & spherical coordinates", rows: 1.18,
    [$ dif V = r dif r dif phi dif z, quad dif V = r^2 sin theta dif r dif theta dif phi $],
    [$r$ is the distance from the axis (cylindrical) or from the origin (spherical). $theta$ is measured from the $z$-axis (0 to π), $phi$ around it (0 to 2π), as in ISO 80000-2, Quantities and units — Part 2: Mathematics. Many mathematics books swap $theta$ and $phi$: check first.],
    [Each small volume is a box; the factors in front of the angles are its real side lengths.]),
  table-panel("10C-02", "Gradient, divergence, curl & Laplacian",
    table(columns: (17mm, 1fr, 1.32fr), stroke: none, inset: (x: 0.8mm, y: 1.5mm), align: left + horizon,
      table.header([], [*cylindrical* $(r, phi, z)$], [*spherical* $(r, theta, phi)$]), rule,
      [$nabla f$], [$pd(f, r) bold(e)_r + fr(1, r) pd(f, phi) bold(e)_phi + pd(f, z) bold(e)_z$], [$pd(f, r) bold(e)_r + fr(1, r) pd(f, theta) bold(e)_theta + fr(1, r sin theta) pd(f, phi) bold(e)_phi$],
      [$nabla dot bold(F)$], [$fr(1, r) pd((r F_r), r) + fr(1, r) pd(F_phi, phi) + pd(F_z, z)$], [$fr(1, r^2) pd((r^2 F_r), r) + fr(1, r sin theta) pd((sin theta F_theta), theta) + fr(1, r sin theta) pd(F_phi, phi)$],
      [$nabla times bold(F)$], [$bold(e)_r$: #h(1mm) $fr(1, r) pd(F_z, phi) - pd(F_phi, z)$], [$bold(e)_r$: #h(1mm) $fr(1, r sin theta) [pd((sin theta F_phi), theta) - pd(F_theta, phi)]$],
      [], [$bold(e)_phi$: #h(1mm) $pd(F_r, z) - pd(F_z, r)$], [$bold(e)_theta$: #h(1mm) $fr(1, r) [fr(1, sin theta) pd(F_r, phi) - pd((r F_phi), r)]$],
      [], [$bold(e)_z$: #h(1mm) $fr(1, r) [pd((r F_phi), r) - pd(F_r, phi)]$], [$bold(e)_phi$: #h(1mm) $fr(1, r) [pd((r F_theta), r) - pd(F_r, theta)]$],
      [$nabla^2 f$], [$fr(1, r) pd("", r) (r pd(f, r)) + fr(1, r^2) fr(partial^2 f, partial phi^2) + fr(partial^2 f, partial z^2)$], [$fr(1, r^2) pd("", r) (r^2 pd(f, r)) + fr(1, r^2 sin theta) pd("", theta) (sin theta pd(f, theta)) + fr(1, r^2 sin^2 theta) fr(partial^2 f, partial phi^2)$],
    )),
  table-panel("10C-03", "Identities",
    table(columns: (1fr, 1.32fr), stroke: none, inset: (x: 0.8mm, y: 1.55mm), align: left + horizon,
      [$nabla (f g) = f nabla g + g nabla f$], [$nabla (bold(F) dot bold(G)) = (bold(F) dot nabla) bold(G) + (bold(G) dot nabla) bold(F) + bold(F) times (nabla times bold(G)) + bold(G) times (nabla times bold(F))$],
      [$nabla dot (f bold(F)) = f nabla dot bold(F) + bold(F) dot nabla f$], [$nabla times (bold(F) times bold(G)) = bold(F) (nabla dot bold(G)) - bold(G) (nabla dot bold(F)) + (bold(G) dot nabla) bold(F) - (bold(F) dot nabla) bold(G)$],
      [$nabla times (f bold(F)) = f nabla times bold(F) + nabla f times bold(F)$], [$nabla dot (bold(F) times bold(G)) = bold(G) dot (nabla times bold(F)) - bold(F) dot (nabla times bold(G))$],
      [$nabla times (nabla times bold(F)) = nabla (nabla dot bold(F)) - nabla^2 bold(F)$], [$nabla^2 (f g) = f nabla^2 g + 2 nabla f dot nabla g + g nabla^2 f$],
      [$nabla r = bold(e)_r, quad nabla dot bold(r) = 3, quad nabla times bold(r) = 0$], [$nabla (1\/r) = -bold(e)_r\/r^2, quad nabla^2 (1\/r) = 0 "for" r > 0, quad nabla times (bold(omega) times bold(r)) = 2 bold(omega)$],
    )),
  fig-card("10C-04", "The chain of operators",
    [$ nabla times nabla phi = 0, quad nabla dot (nabla times bold(F)) = 0 $],
    [Two neighbors in the chain always give zero. A field without curl therefore has a potential $phi$, and a field without sources, such as the magnetic field $bold(B)$, has a vector potential $bold(A)$ with $bold(B) = nabla times bold(A)$.],
    [Potentials exist in regions without holes.]),
  fig-card("10C-05", "Helmholtz decomposition",
    [$ bold(F) = -nabla phi + nabla times bold(A) $],
    [A smooth field that fades fast enough at large distance is fixed by its divergence and its curl. It splits into a source part and a swirl part. Used in electrodynamics and in the pressure step of flow solvers.],
    [Source plus vortex, drawn near the center.]),
)
#page-footer([Smooth fields assumed. $r$ in the last row of 10C-03 is the distance from the origin. Cartesian forms: see 10A and 10B.])
