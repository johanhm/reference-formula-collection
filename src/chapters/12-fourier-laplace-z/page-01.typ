#import "../../style/page.typ": page-header, page-footer, card
#page-header("MATHEMATICS", "Fourier, Laplace & Z transforms", "12.01", "Fourier series, spectra and sampling")
#grid(columns: (1fr, 1fr), gutter: 1mm, row-gutter: 0mm,
  card("01", "Real Fourier series", [$ f(t)=a_0/2+sum_(n=1)^infinity (a_n cos(n omega_0 t)+b_n sin(n omega_0 t)) $], [
  Period $T$, $omega_0=2pi/T$. \
  $a_n=2/T integral_T f(t) cos(n omega_0 t) dif t$. \
  $b_n=2/T integral_T f(t) sin(n omega_0 t) dif t$.
  ], image("../../../assets/chapters/12/12.01.01.svg", width: 100%, height: 33.6mm, fit: "contain"), [Odd harmonics approximate square wave]),
  card("02", "Complex Fourier series", [$ f(t)=sum_(n in ZZ) c_n e^(i n omega_0 t), quad c_n=1/T integral_T f(t)e^(-i n omega_0 t)dif t $], [
  $c_0$ is mean; real signal gives $c_(-n)=overline(c_n)$. \
  Piecewise smooth: converges to midpoint at jumps. \
  $c_n=(a_n-i b_n)/2$ for $n>0$.
  ], image("../../../assets/chapters/12/12.01.02.svg", width: 100%, height: 33.6mm, fit: "contain"), [Symmetric magnitude spectrum for real signal]),
  card("03", "Fourier transform", [$ F(omega)=integral_(-infinity)^infinity f(t)e^(-i omega t)dif t $], [
  Inverse: $f(t)=1/(2pi)integral F(omega)e^(i omega t)dif omega$. \
  Absolutely integrable functions; extended in $L^2$. \
  Angular frequency $omega=2pi nu$ (rad/s).
  ], image("../../../assets/chapters/12/12.01.03.svg", width: 100%, height: 33.6mm, fit: "contain"), [A Gaussian transforms into a Gaussian]),
  card("04", "Transform properties", [$ cal(F){f'}=i omega F, quad cal(F){f(t-t_0)}=e^(-i omega t_0)F $], [
  Derivative rule assumes boundary terms vanish. \
  $cal(F){e^(i omega_0 t) f(t)}=F(omega-omega_0)$. \
  $cal(F){f(a t)}=1/abs(a) F(omega/a)$, $a!=0$.
  ], image("../../../assets/chapters/12/12.01.04.svg", width: 100%, height: 33.6mm, fit: "contain"), [Modulation shifts frequency spectrum]),
  card("05", "Convolution & Parseval", [$ (f*g)(t)=integral f(tau)g(t-tau)dif tau, quad cal(F){f*g}=F G $], [
  Energy: $integral abs(f)^2 dif t=1/(2pi) integral abs(F)^2 dif omega$. \
  Valid with integrability or suitable $L^2$ extension. \
  In LTI systems, output is input convolved with impulse response.
  ], image("../../../assets/chapters/12/12.01.05.svg", width: 100%, height: 33.6mm, fit: "contain"), [Two unit rectangular pulses convolve to triangle]),
  card("06", "Discrete Fourier transform", [$ X_k=sum_(n=0)^(N-1) x_n e^(-i 2pi k n/N) $], [
  Inverse: $x_n=1/N sum_(k=0)^(N-1) X_k e^(i 2pi k n/N)$. \
  Bin spacing $Delta nu=f_s/N$. \
  FFT is an efficient DFT algorithm, typically $O(N log N)$.
  ], image("../../../assets/chapters/12/12.01.06.svg", width: 100%, height: 33.6mm, fit: "contain"), [Two spectral peaks for a real sinusoid]),
  card("07", "Sampling & aliasing", [$ f_s>2 f_(m a x), quad nu_(a l i a s)=abs(nu-m f_s) $], [
  Band-limited signal; ideal reconstruction requires Nyquist. \
  Choose integer $m$ placing alias in $[0,f_s/2]$. \
  Anti-alias filter before sampling.
  ], image("../../../assets/chapters/12/12.01.07.svg", width: 100%, height: 33.6mm, fit: "contain"), [3 Hz and 5 Hz coincide at 8 Hz sample rate]),
  card("08", "Windowing & leakage", [$ x_w [n]=x[n]w[n], quad w_H [n]=(1-cos(2pi n/(N-1)))/2 $], [
  Hann window tapers endpoints (N>1). \
  Multiplication in time spreads convolution in frequency. \
  Trade narrower main lobe for lower sidelobes.
  ], image("../../../assets/chapters/12/12.01.08.svg", width: 100%, height: 33.6mm, fit: "contain"), [Rectangular versus Hann window]),
)
#page-footer([Symbols and conditions follow local definitions. Vectors are Cartesian unless stated otherwise.])
