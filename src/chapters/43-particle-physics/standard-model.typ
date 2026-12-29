#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("FUNDAMENTAL FIELDS & UNIVERSE", "Fields, Particles & Forces", "43A", "Standard Model · field quanta · antimatter · quarks")
#sheet(
  wide-card("43A-01", "The Standard Model at a glance", rows: 2,
    [$ "matter" = 6 "quarks" + 6 "leptons", quad "forces" = g, gamma, W^plus.minus, Z $],
    [Every particle is a quantum (smallest excitation) of a field that fills space. Fields exchange energy only where they are coupled. Gravity is not part of the model. Quark masses depend on the definition used; neutrino masses are not zero but only bounded.],
    [Left: the known elementary particles. Right: a line joins two fields that interact directly. Loops mark gauge bosons that couple to each other.]),
  fig-card("43A-02", "A particle is a field quantum",
    [$ E_n = (n+1/2) ℏ omega, quad (ℏ omega)^2 = (p c)^2 + (m c^2)^2 $],
    [Each vibration mode of a free field behaves as a quantum oscillator. $n$ counts the particles in that mode, so energy enters or leaves in whole quanta. Interactions create and absorb quanta.],
    [Energy ladder of one mode and the matching wave amplitude (schematic).]),
  fig-card("43A-03", "Antiparticles",
    [$ m_overline(x) = m_x, quad q_overline(x) = -q_x, quad tau_overline(x) = tau_x $],
    [Equal mass, spin and lifetime (CPT symmetry), but opposite charge, baryon and lepton number. The photon and Z are their own antiparticles. Whether the neutrino is its own antiparticle is unknown.],
    [Three particle–antiparticle pairs; shading marks antimatter.]),
  fig-card("43A-04", "Quarks build hadrons",
    [$ Q = sum_i q_i, quad "baryon" = q q q, quad "meson" = q overline(q) $],
    [Up +2/3, down −1/3 of $e$. Color confinement: no free quark has been observed. Quark masses give only about 1% of the proton mass; the rest is energy of the quark and gluon fields.],
    [Valence quarks only; curly lines are gluons.]),
  fig-card("43A-05", "Range of a force",
    [$ V(r) = -g^2/(4 pi) (e^(-r\/lambda))/r, quad lambda = ℏ/(m c) $],
    [Yukawa potential for a carrier of mass $m$; $g^2$ sets the strength [J m]. Massless photon: infinite range. W boson, 80.4 GeV: $lambda approx 2.5 times 10^(-18)$ m, so the weak force is very short-ranged.],
    [Equal coupling strength; only the carrier mass differs.]),
)
#page-footer([Masses rounded from the Particle Data Group review. Energies quoted as $m c^2$. See 38 for nuclear decays and 37 for quantum states.])
