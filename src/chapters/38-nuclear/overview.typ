#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MODERN PHYSICS", "Nuclei & Radioactive Decay", "38A", "Nuclides · mass defect · decay chain · half-life · activity")
#sheet(
  fig-card("38A-01", "Nucleus & nuclide notation",
    [$ attach(X, tl: A, bl: Z), quad A = Z + N, quad R approx 1.2 "fm" dot A^(1\/3) $],
    [$Z$ protons decide the element, $N$ neutrons the isotope. The radius $R$ in femtometers (10⁻¹⁵ m) grows with the cube root of $A$, so every nucleus has the same density, #box[2 × 10¹⁷ kg/m³]. The atom around it is over 10 000 times larger.],
    [Three isotopes of carbon.]),
  fig-card("38A-02", "Mass defect, binding energy & Q value",
    [$ E_B = (Z m_p + N m_n - m_"nucleus") c^2, quad Q = (sum m_"before" - sum m_"after") c^2 $],
    [A bound nucleus is lighter than its parts; the difference left as energy. The same bookkeeping gives the energy $Q$ of any reaction: $Q > 0$ releases energy, $Q < 0$ needs it. 1 u corresponds to 931.494 MeV. Curve for all nuclei: see 38C.],
    [Two protons and two neutrons weigh more than one helium-4 nucleus.]),
  wide-card("38A-03", "Map of the nuclides", rows: 2,
    [$ alpha: (Z - 2, N - 2), quad beta^-: (Z + 1, N - 1), quad beta^+ "or EC": (Z - 1, N + 1) $],
    [Every nuclide has a place given by its numbers of neutrons and protons. Unstable nuclei move step by step toward the black valley; the kind of decay depends on which side they start. EC, electron capture, does the same as $beta^+$: a proton takes an electron of its own atom and becomes a neutron.],
    [Left: each black square is one stable nuclide. Right: elements in the order of $Z$ from left to right, mass number falling downward; times are half-lives.]),
  fig-card("38A-04", "Decay law & half-life",
    [$ N(t) = N_0 e^(-lambda t) = N_0 2^(-t\/T_(1\/2)), quad T_(1\/2) = (ln 2)/lambda $],
    [The decay constant $lambda$ [1/s] is the chance per second that a nucleus decays. It does not depend on age, temperature or chemistry. After 10 half-lives 0.1% is left. Carbon-14 (5700 years) dates wood and bones.],
    [Nobody can predict when one single nucleus will decay.]),
  fig-card("38A-05", "Activity & decay chains",
    [$ A = lambda N = (ln 2)/T_(1\/2) m/M N_A, quad A_2 = A_1 (1 - e^(-lambda_2 t)) $],
    [Activity: decays per second, in becquerel [Bq]. 1 g of radium-226 has 3.7 × 10¹⁰ Bq (1 curie). A short-lived product 2 of a long-lived parent 1 builds up until both activities are equal (secular equilibrium).],
    [Radium-226 (1600 years) and its gas radon-222 (3.8 days).]),
)
#page-footer([$m_p = 1.007276$ u, $m_n = 1.008665$ u, $m$ mass, $M$ molar mass, $N_A = 6.022 times 10^(23)$ 1/mol. Quarks inside protons: see 43A.])
