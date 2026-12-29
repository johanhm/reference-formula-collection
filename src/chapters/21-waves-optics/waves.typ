#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/21/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Wave propagation", "21", "Mechanical, acoustic and electromagnetic waves")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Travelling sinusoid",[$ y=A cos(k x-omega t+phi), quad v=omega/k=f lambda $],[$k=2 pi/lambda$ rad/m; wavelength m, frequency Hz. Positive x propagation; phase fronts move at v.],"waves-01",[The wave translates by λ/4.]),
 mc("02","One-dimensional wave equation",[$ (partial^2 y)/(partial t^2)=v^2 (partial^2 y)/(partial x^2) $],[Linear lossless nondispersive medium with constant speed; solution $y=F(x-v t)+G(x+v t)$.],"waves-02",[Arbitrary waveform translates without distortion.]),
 mc("03","Taut string speed",[$ v=sqrt(F_T/mu), quad mu=m/L $],[Tension N, linear density kg/m. Small transverse displacements of a flexible uniform string with constant tension.],"waves-03",[Speed grows with square root of tension.]),
 mc("04","Dispersion",[$ v_p=omega/k, quad v_g=(dif omega)/(dif k) $],[Phase speed and group speed m/s. Group speed measures narrow-band envelope motion; not generally front or information speed.],"waves-04",[Slope is group speed; chord slope is phase speed.]),
 mc("05","Standing waves",[$ y=2 A sin(k x) cos(omega t), quad lambda_n=2 L/n $],[Equal counterpropagating waves; ideal fixed ends x=0,L; node spacing λ/2, fundamental $f_1=v/(2 L)$.],"waves-05",[First three fixed-end modes.]),
 mc("06","Interference & beats",[$ I=I_1+I_2+2 sqrt(I_1 I_2) cos(Delta phi), quad f_b=abs(f_1-f_2) $],[Intensity relation for coherent waves of same frequency, polarization and local impedance; beat frequency for two nearby frequencies.],"waves-06",[Envelope alternates through constructive/destructive interference.]),
 mc("07","Acoustic interface reflection",[$ R_p=(Z_2-Z_1)/(Z_2+Z_1), quad T_p=2 Z_2/(Z_1+Z_2) $],[Normal incidence plane pressure wave, fluids with real characteristic impedance $Z=rho c$. Power reflectance $R_p^2$; pressure amplitudes may exceed unity.],"waves-07",[Sign indicates reflected pressure inversion.]),
 mc("08","Electromagnetic wave energy",[$ I=c epsilon_0 E_(r m s)^2, quad E=c B $],[Uniform vacuum plane electromagnetic wave; electric field V/m, magnetic flux density T, intensity W/m². $c approx 2.998 times 10^8$ m/s.],"waves-08",[Fields transverse to propagation and each other.]),
)
#page-footer([Use the wave speed and impedance of the correct medium; linear superposition requires linear response.])
