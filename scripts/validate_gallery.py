import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(ROOT, "reports")
INDEX_PATH = os.path.join(ROOT, "index.json")

ALLOWED_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
FORBIDDEN_EXTS = {
    ".sp", ".spice", ".scs", ".cdl", ".cir", ".net", ".oa", ".sch",
    ".gds", ".gds2", ".oas", ".lef", ".def", ".lib", ".db", ".fsdb",
    ".vcd", ".trn", ".raw", ".psf", ".zip", ".tar", ".gz", ".tgz", ".7z",
}

REQUIRED_META_KEYS = [
    "slug", "paperUid", "venue", "year", "shortCode",
    "title", "deck", "author", "publishedAt", "category", "pdkNode",
]

NETLIST_DIRECTIVE_RE = re.compile(r"(?im)^\s*\.(subckt|model|ends|lib|include)\b")
HOST_PATH_RE = re.compile(r"(?i)(/home/[a-z0-9._-]+/|/opt/pdk/|[a-z]:\\users\\[a-z0-9._-]+\\)")


def validate_all(rebuild_index: bool = False) -> int:
    errors = []
    entries = []

    if not os.path.isdir(REPORTS_DIR):
        print("ERROR: reports/ directory missing", file=sys.stderr)
        return 1

    for slug in sorted(os.listdir(REPORTS_DIR)):
        rep_dir = os.path.join(REPORTS_DIR, slug)
        if not os.path.isdir(rep_dir):
            continue

        meta_path = os.path.join(rep_dir, "meta.json")
        md_path = os.path.join(rep_dir, "report.md")
        if not os.path.isfile(meta_path):
            errors.append(f"[{slug}] missing meta.json")
            continue
        if not os.path.isfile(md_path):
            errors.append(f"[{slug}] missing report.md")
            continue

        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)

        for k in REQUIRED_META_KEYS:
            if k not in meta or meta[k] in ("", None):
                errors.append(f"[{slug}] meta.json missing required field '{k}'")

        if meta.get("slug") != slug:
            errors.append(f"[{slug}] meta.json slug '{meta.get('slug')}' does not match folder name")

        with open(md_path, "r", encoding="utf-8") as f:
            md = f.read()

        if NETLIST_DIRECTIVE_RE.search(md):
            errors.append(f"[{slug}] report.md contains forbidden SPICE/Spectre netlist directives")
        if HOST_PATH_RE.search(md):
            errors.append(f"[{slug}] report.md contains host filesystem path")

        # Scan all files in report folder for forbidden extensions
        for dirpath, _, filenames in os.walk(rep_dir):
            for fn in filenames:
                ext = os.path.splitext(fn)[1].lower()
                if ext in FORBIDDEN_EXTS:
                    errors.append(f"[{slug}] forbidden engineering file detected: {fn}")
                if os.path.basename(dirpath) == "assets" and ext not in ALLOWED_IMAGE_EXTS:
                    errors.append(f"[{slug}] unsupported asset format in assets/: {fn}")

        # Verify every relative ./assets/... image in report.md exists
        for img_m in re.finditer(r"!\[[^\]]*\]\(\./(assets/[^)]+)\)", md):
            rel_asset = img_m.group(1)
            if not os.path.isfile(os.path.join(rep_dir, rel_asset)):
                errors.append(f"[{slug}] referenced image missing: {rel_asset}")

        entries.append(meta)

    if errors:
        for e in errors:
            print("VALIDATION ERROR:", e, file=sys.stderr)
        return 1

    # Sort newest / highest noteNumber first
    entries.sort(key=lambda x: (str(x.get("publishedAt", "")), str(x.get("noteNumber", ""))), reverse=True)

    if rebuild_index:
        with open(INDEX_PATH, "w", encoding="utf-8") as f:
            json.dump(
                {"version": 1, "repo": "OpenIC-Lab/openic-gallery", "reports": entries},
                f,
                ensure_ascii=False,
                indent=2,
            )
        print(f"Updated index.json ({len(entries)} valid reports).")
    else:
        print(f"Validated {len(entries)} gallery reports (0 errors).")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild-index", action="store_true")
    args = parser.parse_args()
    sys.exit(validate_all(rebuild_index=args.rebuild_index))
