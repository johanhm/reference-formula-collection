#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("MATERIALS & CHEMISTRY", "Atoms, Periodic Table & Bonds", "34C", "Elements · electron configuration · trends · bonding")
#sheet(
  wide-card("34C-01", "Periodic table of the elements", rows: 2,
    [$ Z = "protons" = "electrons (neutral atom)", quad A = Z + N $],
    [Columns (groups) share the same outer electrons, so they behave alike. Rows (periods) add one shell. Group 1: alkali metals; 2: alkaline earths; 17: halogens; 18: noble gases. Brackets: mass number of a long-lived isotope.],
    [Atomic weights rounded to four digits. Group 3 is drawn with Lu and Lr below Y; many tables put La and Ac there instead.]),
  fig-card("34C-02", "Electron configuration",
    [$ n + l "increasing, then" n "increasing" $],
    [Madelung rule for neutral ground states, with known exceptions (Cr, Cu, Pd and others). Transition metals lose their outer s electrons first when they form ions: Fe²⁺ is [Ar] 3d⁶.],
    [Follow the arrows from top left.]),
  fig-card("34C-03", "Periodic trends",
    [$ E_I approx 13.6 "eV" (Z_"eff"/n)^2 $],
    [First ionization energy: removes one electron from a free atom in the gas phase. It rises along a period as effective charge $Z_"eff"$ grows, and falls down a group. Atomic radius does the opposite.],
    [Peaks are noble gases, minima are alkali metals.]),
  fig-card("34C-04", "Electronegativity & bond type",
    [$ Delta chi = abs(chi_A - chi_B) $],
    [Ability to attract shared electrons: F 3.98, O 3.44, Cl 3.16, N 3.04, C 2.55, H 2.20, Si 1.90, Cu 1.90, Na 0.93. Metallic bond: electrons shared by the whole crystal.],
    [The limits 0.5 and 1.7 are rules of thumb, not sharp borders.]),
  fig-card("34C-05", "Covalent bond energy",
    [$ V(r) = D_e (1 - e^(-a(r-r_e)))^2 - D_e $],
    [Morse potential: depth $D_e$, equilibrium distance $r_e$, width $1\/a$. Its curvature gives the vibration frequency: $k = 2 D_e a^2$. 1 eV per molecule = 96.49 kJ/mol.],
    [Hydrogen molecule: a minimum exists, so a bond forms.]),
)
#page-footer([Atomic weights: IUPAC abridged values. Electronegativity on the Pauling scale. Orbitals and quantum numbers: see 37.])
