#import "../../style/page.typ": page-header, page-footer, card
#let mc(n,title,formula,facts,diagram,caption) = card(n,title,formula,facts,image("../../../assets/chapters/20/" + diagram + ".svg",height:33.6mm,width:100%,fit:"contain"),caption)
#page-header("MECHANICS", "Acoustics", "20", "Sound propagation · levels · resonant spaces")
#grid(columns:(1fr,1fr),gutter:2mm,row-gutter:0mm,
 mc("01","Sound speed",[$ c=sqrt(K_s/rho), quad c=sqrt(gamma R_s T) $],[Fluid small-signal adiabatic sound speed m/s; bulk modulus Pa; second form ideal gas, $T$ K, $R_s$ J/(kg K).],"acoustics-01",[Ideal-gas estimate for dry air.]),
 mc("02","Acoustic intensity",[$ I=p_(r m s)^2/(rho c) $],[Progressive plane wave in lossless medium; RMS pressure Pa; acoustic impedance $rho c$ Pa·s/m; intensity W/m².],"acoustics-02",[Intensity is proportional to squared pressure.]),
 mc("03","Sound pressure level",[$ L_p=20 log_10 (p_(r m s)/p_0) $],[In air $p_0=20$ µPa; SPL dB re 20 µPa. Relative to fixed reference; use correct medium reference, weighting and time average.],"acoustics-03",[Each factor ten in pressure adds 20 dB.]),
 mc("04","Incoherent decibel addition",[$ L_(t o t)=10 log_10 (sum_i 10^(L_i/10)) $],[Add equivalent mean-square pressure levels or power levels of independent sources with same reference. Coherent waves require phase.],"acoustics-04",[Two equal independent sources add 3.01 dB.]),
 mc("05","Spherical spreading",[$ I=W/(4 pi r^2), quad Delta L=-20 log_10 (r_2/r_1) $],[Isotropic point source, free field, far enough from source, no absorption or reflection. Power W, radius m.],"acoustics-05",[Doubling distance reduces level by ≈6 dB.]),
 mc("06","Acoustic Doppler shift",[$ f_o=f_s (c+v_o)/(c-v_s) $],[Classical propagation in stationary medium; observer and source axial velocities positive toward one another (m/s). Subsonic sources.],"acoustics-06",[Frequency rises for an approaching source.]),
 mc("07","Air-column modes",[$ f_n=n c/(2 L), quad f_n=(2 n-1)c/(4 L) $],[First formula open–open pipe; second closed–open, $n=1,2,...$. Ideal pressure nodes at openings; apply end correction for real geometry.],"acoustics-07",[Pressure-amplitude envelopes: open–open, closed–open.]),
 mc("08","Sabine reverberation time",[$ T_60=0.161 V/A, quad A=sum_i alpha_i S_i $],[$T_60$ s, volume m³, equivalent absorption area m², $alpha_i$ absorption coefficient. Diffuse-field, low mean absorption approximation in SI.],"acoustics-08",[Adding absorption shortens reverberation.]),
)
#page-footer([State reference pressure, medium and frequency/time weighting whenever reporting sound levels.])
