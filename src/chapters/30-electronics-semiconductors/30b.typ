#import "../../style/page.typ": page-header, page-footer, card
#let ec(n, title, formula, facts, plot, caption) = card(n, title, formula, facts, image("../../../assets/chapters/30/" + plot + ".svg", width: 100%, height: 33.6mm, fit: "contain"), caption)
#page-header("ELECTRICAL & SYSTEMS ENGINEERING", "Analog & power electronics", "30B", "Idealized amplifiers · conversion · logic")
#grid(columns: (1fr, 1fr), gutter: 2mm, row-gutter: 0mm,
  ec("30B-01", "Ideal operational amplifier", [$ v_o=A_("OL") dot (v_+-v_-), quad v_+ approx v_- $], [Negative feedback, unsaturated, high open-loop gain; input current ≈0. Finite bandwidth, slew and output voltage limits.], "30B-01", "Differential input and single output."),
  ec("30B-02", "Inverting / noninverting gain", [$ A_("inv")=-R_f/R_i, quad A_("non")=1+R_f/R_g $], [Ideal negative feedback, output not clipped. Input impedance for inverting stage $approx R_i$; noninverting ideally infinite.], "30B-02", "Example gains −2 and +2."),
  ec("30B-03", "Rectifiers and smoothing", [$ V_("DC") approx V_p-2 V_D, quad Delta V approx I_L/(2 f C) $], [Full-wave bridge with reservoir capacitor, light ripple and near-constant load current; $f$ line frequency, ripple peak-to-peak.], "30B-03", "Idealized rectification with capacitor droop."),
  ec("30B-04", "PWM buck converter", [$ V_o=D V_i, quad Delta I_L=(V_i-V_o)D/(L f_s) $], [Ideal steady continuous-conduction mode (CCM). $D=t_("on")/T_s$; ripple peak-to-peak; $0<D<1$.], "30B-04", "Duty D=0.4; ideal average = 0.4 Vi."),
  ec("30B-05", "Boost converter", [$ V_o=V_i/(1-D), quad Delta I_L=V_i D/(L f_s) $], [Ideal CCM, periodic steady state, $0<=D<1$. Real voltage gain and efficiency limited by resistance, losses, duty.], "30B-05", "Ideal gain diverges as duty approaches one."),
  ec("30B-06", "Switch losses", [$ P_("cond")=I_("rms")^2 R_("on"), quad P_("sw") approx 1/2 V I (t_r+t_f) f_s $], [MOSFET resistive conduction; switching formula triangular overlap estimate; additional gate, capacitance, diode recovery losses.], "30B-06", "Ideal switch controlled by gate signal."),
  ec("30B-07", "Digital logic & noise margins", [$ N M_H=V_(O H)-V_(I H), quad N M_L=V_(I L)-V_(O L) $], [Logical input/output thresholds in volts. Stable design positive margins; propagation delay measured between 50% transitions.], "30B-07", "Ideal inverter transfer characteristic."),
  ec("30B-08", "ADC resolution & sampling", [$ Delta=V_("FS")/2^N, quad S N R_("ideal") approx 6.02 N+1.76 $], [Uniform N-bit ADC; Δ [V]. Ideal quantization noise $Delta/sqrt(12)$ RMS; SNR [dB] for full-scale sine, no distortion.], "30B-08", "Analog input and illustrative zero-order hold."),
)
#page-footer([SI units unless stated; diagrams idealized. Formula conditions are specified per card.])
