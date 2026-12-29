#import "../../style/page.typ": page-header, page-footer, card
#page-header("ENGINEERING METHODS", "Measurement & Uncertainty", "41.02", "Evaluating and reporting uncertainty")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Type A and Type B", [$ u_A=s/sqrt(n), quad u_B=U_"cert"/k $], [
  Type A: statistical analysis of observations, e.g. repeat test. \
  Type B: other information (certificate, bounds, resolution). \
  Both are standard uncertainties; A/B denotes evaluation method, not random/systematic.
  ], image("../../../assets/chapters/41/supplement-41.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Two methods of evaluating standard uncertainty]),
  card("02", "Type B: bounded input", [$ u_"rect"=a/sqrt(3), quad u_"tri"=a/sqrt(6), quad u_"res"=q/sqrt(12) $], [
  Uniform or symmetric triangular model on $[-a,a]$. \
  Rounding step $q$: uniform error on $[-q/2,q/2]$. \
  Certificate: $u=U/k$ if the stated factor is known.
  ], image("../../../assets/chapters/41/supplement-41.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Same bounds, distinct standard uncertainties]),
  card("03", "Correlated components", [$ u_+^2=u_1^2+u_2^2+2 rho u_1 u_2, quad u_-^2=u_1^2+u_2^2-2 rho u_1 u_2 $], [
  For sum or difference, $rho=(op("cov")(x_1,x_2))/(u_1 u_2)$. \
  Shared calibration may cancel in a difference. \
  $rho$ must belong to a valid covariance matrix.
  ], image("../../../assets/chapters/41/supplement-41.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Equal unit uncertainties: positive or negative correlation]),
  card("04", "Sensitivity and budget ranking", [$ c_i=frac(partial f, partial x_i), quad w_i=(c_i u_i)^2/u_c^2 $], [
  $c_i$ in output units / input units; $c_i u_i$ in output units. \
  $w_i$ is fractional variance share only if uncorrelated. \
  Largest share identifies useful improvements, not necessarily largest raw $u_i$.
  ], image("../../../assets/chapters/41/supplement-41.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Independent contributions: 0.6² + 0.8² = 1]),
  card("05", "Effective degrees of freedom", [$ nu_"eff" approx u_c^4/(sum_i (c_i u_i)^4/nu_i) $], [
  Welch–Satterthwaite, independent components. \
  Repeated iid mean: $nu_i=n-1$; well-known Type B: large $nu_i$. \
  For approximately normal output use $k=t_(1-alpha/2,nu_"eff")$.
  ], image("../../../assets/chapters/41/supplement-41.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Tabulated 95% t-factor, linearly interpolated]),
  card("06", "Coverage versus confidence", [$ P(Y in [y-U,y+U]) approx p, quad U=k u_c $], [
  Coverage describes the assigned measurand distribution. \
  Frequentist confidence describes repeated interval procedure coverage. \
  Normal $k=1.96$ gives 95%; use quantiles for skewed outputs.
  ], image("../../../assets/chapters/41/supplement-41.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Equal standard deviation; different coverage at same k]),
  card("07", "Repeatability & reproducibility", [$ s_R^2=s_r^2+s_"between"^2 $], [
  Repeatability: same method, instrument, operator, site, short time. \
  Reproducibility: changed site/operator/system as specified. \
  Variance sum assumes independent random effects and stable process.
  ], image("../../../assets/chapters/41/supplement-41.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Between-condition effects broaden spread]),
  card("08", "Calibration and traceability", [$ x_"corr"=x_"ind"+Delta x, quad u(x_"corr")>=0 $], [
  Additive correction example; calibration relates indications to references and uncertainties, not adjustment. \
  Traceability needs documented unbroken calibration chain, each with uncertainty. \
  Record method, reference, environmental conditions and dates.
  ], image("../../../assets/chapters/41/supplement-41.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Metrological traceability of a result]),
)
#page-footer([See chapter 13 for statistical foundations; NIST TN 1297, VIM and NIST/SEMATECH handbook for methods.])
