#import "/src/style/page.typ": page-header, page-footer, sheet, panel
#page-header("REFERENCE APPENDICES", "Process Plant & Safety Symbols", "61E", "Valves · equipment · instruments · safety signs")
#sheet(
  panel("61E-01", "Pipes & valves",
    [Style of ISO 10628-2, "Diagrams for the chemical and petrochemical industry — Part 2: Graphical symbols". Company standards differ: always check the legend of the drawing.]),
  panel("61E-02", "Process equipment",
    [A block diagram shows steps, a process flow diagram (PFD) main streams and equipment, a piping and instrumentation diagram (P&ID) every pipe, valve and instrument.]),
  panel("61E-03", "Instruments",
    [ANSI/ISA-5.1, "Instrumentation and Control – Symbols and Identification". First letter, measured: F flow, L level, P pressure, T temperature, A analysis, S speed. Next: I indicate, R record, C control, T transmit, A alarm, S switch, V valve.]),
  panel("61E-04", "Reading example: level control of a tank",
    [Solid lines are pipes, dashed lines signals. All instruments of one loop share its number. Two controllers in series form a cascade, see 33C.]),
  panel("61E-05", "Safety signs & marks on equipment",
    [Shapes and colors of ISO 7010, "Graphical symbols — Safety colours and safety signs — Registered safety signs"; marks of IEC 60417, "Graphical symbols for use on equipment". Real signs are colored as noted.]),
)
#page-footer([Learning sheet, redrawn: use certified signs in practice. SELV: safety extra-low voltage. FIC 101 means flow indicating controller, loop 101. Full titles: see 62.])
