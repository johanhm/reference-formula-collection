#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Kalman Filter & State Estimation", "33E", "Predict · update · sensor fusion · nonlinear filters · LQG")
#sheet(
  wide-card("33E-01", "The Kalman filter on one page", picture: "control/kalman-filter-predict-update", rows: 2,
    [$ bold(x)_k = F bold(x)_(k-1) + B bold(u)_k + bold(w)_k, quad bold(z)_k = H bold(x)_k + bold(v)_k $],
    [Best linear estimator (minimum mean square error) for white noise $bold(w) tilde (0, Q)$, $bold(v) tilde (0, R)$ and a correct linear model; the best of all if the noise is normal. It weights the model and the sensor by their uncertainty, step by step, without storing old data.],
    [$P$ is the covariance of the estimation error. Take $R$ from the sensor; tune $Q$ until the innovation $z - H hat(x)^-$ looks like white noise with covariance $H P^- H^T + R$.]),
  fig-card("33E-02", "Complementary filter", picture: "control/complementary-filter-tilt-angle",
    [$ hat(theta)_k = alpha (hat(theta)_(k-1) + omega_k T) + (1-alpha) theta_"acc", quad alpha = tau/(tau + T) $],
    [Joins two sensors that are good in different frequency ranges. The two filters add up to one, so no phase is lost. One tuning value; the simplest useful sensor fusion for tilt angles.],
    [Gyroscope for fast motion, gravity for the long term.]),
  fig-card("33E-03", "Nonlinear Kalman filters", picture: "control/linearized-and-sigma-point-uncertainty",
    [$ F_k = lr((partial f)/(partial x) |)_(hat(x)), quad H_k = lr((partial h)/(partial x) |)_(hat(x)^-) $],
    [EKF: linearize at the estimate, then use the same equations. Can diverge after a poor start. UKF: pass $2 n + 1$ chosen points through the true function; no derivatives and more accurate for strong curvature.],
    [Radar, GPS and battery models are nonlinear.]),
  fig-card("33E-04", "Particle filter", picture: "control/particle-filter-resampling",
    [$ w_i prop p(z | x_i), quad hat(x) = sum_i w_i x_i, quad N_"eff" = 1/(sum_i w_i^2) $],
    [Thousands of guesses are moved, weighted by the measurement and redrawn. Handles any noise and several hypotheses at once, such as robot localization in a map. Cost grows quickly with state dimension.],
    [Two peaks remain possible after the update.]),
  fig-card("33E-05", "LQG control", picture: "control/lqg-estimator-and-gain",
    [$ bold(u) = -K hat(bold(x)), quad "poles" = op("eig")(A - B K) union op("eig")(A - L C) $],
    [Kalman filter plus LQR. Separation principle: for a linear plant with normal noise and quadratic cost, both parts can be designed alone and are optimal together. Check the margins: LQG guarantees none.],
    [Estimate first, then control.]),
)
#page-footer([Simulation: speed changes randomly, sensor noise 6 m. Bayesian updating: see 13D. Recursive least squares: see 33B.])
