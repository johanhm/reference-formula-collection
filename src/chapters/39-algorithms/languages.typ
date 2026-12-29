#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("COMPUTING & ENGINEERING METHODS", "Languages & Compilers", "39C", "Compiled · just in time · interpreted · memory · types")
#sheet(
  wide-card("39C-01", "From source code to the processor: three ways",
    [$ T_"total" = T_"start" + N thin t_"operation" $],
    [A processor understands only machine code. A compiler translates everything before the start; an interpreter translates step by step while running; a JIT compiler starts as an interpreter and compiles the parts that run often.],
    [The way belongs to the tool, not to the language: for most languages several exist.]),
  fig-card("39C-02", "What a compiler does",
    [$ "text" -> "tree" -> "optimized" -> "machine code" $],
    [It checks grammar and types, removes useless work and chooses registers. The linker joins all parts and libraries. A cross compiler creates code for another processor, such as a microcontroller.],
    [Example for an Arm Cortex-M; x and a in r1 and r2.]),
  fig-card("39C-03", "Start time against speed",
    [$ N_"even" = (T_"start,B" - T_"start,A")/(t_A - t_B) $],
    [Short scripts: start time and your own working time count. Long calculations: speed counts. Typical loops in plain Python need 10 to 100 times longer than in C; with libraries such as NumPy the loop itself runs in compiled code.],
    [Schematic courses of three programs.]),
  fig-card("39C-04", "Who cleans up the memory?",
    [$ "leak: " M(t) = M_0 + dot(M) t -> "crash" $],
    [Local variables live on the stack and vanish by themselves; large or long-lived data live on the heap and must be released. Embedded systems often forbid the heap after the start, so memory use stays predictable.],
    [Solid: collector. Dashed: exact release.]),
  fig-card("39C-05", "Types: when are errors found?",
    [$ "type" = "values" + "allowed operations" $],
    [A type says what a value means: whole number, text, list. Early checks find errors before the customer does and help tools and AI assistants. A type for units (meter, foot) prevents classic accidents.],
    [Strict: no silent conversion between types.]),
  wide-card("39C-06", "Which language for which job?",
    [$ "language" = "fits the problem, the team and the platform" $],
    [Learn one language well, then the second is easy: the ideas are the same. A good combination for engineers: Python for data and tests, C or C++ close to hardware, SQL for data, and a little shell for automation.],
    [Common languages in engineering and their usual use.]),
)
#page-footer([Speed of algorithms matters more than the language: see 39A. Floating-point numbers: see 14A. From driver to application: see 39D.])
