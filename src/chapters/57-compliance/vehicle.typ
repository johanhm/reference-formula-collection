#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("BUSINESS, PEOPLE & SAFETY", "Vehicle Approval & EMC", "57B", "Type approval · conformity of production · emission · immunity · tests")
#sheet(
  wide-card("57B-01", "Type approval & the E mark",
    [$ "vehicle on the road" = "type approval" + "conformity of production" $],
    [In Europe a maker cannot approve a vehicle alone: an authority does it, based on tests of a technical service. Approvals of UN Regulations are accepted by all states that apply the same regulation. The USA uses self-declaration instead.],
    [Left: from the first test to use. Right: reading an approval mark (example of the regulation).]),
  fig-card("57B-02", "Conformity of production (CoP)",
    [$ "series part" = "approved type" $],
    [Proof that every piece still equals the approved one. The authority audits before the approval and later at least every three years, depending on risk. ISO 9001 or IATF 16949 can replace part of it. Without CoP the approval is lost.],
    [Control loop during the whole production time.]),
  fig-card("57B-03", "EMC: electromagnetic compatibility",
    [$ L = 20 log_10 (U/(1 thin upright("µV"))) thin upright("dBµV") $],
    [Every device must work next to others. Three things are needed for a disturbance: source, path and victim. Remove one of them. Cheapest is the source: small current loops, slow edges, filter at the connector, closed shield.],
    [Two paths, two directions: four kinds of test.]),
  fig-card("57B-04", "Emission limit for vehicle parts",
    [$ L_1 = 62 - 25.13 log_10 (f\/30), quad L_2 = 52 + 15.13 log_10 (f\/75) $],
    [Limits of UN Regulation No. 10 for electronic parts, antenna at 1 m, $f$ in MHz: $L_1$ up to 75, $L_2$ up to 400, then 63 dBµV/m, only 1.4 mV/m. Carmakers ask for much less, to protect their own receivers (CISPR 25).],
    [Broadband: motors, converters. Narrowband: clocks.]),
  fig-card("57B-05", "Immunity: how strong is the field?",
    [$ E = sqrt(30 P G)/r $],
    [$E$ field [V/m] at distance $r$ [m] for power $P$ [W] and antenna gain $G$: 30 W at 1 m give 30 V/m. Vehicles must stand radio masts and phones, a field 20 000 times stronger than the one they may emit.],
    [Typical test levels; vehicle: UN Regulation No. 10.]),
  wide-card("57B-06", "Major tests for a vehicle component",
    [$ "passed" = "function class agreed" + "class reached" $],
    [Before the test, write down for every function what may happen: works without change, disturbed but recovers by itself, or needs a restart. Otherwise nobody can say whether the part passed. Values and pulses: see 30R7.],
    [Typical values; the agreed edition of the standard or the customer specification decides.]),
)
#page-footer([Filters and shielding: see 30I and 28B. Reliability tests: see 30R4. Functional safety: see 46B. Full titles of all rules: see 62B and 62E.])
