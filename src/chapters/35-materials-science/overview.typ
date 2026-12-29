#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MATERIALS & CHEMISTRY", "Crystals & Defects", "35A", "Unit cells · packing · crystal planes · X-rays · vacancies · dislocations")
#sheet(
  wide-card("35A-01", "How atoms are stacked in metals", rows: 2,
    [$ "APF" = (Z dot 4/3 pi r^3)/V_"cell", quad rho = (Z M)/(N_A V_"cell") $],
    [$Z$ atoms per unit cell: a corner atom counts 1/8, a face atom 1/2, an inner atom 1. APF is the atomic packing factor, the share of space filled by touching spheres of radius $r$; $M$ is molar mass [kg/mol]. Copper (FCC, edge $a = 0.3615$ nm): $rho = 8935$ kg/m³.],
    [Top: positions of the atoms; dark atoms are the ones added to the corners. Middle: real contact between neighbors. Iron changes from BCC to FCC at 912 °C.]),
  fig-card("35A-02", "Crystal planes (Miller indices)",
    [$ d_(h k l) = a/sqrt(h^2 + k^2 + l^2) quad "(cubic crystals)" $],
    [Plane $(h k l)$ cuts the axes at $a\/h$, $a\/k$ and $a\/l$; index 0 means parallel to that axis. $d$ is the distance to the next parallel plane. Square brackets $[h k l]$ mean a direction. Silicon wafers are usually cut along (100).],
    [Hatched: one plane of each family in a cube with edge $a$.]),
  fig-card("35A-03", "X-ray diffraction (Bragg’s law)",
    [$ n lambda = 2 d sin theta $],
    [Reflections from parallel planes add up when the extra path is a whole number $n$ of wavelengths $lambda$. The angle $theta$ is measured from the plane, not from its normal; instruments show $2 theta$. The set of peaks identifies the crystal.],
    [Copper (111), $d = 0.2087$ nm, copper X-rays 0.1541 nm: $2 theta = 43.3degree$.]),
  fig-card("35A-04", "Vacancies & foreign atoms",
    [$ N_v/N = e^(-Q_v\/(k_B T)) $],
    [Share of empty lattice sites in equilibrium; $Q_v$ is the energy to make one, often about 1 eV (entropy factor neglected). Vacancies allow atoms to change places. Foreign atoms distort the lattice and make a metal harder.],
    [Copper with $Q_v = 0.9$ eV: 1 site in 2000 is empty near melting.]),
  fig-card("35A-05", "Dislocations & work hardening",
    [$ tau_y = tau_0 + alpha G b sqrt(rho_d) $],
    [Metals deform because dislocations move, one Burgers vector $b$ at a time. Many of them block each other, so bent or rolled metal gets harder. $rho_d$ line length per volume [1/m²], $G$ shear modulus, $alpha approx 0.3$.],
    [Edge dislocation: a loop around it (dashed) does not close, the gap is $b$.]),
)
#page-footer([$N_A = 6.022 times 10^(23)$ 1/mol, $k_B = 8.617 times 10^(-5)$ eV/K. Ideal hard-sphere crystals. Chemical bonds: see 34C.])
