#import "../../style/page.typ": page-header, page-footer
#page-header("FOUNDATIONS", "The Greek Alphabet", "03E", "Uppercase · lowercase · common scientific meanings")
#set text(size: 11pt, font: ("Libertinus Serif", "New Computer Modern Math"))
#set par(leading: 0.4em)
#v(2mm)
#text(size: 11pt, "Greek marks are letters, not fixed operators. A symbol may be reused in many fields; its local definition and dimensions establish the meaning. Common alternate glyphs are shown together.")
#v(2mm)
#table(columns: (25mm, 35mm, 1fr), inset: (x: 1.5mm, y: 1.8mm), stroke: .35pt,
  table.header(text(weight: "bold", "Letter forms"), text(weight: "bold", "Read as"), text(weight: "bold", "Common uses in this reference")),
  text(size: 13pt, "Α α"), text("alpha"), text("Angle; thermal expansion coefficient; significance level."),
  text(size: 13pt, "Β β"), text("beta"), text("Angle; coefficient in regression; flow or phase parameter."),
  text(size: 13pt, "Γ γ"), text("gamma"), text("Γ gamma function; γ heat capacity ratio, Lorentz factor or shear strain."),
  text(size: 13pt, "Δ δ"), text("delta"), text("Δ finite change; δ variation, Kronecker or Dirac delta."),
  text(size: 13pt, "Ε ε ϵ"), text("epsilon"), text("Strain; permittivity ε; small tolerance. Variant ϵ has no fixed separate meaning."),
  text(size: 13pt, "Ζ ζ"), text("zeta"), text("Damping ratio; zeta function."),
  text(size: 13pt, "Η η"), text("eta"), text("Efficiency (dimensionless); viscosity in some conventions."),
  text(size: 13pt, "Θ θ ϑ"), text("theta"), text("Angle; uppercase Θ temperature dimension; Θ asymptotic tight bound."),
  text(size: 13pt, "Ι ι"), text("iota"), text("Rare index or inclusion map; distinguish from Latin I."),
  text(size: 13pt, "Κ κ ϰ"), text("kappa"), text("Curvature; thermal conductivity or compressibility in some texts."),
  text(size: 13pt, "Λ λ"), text("lambda"), text("Wavelength; eigenvalue; excess-air ratio (normalized air/fuel ratio). Λ matrix of eigenvalues."),
  text(size: 13pt, "Μ μ"), text("mu"), text("Dynamic viscosity; friction coefficient; permeability; population mean."),
  text(size: 13pt, "Ν ν"), text("nu"), text("Kinematic viscosity; Poisson ratio; frequency. Distinguish from Latin v."),
  text(size: 13pt, "Ξ ξ"), text("xi"), text("Random variable or transformed coordinate; sometimes damping ratio."),
  text(size: 13pt, "Ο ο"), text("omicron"), text("Rare in formulas; visually similar to Latin O and o."),
  text(size: 13pt, "Π π"), text("pi"), text("π circle constant; Π product operator is usually enlarged ∏; Π dimensionless group."),
  text(size: 13pt, "Ρ ρ ϱ"), text("rho"), text("Mass density; correlation coefficient; resistivity; variant ϱ."),
  text(size: 13pt, "Σ σ ς"), text("sigma"), text("Σ sum notation often enlarged ∑; σ normal stress or standard deviation."),
  text(size: 13pt, "Τ τ"), text("tau"), text("Shear stress; torque; time constant."),
  text(size: 13pt, "Υ υ"), text("upsilon"), text("Rare parameter or particle symbol; not Latin y."),
  text(size: 13pt, "Φ φ ϕ"), text("phi"), text("Flux; angle; potential; golden ratio. Variants φ and ϕ are context dependent."),
  text(size: 13pt, "Χ χ"), text("chi"), text("χ² chi-square statistic; susceptibility."),
  text(size: 13pt, "Ψ ψ"), text("psi"), text("Stream function; quantum wavefunction."),
  text(size: 13pt, "Ω ω"), text("omega"), text("Ω ohm when upright, sample space or angular domain; ω angular frequency.")
)

#v(2mm)
#text(weight: "bold")[Look-alike warning:] ordinary E is not ∃ (exists), A is not ∀ (all), ∂ is not δ (delta), ∇ is not Δ (capital delta), and Latin v is not Greek ν.
#v(1mm)
Capital Greek Σ and Π inspire the enlarged operators ∑ and ∏. They are instructions to add or multiply the indexed terms, not ordinary unknowns.

#v(1fr)
#page-footer([See related chapters for the precise domains, assumptions and conventions.])
