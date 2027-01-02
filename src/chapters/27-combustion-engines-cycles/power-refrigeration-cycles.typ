#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("THERMAL & FLUID ENGINEERING", "Power & Refrigeration Cycles", "27B", "Otto · Diesel · steam · gas turbine · jet engine · heat pump")
#sheet(
  fig-card("27B-01", "Otto cycle (gasoline engine)", picture: "engines/otto-cycle",
    [$ eta = 1 - 1/r^(gamma-1) $],
    [Ideal cycle with air: isentropic compression 1–2, heat at constant volume 2–3, isentropic expansion 3–4, heat rejection 4–1. Only the compression ratio $r$ counts; knocking limits it. Real engines reach 60 to 70% of this.],
    [$r = 10$, $gamma = 1.4$: ideal efficiency 60%.]),
  fig-card("27B-02", "Diesel cycle", picture: "engines/diesel-cycle",
    [$ eta = 1 - 1/r^(gamma-1) thin (r_c^gamma - 1)/(gamma (r_c - 1)) $],
    [As Otto, but fuel burns while the piston already moves: heat at constant pressure 2–3 with cutoff ratio $r_c = v_3\/v_2$. For equal $r$ it is less efficient than Otto, but it compresses only air, so $r$ can be much higher without knocking.],
    [$r = 18$, $r_c = 2$: ideal efficiency 63%.]),
  wide-card("27B-03", "Rankine cycle (steam power plant)", picture: "engines/rankine-steam-cycle",
    [$ eta = (w_t - w_p)/q_"in" = ((h_3 - h_4) - (h_2 - h_1))/(h_3 - h_2) $],
    [1–2 pump, 2–3 boiler, 3–4 turbine, 4–1 condenser. Pumping a liquid takes little work (here 0.3% of the turbine work), which makes the cycle practical. Hotter and higher-pressure steam, reheating and a cold condenser raise the efficiency. Take $h$ from water tables.],
    [Ideal cycle: steam 30 bar, 400 °C; condenser 0.1 bar, 46 °C; efficiency 34%. The gray area is the net work.]),
  fig-card("27B-04", "Brayton cycle (gas turbine)", picture: "engines/brayton-gas-turbine-cycle",
    [$ eta = 1 - r_p^(-(gamma-1)\/gamma), quad r_p = p_2/p_1 $],
    [Compressor 1–2, combustion at constant pressure 2–3, turbine 3–4. The compressor takes 40 to 60% of the turbine work, so good blades matter much. Using the hot exhaust in a steam cycle (combined cycle) gives above 60%.],
    [$r_p = 8$, 1300 K, no losses: ideal efficiency 45%.]),
  fig-card("27B-05", "Jet engine thrust", picture: "engines/jet-engine-thrust",
    [$ F = dot(m) (c_e - c_0) + (p_e - p_0) A_e, quad eta_p = 2/(1 + c_e\/c_0) $],
    [$c_0$ flight speed, $c_e$ exhaust speed, $A_e$ exit area; fuel mass neglected. Propulsive efficiency $eta_p$ is best when much air is accelerated only a little: large fans. A rocket carries all its mass, so $c_0$ drops out: $F = dot(m) c_e + (p_e - p_0) A_e$.],
    [Share of the jet power that moves the aircraft.]),
  wide-card("27B-06", "Refrigerator & heat pump (vapor compression)", picture: "engines/vapor-compression-refrigeration",
    [$ "COP"_"cool" = (h_1 - h_4)/(h_2 - h_1), quad "COP"_"heat" = (h_2 - h_3)/(h_2 - h_1) $],
    [1–2 compressor, 2–3 condenser, 3–4 throttle valve with $h_4 = h_3$, 4–1 evaporator. The coefficient of performance is heat moved per unit of work. A smaller temperature lift means a better COP: about 2 to 3% per kelvin.],
    [Ideal cycle with R-134a between −19 °C and 31 °C: 1 kWh of work moves 4 kWh out of the cold room and delivers 5 kWh of heat.]),
)
#page-footer([Air-standard cycles: ideal gas, constant heat capacity, $gamma = 1.4$. Upper limit for every cycle: Carnot, see 22B-01. Turbine and compressor efficiency: see 26B.])
