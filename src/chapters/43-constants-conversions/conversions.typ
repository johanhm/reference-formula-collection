#import "../../style/page.typ": page-header, page-footer
#page-header("REFERENCE", "Engineering Conversions", "43B", "Exact relationships · rounded factors · affine scales")
#set text(size:10pt)
#let group(n,title,body) = block(width:100%,breakable:false,below:3.5mm)[
  #grid(columns:(1fr,auto),text(size:11pt,weight:"bold",title),text(size:7.3pt,fill:luma(90),n))
  #v(.5mm)
  #line(length:100%,stroke:.5pt)
  #v(1mm)
  #body
]
#let t(..cells)=table(columns:(1.25fr,1.75fr),inset:1.25mm,stroke:.35pt,..cells)
#grid(columns:(1fr,1fr),gutter:4mm,
[
 #group("43.05","Length and area",[
 #t([1 inch (in)],[25.4 mm],[1 foot (ft)],[0.3048 m],[1 yard (yd)],[0.9144 m],[1 mile (mi)],[1609.344 m],[1 nautical mile],[1852 m],[1 hectare (ha)],[10 000 m²],[1 in²],[645.16 mm²])
 All these relations are exact (international foot and mile). Exponentiate the whole length conversion for areas and volumes.
 ])
 #group("43.06","Volume and flow",[
 #t([1 litre (L)],[0.001 m³],[1 mL],[1 cm³],[1 US liquid gallon],[3.785 411 784 L],[1 imperial gallon],[4.546 09 L],[1 ft³],[28.316 846 592 L],[1 L/min],[$10^(-3)/60$ m³/s])
 Gas volumetric flow depends on temperature and pressure; reference conditions must accompany standardized volume.
 ])
 #group("43.07","Mass, density and force",[
 #t([1 tonne (t)],[1000 kg],[1 lb (avoirdupois)],[0.453 592 37 kg],[1 oz (avoirdupois)],[0.028 349 523 125 kg],[1 g/cm³],[1000 kg/m³],[1 lbf],[$4.448 221 615 2605$ N],[1 kgf],[9.806 65 N])
 Force units lbf and kgf use conventional $g_n=9.80665$ m/s², not local gravity.
 ])
 #group("43.08","Pressure and stress",[
 #t([1 bar],[100 000 Pa],[1 mbar],[100 Pa],[1 atm],[101 325 Pa],[1 psi],[$approx$ 6894.757 Pa],[1 Torr],[$101325/760$ Pa],[1 MPa],[1 N/mm²])
 Gauge pressure $p_g=p_"abs"-p_"ambient"$. Absolute pressure is measured from vacuum. Avoid mixing them.
 ])
 #group("43.13","Viscosity and acceleration",[
 #t([1 centipoise (cP)],[1 mPa s],[1 centistokes (cSt)],[1 mm²/s],[Standard gravity gₙ],[9.806 65 m/s²],[1 kg·m/s²],[1 N],[1 lbf·ft],[$approx$ 1.355 818 N m])
 Dynamic viscosity $mu$, kinematic viscosity $nu=mu/rho$.
 ])
],
[
 #group("43.09","Energy, work and heat",[
 #t([1 Wh],[3600 J],[1 kWh],[3.6 MJ],[1 eV],[$1.602 176 634 times 10^(-19)$ J],[1 calorie (thermochemical)],[4.184 J],[1 Btu (IT)],[$approx$ 1055.056 J],[1 ft·lbf],[$approx$ 1.355 818 J])
 For torque use N m; for energy use J, despite identical dimensions. IT = International Table.
 ])
 #group("43.10","Power and rotation",[
 #t([1 kW],[1000 W],[1 hp (mechanical)],[$approx$ 745.6999 W],[1 PS (metric hp)],[$735.49875$ W],[1 rpm],[$2pi/60$ rad/s],[Power from torque],[$P=M omega$],[Practical kW],[$P_"kW"=(M_"N m" n_"rpm" pi)/30000$])
 Metric horsepower PS differs from mechanical horsepower.
 ])
 #group("43.11","Speed and angle",[
 #t([1 km/h],[$5/18$ m/s],[1 mph],[0.44704 m/s],[1 knot],[$1852/3600$ m/s],[1 degree],[$pi/180$ rad],[1 revolution],[$2pi$ rad],[Small angle (rad)],[$sin theta approx theta$])
 Degree/radian conversion is exact using π. Small-angle equality is only approximate.
 ])
 #group("43.12","Temperature scales and intervals",[
  Absolute readings:
  #v(.5mm)
  $ T_"K"=t_"C"+273.15 $ 
  $ t_"F"=(9/5)t_"C"+32 $
  $ T_"K"=(5/9)(t_"F"+459.67) $
  #v(.5mm)
  Intervals (no offset):
  $ Delta T_"K"=Delta t_"C"=(5/9)Delta t_"F" $
  Note: do not multiply absolute Celsius readings to compute temperature ratios. Use kelvin.
 ])
 #group("43.14","Electrical and thermal units",[
 #t([1 Ah],[3600 C],[1 mAh],[3.6 C],[1 µF],[$10^(-6)$ F],[1 kΩ],[1000 Ω],[1 W/(m K)],[1 W/(m °C)])
 Battery Ah is charge, not energy: $E=integral V dif Q$. Thermal conductivity uses temperature interval.
 ])
]
)
#v(2mm)
#block(width:100%,breakable:false)[
 #line(length:100%,stroke:.5pt)
 #v(1mm)
 *43.15 Conversion rule.* Multiply by factor when converting first-column unit to second-column unit; divide when reversing. Relations without ≈ are exact; rounded factors carry only stated precision. Prefixes and dimensions: chapter 2. Temperature and gauge pressure are offset scales; apply the appropriate affine relation rather than a pure ratio.
]
#v(1fr)
#page-footer([Source: NIST SP 811, Appendix B (unit conversion factors); BIPM SI Brochure.])
