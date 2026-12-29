#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("COMPUTING & ENGINEERING METHODS", "Building & Delivering Software", "39F", "CI/CD · licenses · version control · tests · tools · releases")
#sheet(
  wide-card("39F-01", "CI/CD: the assembly line for software",
    [$ "risk" prop "size of the change" times "time to detection" $],
    [Every change runs automatically through the same steps, like parts on a production line with inspection at each station. Small changes are easy to check and easy to take back. No step is done by hand, so nothing is forgotten.],
    [Gates before release: tests, review and, for safety-related products, a documented approval.]),
  wide-card("39F-02", "Software licenses compared",
    [$ "no license text" => "no permission" $],
    [A license is a contract about copying. Duties usually begin when you give the program to others. Permissive: do almost anything. Copyleft: improvements stay open. Keep a software bill of materials (SBOM), a parts list of all libraries.],
    [Common licenses, simplified: read the full text, and ask a lawyer for products.]),
  fig-card("39F-03", "Version control with Git",
    [$ "state" = sum "commits" $],
    [Every saved step can be read, compared and restored, so nobody needs files named final2. Work on a short branch, let a colleague review it, then merge. Commit small, with the reason in the message; never commit passwords.],
    [Time runs from left to right.]),
  fig-card("39F-04", "Test pyramid",
    [$ "coverage" = "lines executed by tests"/"all lines" $],
    [Many fast tests below, few slow ones on top. Coverage shows what was never tested, not that the rest is correct. For every repaired error add a test that would have found it.],
    [Fast feedback below, realistic checks on top.]),
  fig-card("39F-05", "Essential tools",
    [$ "tool" = "removes repeated work" $],
    [Learn the editor, Git and the debugger really well: you use them every day. Fix the exact version of every tool and library in a file (lock file, container), so that the same source gives the same product in five years.],
    [Kind of tool, its job and examples.]),
  fig-card("39F-06", "Version numbers: SemVer & CalVer",
    [$ "major" . "minor" . "patch" quad "or" quad "year" . "week" . "patch" $],
    [Semantic versioning (SemVer) tells whether an update is safe for others who build on it. Calendar versioning (CalVer) tells how old it is. Never change a published version; make a new one. Add the build number for tests.],
    [This book uses CalVer with the ISO week.]),
)
#page-footer([Lead time and queues: see 51B. V-model and iterations: see 52C. Intellectual property and contracts: see 55C. Architecture: see 39E.])
