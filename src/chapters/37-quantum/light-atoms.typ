#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MODERN PHYSICS", "Photons & Discrete Energy", "37C", "Standing waves · Bohr atom · black body · photoelectric effect")
#sheet(
  wide-card("37C-01", "Why energy comes in steps: the Bohr model", rows: 2,
    [$ m_e v r = n ℏ, quad r_n = (n^2 a_0)/Z, quad E_n = -13.6 "eV" Z^2/n^2, quad h f = E_i - E_f $],
    [Confinement makes energy discrete; a free electron can have any energy. Bohr (1913) is exact for the energies of one-electron atoms without fine structure, but electrons do not follow orbits: the full picture is the orbital (37B-05). $a_0 = 0.0529$ nm.],
    [From a trapped wave to the spectrum of hydrogen. Levels are drawn to scale.]),
  fig-card("37C-02", "Black-body radiation",
    [$ B_lambda = (2 h c^2)/lambda^5 1/(e^(h c\/(lambda k_B T)) - 1), quad lambda_"max" T = 2.898 times 10^(-3) "m K" $],
    [Planck (1900): light is exchanged in portions $h f$, which cuts off short waves. The total is $sigma T^4$ (see 23). Wien's law gives the peak: Sun 5772 K, 502 nm; human body, about 9.4 µm.],
    [Thin line joins the peaks. Classical theory diverges at short waves.]),
  fig-card("37C-03", "Photoelectric effect",
    [$ K_"max" = h f - phi.alt, quad e V_"stop" = K_"max" $],
    [One photon frees one electron. $phi.alt$ is the work function of the metal [J or eV]. Frequency sets the energy of each electron, intensity only their number. Einstein's evidence for photons (1905).],
    [Equal slope $h$ for every metal; the threshold differs.]),
  fig-card("37C-04", "Compton scattering",
    [$ lambda' - lambda = h/(m_e c) (1 - cos theta), quad p_"photon" = h/lambda $],
    [X-ray photon hits a nearly free electron at rest. $h\/(m_e c) = 2.426$ pm. Shows that light carries momentum. The shift does not depend on the original wavelength.],
    [Scattering geometry and wavelength shift.]),
  fig-card("37C-05", "Spin & Pauli exclusion",
    [$ S_z = plus.minus ℏ/2, quad N_"shell" = 2 n^2, quad N_"subshell" = 2 (2 l + 1) $],
    [No two electrons in an atom share all four quantum numbers $n, l, m_l, m_s$. This rule for all half-integer-spin particles builds the periodic table and keeps matter from collapsing.],
    [Ground state of nitrogen; arrows show spin.]),
)
#page-footer([$h f$ in eV = 1239.84 / wavelength in nm. Matter waves, tunneling and the Schrödinger equation: see 37A.])
