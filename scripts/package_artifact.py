"""Generate the PDF artifact package, checksums and scoped CycloneDX SBOM."""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import tomllib
from datetime import UTC, datetime
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path

from calver import release_notes, validate_calver
from catalog_data import load_catalog, load_index

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text().strip()
COMPILER = "0.15.1"  # upstream Cargo.lock from typst-py v0.15.2
BINDING = "0.15.2"

def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def locked_wheel_hash(package: str, tag: str) -> str:
    packages = tomllib.loads((ROOT/"uv.lock").read_text(encoding="utf-8"))["package"]
    wheels = next(p["wheels"] for p in packages if p["name"] == package)
    return next(w["hash"] for w in wheels if w["url"].endswith(tag)).removeprefix("sha256:")

def write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def component(ref: str, name: str, v: str, typ: str, lic: str | None = None, *, optional: bool = False, purl: str | None = None, url: str | None = None) -> dict[str, object]:
    item: dict[str, object] = {"bom-ref":ref,"type":typ,"name":name,"version":v,"scope":"optional" if optional else "required"}
    if lic:
        item["licenses"]=[{"license": {"name": lic[5:]} if lic.startswith("name:") else {"id":lic}}]
    if purl:item["purl"]=purl
    if url:item["externalReferences"]=[{"type":"website","url":url}]
    return item

