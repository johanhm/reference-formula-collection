"""Regenerate all vector figures; authored Typst and the catalog are untouched."""
from pathlib import Path
import os,subprocess,sys
root=Path(__file__).resolve().parents[1]
env={**os.environ,"FORMULA_WRITE_SOURCES":"0","PYTHONDONTWRITEBYTECODE":"1"}
for script in sorted((root/"scripts").glob("generate_*.py")):
    if script.name==Path(__file__).name:continue
    print(script.name,flush=True)
    subprocess.run([sys.executable,str(script)],cwd=root,env=env,check=True)
