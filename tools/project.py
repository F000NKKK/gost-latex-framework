"""Portable project export and build for any framework extension (Python 3)."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

def identifier(value, path=False):
    pattern = r"[A-Za-z0-9_/-]+" if path else r"[A-Za-z0-9_-]+"
    if not re.fullmatch(pattern, value) or value.startswith("/"):
        raise ValueError(f"Invalid identifier: {value!r}")
    return value

def copy_entry(root, stage, name):
    rel = Path(name)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError(f"Unsafe include path: {name}")
    src, dst = root / rel, stage / rel
    if not src.exists():
        raise FileNotFoundError(src)
    if src.is_symlink():
        raise ValueError(f"Symlink include not supported: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".git", "__pycache__", "*.aux", "*.log", "*.toc", "*.out", "*.fdb_latexmk", "*.fls", "*.synctex.gz"))
    else:
        shutil.copy2(src, dst)

def prepare(root, stage, cfg, kind, profile):
    for name in cfg["include"]:
        copy_entry(root, stage, name)
    core = cfg.get("core")
    if core:
        for name in ("gost-report.cls", "styles", "content"):
            copy_entry(root, stage, f"{core}/{name}")
    defaults = stage / (core or ".") / "content"
    content = stage / "content"
    content.mkdir(exist_ok=True)
    if defaults.resolve() != content.resolve():
        for f in defaults.glob("*.tex"):
            if not (content / f.name).exists():
                shutil.copy2(f, content / f.name)
    cls = identifier(cfg["class"], path=True)
    extension = cfg.get("extension")
    extra = f",extension={identifier(extension, path=True)}" if extension else ""
    (stage / "main.tex").write_text(
        f"% !TeX program = lualatex\n\\documentclass[type={kind},profile={profile}{extra}]{{{cls}}}\n"
        "\\input{config/metadata}\n\\ReportBuild\n", encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["export", "build"])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--type")
    parser.add_argument("--profile")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    cfg = json.loads((root / "report-project.json").read_text(encoding="utf-8"))
    kind = identifier(args.type or cfg["type"])
    profile = identifier(args.profile or cfg["profile"])
    out = (args.out or root / "dist").resolve()
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        prepare(root, stage, cfg, kind, profile)
        stem = f"{kind.lower()}-{profile}"
        if args.command == "export":
            target = out / f"{stem}-overleaf.zip"
            with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
                for f in sorted(stage.rglob("*")):
                    if f.is_file():
                        z.write(f, f.relative_to(stage))
        else:
            subprocess.run(["latexmk", "-lualatex", "-halt-on-error", "-interaction=nonstopmode", "main.tex"], cwd=stage, check=True)
            target = out / f"{stem}.pdf"
            shutil.copy2(stage / "main.pdf", target)
            shutil.copy2(stage / "main.log", out / f"{stem}.log")
        print(target)

if __name__ == "__main__":
    main()