def commit():
    if os.environ.get("GITHUB_SHA"):
        return os.environ["GITHUB_SHA"]
    try:
        return subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True,stderr=subprocess.DEVNULL).strip()
    except (subprocess.CalledProcessError,FileNotFoundError):
        return "local-unversioned"

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf",type=Path,default=ROOT/"build/reference.pdf")
    parser.add_argument("--output",type=Path,default=ROOT/"build/artifact")
    args=parser.parse_args()
    validate_calver(VERSION)
    notes=release_notes(VERSION,(ROOT/"CHANGELOG.md").read_text(encoding="utf-8"))
    if os.environ.get("GITHUB_REF_TYPE")=="tag":
        assert os.environ.get("GITHUB_REF_NAME")==f"v{VERSION}","Tag must match VERSION"
    assert version("typst")==BINDING,"Unexpected pinned compiler binding"
    assert args.pdf.read_bytes()[:5]==b"%PDF-","Invalid PDF"
    output=args.output.resolve();output.mkdir(parents=True,exist_ok=True)
    pdf=output/"reference.pdf";shutil.copyfile(args.pdf,pdf)
    for name in ("CHANGELOG.md","THIRD_PARTY_NOTICE.md","LICENSE.md","VERSION"):
        if (ROOT/name).is_file():shutil.copyfile(ROOT/name,output/name)
    shutil.copytree(ROOT/"licenses",output/"licenses",dirs_exist_ok=True)
    cat=load_catalog(ROOT/"catalog.json")
    chapters=[c for p in cat["parts"] for c in p["chapters"]]
    index=load_index(ROOT/"src/appendices/index.json")
    expected=1+sum(c["page_count"] for c in chapters)
    epoch=int(os.environ.get("SOURCE_DATE_EPOCH","1798502400"))
    stamp=datetime.fromtimestamp(epoch,UTC).isoformat()
    source=commit()
    pinned_hash=locked_wheel_hash("typst","-cp39-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl")
    info={"project":"Reference Formula Collection","version":VERSION,
          "source_commit":source,"source_timestamp":stamp,"pdf_sha256":digest(pdf),
          "pdf_size_bytes":pdf.stat().st_size,"expected_a4_pages":expected,
          "authored_chapters":sum(c["status"]!="planned" for c in chapters),"glossary_terms":index["term_count"],
          "typst_python_binding":BINDING,"typst_compiler":COMPILER,"typst_wheel_sha256_linux_x64":pinned_hash,
          "python":platform.python_version(),"system_fonts":False,
          "build_config":"checked-in SVG figures; no network during PDF compilation"}
    write_json(output/"build-info.json",info)
    # Scope: explicitly used build tools and the known bundled compiler/assets.
    # This is not a full hosted runner OS inventory or feature-resolved Rust SBOM.
    components=[
      component("python","Python",platform.python_version(),"application","PSF-2.0",url="https://www.python.org/"),
      component("typst-py","typst",BINDING,"library","Apache-2.0",purl=f"pkg:pypi/typst@{BINDING}",url="https://github.com/messense/typst-py"),
      component("typst-compiler","typst",COMPILER,"library","Apache-2.0",purl=f"pkg:cargo/typst@{COMPILER}",url="https://github.com/typst/typst"),
      component("typst-assets","typst-assets",COMPILER,"library","Apache-2.0",purl=f"pkg:cargo/typst-assets@{COMPILER}",url="https://github.com/typst/typst-assets"),
      component("libertinus","Libertinus Serif","bundled-in-typst-assets-0.15.1","library","OFL-1.1",url="https://github.com/alerque/libertinus"),
      component("newcm","New Computer Modern","bundled-in-typst-assets-0.15.1","library","name:GUST Font License / applicable exceptions",url="https://ctan.org/pkg/newcomputermodern"),
    ]
    components[1]["hashes"]=[{"alg":"SHA-256","content":pinned_hash}]
    optional_licenses={"numpy":"BSD-3-Clause","scipy":"BSD-3-Clause","matplotlib":"name:Matplotlib license"}
    for pin in tomllib.loads((ROOT/"pyproject.toml").read_text(encoding="utf-8"))["dependency-groups"]["plots"]:
        name,v=pin.split("==");components.append(component(f"plot-{name}",name,v,"library",optional_licenses.get(name),optional=True,purl=f"pkg:pypi/{name}@{v}",url=f"https://pypi.org/project/{name}/{v}/"))
    for name,sha in [("actions/checkout","11d5960a326750d5838078e36cf38b85af677262"),("astral-sh/setup-uv","36300bab3f61b84e19f32b6bd26b7897f3c7e951"),("actions/upload-artifact","ea165f8d65b6e75b540449e92b4886f43607fa02"),("actions/download-artifact","d3f86a106a0bac45b974a628896c90dbdf5c8093")]:
        components.append(component(f"action-{name.split("/")[1]}",name,sha,"application","MIT",url=f"https://github.com/{name}/tree/{sha}"))
    bom={"bomFormat":"CycloneDX","specVersion":"1.6","version":1,
         "metadata":{"timestamp":stamp,"component":{"bom-ref":"reference-pdf","type":"file","name":"reference.pdf","version":VERSION,
            "hashes":[{"alg":"SHA-256","content":digest(pdf)}],
            "description":"Compiled educational reference PDF; source commit "+source,
            "externalReferences":[{"type":"vcs","url":"https://github.com/johanhm/reference-formula-collection"}]},
            "properties":[{"name":"reference:sbom:scope","value":"Direct pinned build tooling, known bundled compiler/assets and optional figure tooling. Not a complete OS or native feature-resolved dependency inventory."},
                          {"name":"reference:compiler:cargo-lock","value":"https://github.com/messense/typst-py/blob/v0.15.2/Cargo.lock"}]},
         "components":components,
         "dependencies":[{"ref":"reference-pdf","dependsOn":[c["bom-ref"] for c in components if c["scope"] != "optional"]},
                         {"ref":"typst-py","dependsOn":["python","typst-compiler"]},
                         {"ref":"typst-compiler","dependsOn":["typst-assets"]},
                         {"ref":"typst-assets","dependsOn":["libertinus","newcm"]}]}
    write_json(output/"build-sbom.cdx.json",bom)
    (output/"RELEASE_NOTES.md").write_text(f"# Reference Formula Collection {VERSION}\n\nSource: {source}\n\n"+notes+"\n",encoding="utf-8")
    files=sorted(p for p in output.rglob("*") if p.is_file() and p.name!="SHA256SUMS")
    (output/"SHA256SUMS").write_text("".join(f"{digest(p)}  {p.relative_to(output).as_posix()}\n" for p in files))
    print(f"Packaged {len(files)} verified files, {expected} expected PDF pages, SHA-256 {digest(pdf)}")
if __name__=="__main__":main()
