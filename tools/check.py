"""Sanity checks for local Markdown links and the synthetic exercise."""
import csv
import json
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

import sys

sys.dont_write_bytecode = True
from build import REFERENCE_LAYER, ROOT, load_rows, slug


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_docs():
    count = 0
    external = set()
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for raw in re.findall(r"\]\(([^)]+)\)", text):
            link = urlsplit(raw)
            if link.scheme == "https":
                external.add(raw)
                continue
            require(not link.scheme and not link.netloc, f"Unexpected link {raw}")
            target = (path.parent / unquote(link.path)).resolve() if link.path else path
            require(target.is_relative_to(ROOT) and target.is_file(), f"{path.name} references {raw}")
            if link.fragment:
                titles = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.MULTILINE)
                require(link.fragment in map(slug, titles), f"Missing heading for {raw}")
            count += 1
    print(f"Checked {count} local references. {len(external)} external URLs require upstream review.")


def check_references():
    guide = (ROOT / "guides/frameworks.md").read_text(encoding="utf-8")
    rows = [r for r in load_rows() if r["layer"] == REFERENCE_LAYER]
    require(rows, "Missing framework references")
    for row in rows:
        require(row["name"] in guide, f"Missing framework in guide: {row['name']}")
        link = urlsplit(row["url"])
        if link.path.endswith("/guides/frameworks.md"):
            headings = re.findall(r"^#+ (.+)$", guide, re.MULTILINE)
            require(link.fragment in map(slug, headings), f"Missing note for {row['name']}")
        else:
            require(row["url"] in guide, f"Missing reference source: {row['name']}")
    print(f"Checked {len(rows)} framework references against the guide.")


def check_example():
    case = json.loads((ROOT / "examples/case.json").read_text(encoding="utf-8"))
    ids = {e["id"] for e in case["evidence"]}
    require(case["synthetic"] and len(ids) == len(case["evidence"]), "Check synthetic evidence")
    note = (ROOT / "guides/case-review.md").read_text(encoding="utf-8")
    quotes = "\n".join(line for line in note.splitlines() if line.startswith(">"))
    require(set(re.findall(r"\[([A-Z]+-\d+)\]", quotes)) == ids, "Check handover citations")
    with (ROOT / "examples/review.csv").open(encoding="utf-8", newline="") as src:
        head, row = list(csv.reader(src))
        require(len(head) == len(row) and row[0] == case["case_id"], "Check score sheet")
    ElementTree.parse(ROOT / "assets/field-guide.svg")
    ElementTree.parse(ROOT / "assets/models.svg")
    print("Checked synthetic example, score sheet and SVG structure.")


if __name__ == "__main__":
    check_docs()
    check_references()
    check_example()
