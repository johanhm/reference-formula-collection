#import "../../style/page.typ": page-header, page-footer, card
#page-header("ENGINEERING METHODS", "Measurement & Uncertainty", "41.03", "Experiment design and model validation")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Randomize, replicate, block", [$ y_(i j)=mu+tau_i+b_j+epsilon_(i j) $], [
  Randomization reduces confounding with time/order; independent replication estimates error. \
  Block nuisance conditions before allocating treatments. \
  Additive randomized block model assumes no treatment–block interaction.
  ], image("../../../assets/chapters/41/supplement-41.03.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Randomized order of treatments inside each complete block]),
  card("02", "Factorial main & interaction effects", [$ E_A=overline(y)_(A+)-overline(y)_(A-), quad E_(A B)=overline(y)_(A B+)-overline(y)_(A B-) $], [
  Balanced coded levels $x_i in {-1,+1}$. \
  In regression with ±1 coding, $beta_A=E_A/2$. \
  Interaction: effect of A changes with B; nonparallel lines.
  ], image("../../../assets/chapters/41/supplement-41.03.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Nonparallel lines reveal A × B interaction]),
  card("03", "Balanced two-way ANOVA", [$ op("SS")_T=op("SS")_A+op("SS")_B+op("SS")_(A B)+op("SS")_E $], [
  Fixed factors A, B with $a,b$ levels; $r$ independent replicates/cell. \
  Corrected total df $a b r-1$; A: $a-1$; B: $b-1$. \
  AB: $(a-1)(b-1)$; error: $a b(r-1)$.
  ], image("../../../assets/chapters/41/supplement-41.03.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Illustrative partition of observed variation]),
  card("04", "ANOVA F test", [$ F_A=(op("SS")_A/(a-1))/(op("SS")_E/(a b(r-1))) $], [
  Null: all A effects equal zero; use appropriate numerator and denominator df. \
  Fixed balanced design, independent normal equal-variance errors. \
  Inspect interaction first; significance does not imply practical importance.
  ], image("../../../assets/chapters/41/supplement-41.03.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Large F values fall in right rejection tail]),
  card("05", "Quadratic response surface", [$ hat(y)=beta_0+sum_i beta_i x_i+sum_i beta_(i i)x_i^2+sum_(i<j) beta_(i j)x_i x_j $], [
  Coded continuous factors; assess curvature with center points. \
  Axial + factorial + center runs estimate quadratic model. \
  Stationary point: gradient zero; Hessian classifies optimum.
  ], image("../../../assets/chapters/41/supplement-41.03.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Central composite design: corners, axial and center points]),
  card("06", "Lack of fit vs pure error", [$ op("SS")_E=op("SS")_"LOF"+op("SS")_"PE", quad F=(op("SS")_"LOF"/op("df")_"LOF")/(op("SS")_"PE"/op("df")_"PE") $], [
  With $m$ distinct settings, $N$ observations, $p$ fitted parameters: \
  df PE=$N-m$, df LOF=$m-p$; require both positive. \
  Independent homoscedastic normal errors for usual F inference.
  ], image("../../../assets/chapters/41/supplement-41.03.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Replication separates residual scatter from systematic misspecification]),
  card("07", "Residual diagnostics", [$ e_i=y_i-hat(y_i), quad r_i=e_i/(s sqrt(1-h_(i i))) $], [
  For full-rank OLS, $h_(i i)$ diagonal of hat matrix; $s^2=op("SSE")/(N-p)$. \
  Plot residuals versus fitted values and run order; look for trend or changing spread. \
  Check independence, outliers, normality for inference.
  ], image("../../../assets/chapters/41/supplement-41.03.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Fanning residual spread suggests heteroscedasticity]),
  card("08", "Weighted least squares", [$ hat(beta)=(X^T W X)^(-1) X^T W y, quad w_i=1/sigma_i^2 $], [
  Linear model, known relative variances, independent errors, full column rank. \
  Fit with QR or stable solve rather than explicit inverse. \
  For correlated errors use generalized LS, $W=Sigma^(-1)$.
  ], image("../../../assets/chapters/41/supplement-41.03.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Weights decrease as measurement variance increases]),
)
#page-footer([See chapter 13 for statistical foundations; NIST TN 1297, VIM and NIST/SEMATECH handbook for methods.])
