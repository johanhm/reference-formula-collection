#import "/src/style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "The Greek Alphabet", "03E", "24 letters · common meanings · look-alikes")
#set text(size: 11pt)
#set par(leading: 0.4em)
#set table(inset: (x: 1.5mm, y: 1.95mm), stroke: .35pt, align: horizon, fill: (_, y) => if y == 0 { luma(232) })
#show table.cell.where(y: 0): set text(weight: "bold")
#show table.cell.where(x: 0): set text(size: 12pt)
#v(1.5mm)
A Greek letter has no fixed meaning; the text around the formula defines it. The table lists the uses you meet most often in science and engineering.
#v(1.5mm)
#table(columns: (24mm, 19mm, 1fr, 46mm),
  table.header([Letters], [Name], [Common uses], [Do not confuse with]),
  [Α #h(1.5mm) $alpha$], [alpha], [angle, thermal expansion, significance level, absorption], [$prop$ (proportional), Latin _a_],
  [Β #h(1.5mm) $beta$], [beta], [angle, speed ratio $v\/c$, current gain, regression coefficient], [ß (German sharp s)],
  [Γ #h(1.5mm) $gamma$], [gamma], [heat capacity ratio, shear strain; $Gamma$ gamma function], [Latin _y_],
  [Δ #h(1.5mm) $delta$], [delta], [$Delta$ finite change; $delta$ loss angle, Dirac and Kronecker delta], [$nabla$ (nabla), $partial$ (partial)],
  [Ε #h(1.5mm) $epsilon, epsilon.alt$], [epsilon], [strain, permittivity, emissivity, small number], [$in$ (element of), Latin _E_],
  [Ζ #h(1.5mm) $zeta$], [zeta], [damping ratio, zeta function], [$xi$ (xi)],
  [Η #h(1.5mm) $eta$], [eta], [efficiency, dynamic viscosity], [Latin _n_, _H_],
  [Θ #h(1.5mm) $theta, theta.alt$], [theta], [angle, temperature; $Theta$ temperature dimension], [0, $emptyset$ (empty set)],
  [Ι #h(1.5mm) $iota$], [iota], [rarely used], [Latin _i_, _I_],
  [Κ #h(1.5mm) $kappa$], [kappa], [curvature, thermal conductivity, relative permittivity], [Latin _k_],
  [Λ #h(1.5mm) $lambda$], [lambda], [wavelength, eigenvalue, failure rate, air–fuel ratio], [$and$ (logical and)],
  [Μ #h(1.5mm) $mu$], [mu], [friction, dynamic viscosity, permeability, mean value], [µ (prefix micro, upright)],
  [Ν #h(1.5mm) $nu$], [nu], [frequency, Poisson's ratio, kinematic viscosity], [Latin _v_],
  [Ξ #h(1.5mm) $xi$], [xi], [coordinate without unit, random variable, extent of reaction], [$zeta$ (zeta)],
  [Ο #h(1.5mm) $omicron$], [omicron], [not used in formulas], [Latin _o_, _O_ and zero],
  [Π #h(1.5mm) $pi$], [pi], [$pi = 3.14159 dots$; $Pi$ dimensionless group, osmotic pressure], [$product$ (product sign)],
  [Ρ #h(1.5mm) $rho$], [rho], [density, resistivity, correlation coefficient, radius], [Latin _p_ (pressure)],
  [Σ #h(1.5mm) $sigma$], [sigma], [stress, standard deviation, electrical conductivity], [$sum$ (sum sign)],
  [Τ #h(1.5mm) $tau$], [tau], [shear stress, torque, time constant], [Latin _t_, _r_],
  [Υ #h(1.5mm) $upsilon$], [upsilon], [rarely used], [Latin _u_, $nu$ (nu)],
  [Φ #h(1.5mm) $phi, phi.alt$], [phi], [angle, phase, potential, golden ratio; $Phi$ flux], [$emptyset$ (empty set), diameter ⌀],
  [Χ #h(1.5mm) $chi$], [chi], [susceptibility, chi-square statistic $chi^2$], [Latin _x_, $times$ (times)],
  [Ψ #h(1.5mm) $psi$], [psi], [wave function, stream function, flux linkage], [$phi$ (phi)],
  [Ω #h(1.5mm) $omega$], [omega], [angular frequency; $Omega$ solid angle; upright Ω unit ohm], [Latin _w_],
)
#v(3mm)
#grid(columns: (1fr, 1fr), gutter: 6mm,
[
  #text(size: 11pt, weight: "bold")[Upright or italic?]
  #v(1.5mm)
  Quantities are italic: friction coefficient $mu$, resistivity $rho$. Units, prefixes and fixed operators are upright: µm, Ω, Δ, Σ. So $mu = 0.2$ is a friction value, but 0.2 µm is a length.
],
[
  #text(size: 11pt, weight: "bold")[Typing Greek letters]
  #v(1.5mm)
  Equation editors and LaTeX use the name with a backslash: `\alpha`, capital `\Gamma`. Unicode: Α–Ω are U+0391 to U+03A9, α–ω are U+03B1 to U+03C9, the micro sign is U+00B5.
])
#v(1fr)
#page-footer([Upright and italic symbols follow ISO 80000-1, Quantities and units — Part 1: General. Special marks and accents: see 03F.])
