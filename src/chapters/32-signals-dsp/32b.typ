#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/32/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Digital filters & spectra", "32B", "Transfer functions · stability · frequency response")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("32B-01", "Z transform and transfer", [$ X(z)=sum_n x[n]z^(-n), quad H(z)=Y(z)/X(z) $], [Specify region of convergence; DTFT on $z=e^(j Omega)$ only if unit circle included. Rational H under zero initial conditions.], "32B-01", "Stable causal example poles inside unit circle."),
  ec("32B-02", "FIR digital filter", [$ y[n]=sum_(k=0)^M b_k x[n-k], quad H(z)=sum_(k=0)^M b_k z^(-k) $], [No recursion, finite impulse length M+1; stable for finite coefficients. Symmetric coefficients yield linear phase.], "32B-02", "Example: length-five moving average."),
  ec("32B-03", "IIR digital filter", [$ y[n]=sum_(k=0)^M b_k x[n-k]-sum_(k=1)^N a_k y[n-k] $], [$a_0=1$, rational H. Causal stable iff all uncancelled poles inside unit circle. Numerical quantization may alter poles.], "32B-03", "One-pole IIR response, a=0.7."),
  ec("32B-04", "Moving-average response", [$ abs(H(e^(j Omega)))=abs((sin(N Omega/2))/(N sin(Omega/2))) $], [N equal weights 1/N. DC limit 1; group delay (N−1)/2 samples; zeros at $Omega=2pi k/N$ except DC multiples of 2π.], "32B-04", "N=5; periodic nulls reject specific frequencies."),
  ec("32B-05", "Frequency in discrete time", [$ Omega=2 pi f/f_s, quad H(e^(j Omega))=sum_n h[n]e^(-j Omega n) $], [$Omega$ [rad/sample], normalized to f_s. Magnitude in dB $20 log_10 abs(H)$; phase unwrap before differentiation.], "32B-05", "Illustrative low-pass magnitude on Nyquist interval."),
  ec("32B-06", "Group delay", [$ tau_g (Omega)=-(dif arg H(e^(j Omega)))/(dif Omega) $], [Units samples; convert to seconds by multiplying $T_s$. Linear-phase FIR group delay constant away from magnitude zeros.], "32B-06", "Phase slope −2 → delay two samples."),
  ec("32B-07", "PSD periodogram (two-sided)", [$ S_(x x) [k]=abs(X_w [k])^2/(f_s sum_n w[n]^2) $], [Windowed DFT; units amplitude²/Hz, white-noise density independent of bin width. One-sided double interior bins only.], "32B-07", "Example noisy periodogram; averaging lowers variance."),
  ec("32B-08", "Decimation and interpolation", [$ y[n]=x[M n], quad f_("out")=f_s/M $], [Low-pass anti-alias before downsample M; interpolation upsample L by inserting zeros, filter images, scale appropriate gain.], "32B-08", "Integer decimation chain; cutoff ≤ fs/(2M)."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
