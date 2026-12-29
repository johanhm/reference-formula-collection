#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Probability & statistics", "13.02", "Estimation, tests and regression")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Sample statistics", [$ overline(x)=1/n sum_i x_i, quad s^2=1/(n-1) sum_i (x_i-overline(x))^2 $], [
  $n>1$; unbiased sample variance for iid observations. \
  Population variance uses divisor $n$ if full population. \
  Standard deviation $s$ has original units.
  ], image("../../../assets/chapters/13/13.02.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Illustrative samples about mean 3]),
  card("02", "Covariance & correlation", [#text(size: 10.5pt)[$ op("Cov")(X,Y)=E[(X-mu_X)(Y-mu_Y)], quad rho=(op("Cov")(X,Y))/(sigma_X sigma_Y) $]], [
  $-1<=rho<=1$ if variances positive and finite. \
  Zero correlation need not imply independence. \
  Variance of sum adds twice covariance.
  ], image("../../../assets/chapters/13/13.02.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Positive correlation, not causation]),
  card("03", "Law of large numbers & CLT", [$ overline(X)_n -> mu, quad (overline(X)_n-mu)/(sigma/sqrt(n)) -> N(0,1) $], [
  IID observations with finite variance (standard CLT). \
  Mean standard error $sigma/sqrt(n)$. \
  LLN convergence in probability; CLT convergence in distribution.
  ], image("../../../assets/chapters/13/13.02.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [Sampling mean narrows as n increases]),
  card("04", "Confidence interval for mean", [$ overline(x) plus.minus t_(1-alpha/2,n-1) s/sqrt(n) $], [
  Normal iid data (exact Student interval); large n approximate. \
  Unknown variance uses Student t; known variance use z. \
  Repeated intervals contain true mean with target coverage.
  ], image("../../../assets/chapters/13/13.02.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Central 95% standard normal region]),
  card("05", "Hypothesis test", [$ t=(overline(x)-mu_0)/(s/sqrt(n)), quad op("df")=n-1 $], [
  Under $H_0$ and iid normal observations, Student t. \
  Reject if p-value ≤ significance level $alpha$. \
  Type I error: false rejection; power $=1-beta$.
  ], image("../../../assets/chapters/13/13.02.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Two-sided rejection tails (illustrative z limits)]),
  card("06", "Least-squares line", [$ hat(y)=a+b x, quad b=(sum_i (x_i-overline(x))(y_i-overline(y)))/(sum_i (x_i-overline(x))^2) $], [
  $a=overline(y)-b overline(x)$; denominator positive. \
  Minimizes sum of squared residuals. \
  For inference: linear mean, independent homoscedastic errors.
  ], image("../../../assets/chapters/13/13.02.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Vertical residuals to fitted straight line]),
  card("07", "Error metrics & fit", [$ op("RMSE")=sqrt(1/n sum_i e_i^2), quad op("MAE")=1/n sum_i abs(e_i) $], [
  $e_i=y_i-hat(y)_i$; both metrics have target units. \
  $R^2=1-op("SSE")/op("SST")$, $op("SST")=sum(y_i-overline(y))^2$. \
  Out-of-sample $R^2$ may be negative.
  ], image("../../../assets/chapters/13/13.02.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [Squared loss penalizes large residuals more]),
  card("08", "Propagation of uncertainty", [$ sigma_y^2 approx J Sigma_x J^T, quad J=nabla g^T $], [
  For $y=g(x)$, small uncertainties, first-order Taylor. \
  $Sigma_x$ covariance matrix; independent inputs give \
  $sigma_y^2 approx sum_i ((partial g)/(partial x_i))^2 sigma_i^2$.
  ], image("../../../assets/chapters/13/13.02.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Input uncertainty mapped through local sensitivity]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
