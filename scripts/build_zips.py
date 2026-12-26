"""Build the standalone skill and the project-root installer from the same files."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "prd-planning"
FILES = (
    "SKILL.md",
    "references/prd-template.md",
    "references/fuspek-prd.md",
    "evals/evals.json",
)


def build(target, prefix, sources):
    entries = {prefix + name: data for name, data in sources.items()}
    with ZipFile(target, "w") as archive:
        for name, data in entries.items():
            # Ignore checkout timestamps so rebuilding unchanged sources gives the same ZIP.
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)

    with ZipFile(target) as archive:
        if archive.namelist() != list(entries):
            raise ValueError(f"Unexpected paths in {target}")
        for name, data in entries.items():
            if archive.read(name) != data:
                raise ValueError(f"File mismatch: {target.name}: {name}")
    print(f"{target.name}: verified {len(entries)} files")


def main():
    sources = {name: (SKILL / name).read_bytes() for name in FILES}
    cases = json.loads(sources["evals/evals.json"])
    if cases["skill_name"] != SKILL.name or not cases["evals"]:
        raise ValueError(f"Expected evaluation cases for {SKILL.name}")

    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    build(dist / f"{SKILL.name}.zip", f"{SKILL.name}/", sources)
    build(dist / "planning-skill.zip", f".agents/skills/{SKILL.name}/", sources)


if __name__ == "__main__":
    main()
