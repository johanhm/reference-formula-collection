#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/32/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Signals & sampling", "32A", "Continuous and discrete · spectra and convolution")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("32A-01", "Signal energy and power", [$ E=integral_(-infinity)^infinity abs(x(t))^2 dif t, quad P=lim_(T->infinity) 1/T integral_(-T/2)^(T/2) abs(x)^2 dif t $], [Signal-energy units amplitude²·s; mean-square power amplitude² (physical watts only with impedance normalization). Discrete use sums.], "32A-01", "Finite-energy pulse (area under curve)."),
  ec("32A-02", "Sampling theorem", [$ x[n]=x(n T_s), quad f_s=1/T_s, quad f_s>2 B $], [Uniform samples, bandlimited baseband signal |f|≤B [Hz]. Ideal reconstruction by sinc; anti-alias filtering before ADC.], "32A-02", "Samples at equal time spacing."),
  ec("32A-03", "Aliasing", [$ f_("alias")=abs(f-k f_s), quad f_("alias")<=f_s/2 $], [Choose integer k folding real-tone frequency into Nyquist band. Frequencies separated by integer $f_s$ share samples.], "32A-03", "At ωt = 0, π/2, π, 3π/2, 2π, samples coincide."),
  ec("32A-04", "LTI convolution", [$ y[n]=sum_(k=-infinity)^infinity x[k] h[n-k] $], [Linear time-invariant discrete system; h impulse response. Continuous analog uses convolution integral. Output superposition of shifted impulses.], "32A-04", "Convolution combines input with impulse response."),
  ec("32A-05", "Fourier transform", [$ X(f)=integral_(-infinity)^infinity x(t)e^(-j 2 pi f t) dif t $], [Inverse uses $+j 2 pi f t$ and integration over f. Real signal: $X(-f)=X(f)^*$. Transform units amplitude·s.], "32A-05", "Real cosine: symmetric spectral lines."),
  ec("32A-06", "DFT and inverse", [$ X[k]=sum_(n=0)^(N-1) x[n] e^(-j 2pi k n/N) $], [$x[n]=1/N sum_k X[k]e^(j 2pi k n/N)$. Bin spacing $Delta f=f_s/N$; bins above N/2 map to negative frequencies.], "32A-06", "N=8, real one-bin cosine gives conjugate pair."),
  ec("32A-07", "Parseval & correlation", [$ sum_n abs(x[n])^2=1/N sum_k abs(X[k])^2 $], [N-point DFT convention above. Cross-correlation $r_(x y)[l]=sum_n x[n+l] y[n]^*$; autocorrelation $y=x$.], "32A-07", "Autocorrelation of a length-three unit pulse."),
  ec("32A-08", "Spectral leakage & windowing", [$ x_w[n]=x[n]w[n], quad w_("Hann")[n]=1/2(1-cos(2pi n/(N-1))) $], [Symmetric Hann, N>1. Reduces sidelobes at cost of mainlobe width; correct coherent gain for tone amplitude. Zero-padding interpolates bins.], "32A-08", "Time-domain windows."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
