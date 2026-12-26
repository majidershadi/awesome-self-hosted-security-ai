"""Build the catalog, model reference and offline explorer with Python 3.10+."""
import argparse
import csv
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

sys.dont_write_bytecode = True
from compare import compare

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["layer", "name", "form", "url", "use", "check"]
REFERENCE_LAYER = "Agentic security testing frameworks"
FORMS = {
    "Weights": "a downloadable model checkpoint",
    "Process": "a program that can run on one machine",
    "Service": "a server, deployment or database component",
    "Library": "a component to embed in an application",
    "Lab": "a research reference, prototype or integration to study first",
    "Standard": "a protocol, schema or reference dataset",
    "Reference": "a framework documented for defensive review",
}


def slug(value):
    return re.sub("[^a-z0-9]+", "-", value.lower()).strip("-")


def load_rows():
    names, urls = set(), {}
    with (ROOT / "catalog.csv").open(encoding="utf-8", newline="") as src:
        reader = csv.DictReader(src)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Expected {FIELDS}")
        rows = list(reader)
    if not rows:
        raise ValueError("Empty catalog")
    for line, row in enumerate(rows, start=2):
        if None in row or not all(row.values()) or row["form"] not in FORMS:
            raise ValueError(f"Check columns and form on line {line}")
        for value in row.values():
            if (value != value.strip() or any(ch in value for ch in "\n\r|<>[]`")
                    or value[0] in "=+-@"):
                raise ValueError(f"Expected plain text on line {line}")
        url = urlparse(row["url"])
        if (url.scheme != "https" or not url.netloc or url.username or url.password
                or re.search(r"[\s()]", row["url"])):
            raise ValueError(f"Expected a direct HTTPS URL on line {line}")
        name, link = row["name"].casefold(), row["url"].rstrip("/").casefold()
        reference = row["form"] == "Reference"
        if reference != (row["layer"] == REFERENCE_LAYER):
            raise ValueError(f"Check framework reference classification on line {line}")
        # A single advisory may discuss several distinct frameworks.
        if name in names or (link in urls and not (reference and urls[link] == "Reference")):
            raise ValueError(f"Duplicate name or source on line {line}")
        names.add(name)
        urls[link] = row["form"]
    return rows


def pages(rows):
    yield from compare(rows)
    groups = defaultdict(list)
    for row in rows:
        groups[row["layer"]].append(row)
    anchors = {slug(k) for k in groups}
    if "" in anchors or len(anchors) != len(groups):
        raise ValueError("Check section names")
    md = ["# Project catalog", "",
          "[Guide](README.md) · [Download the table](catalog.csv) · [Compare offline](README.md#offline-explorer)", "",
          f"**{len(rows)} entries across {len(groups)} layers.** Each form describes how you might use the project here. "
          "Tools may support other configurations. Verify the terms for your edition and model weights.", "",
          " · ".join(f"[{k}](#{slug(k)}) ({len(v)})" for k, v in groups.items()), "",
          " | ".join(f"**{k}** means {v}" for k, v in FORMS.items()).replace(" | ", ". ") + ".", ""]
    for layer, entries in groups.items():
        md += ["## " + layer, ""]
        if layer == REFERENCE_LAYER:
            md += ["Framework names link to evidence and research. [Read the evidence guide](guides/frameworks.md) "
                   "for the difference between an incident report, a detection and a project listing.", "",
                   "| Framework | Form | What the source establishes | Analyst check |"]
        else:
            md.append("| Project | Form | Where it helps | What to check |")
        md.append("| --- | --- | --- | --- |")
        for row in entries:
            md.append("| [{name}]({url}) | {form} | {use} | {check} |".format(**row))
        md += ["", "[Back to catalog](#project-catalog)", ""]
    yield "CATALOG.md", "\n".join(md)
    template = (ROOT / "tools/explorer.template.html").read_text(encoding="utf-8")
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    legend = " ".join(f"{k} means {v}." for k, v in FORMS.items())
    yield "explorer.html", template.replace("{{legend}}", html.escape(legend)).replace("{{rows}}", data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale output without writing")
    args = parser.parse_args()
    rows = load_rows()
    for name, result in pages(rows):
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != result:
                raise SystemExit(f"Run python tools/build.py to refresh {name}")
        else:
            path.write_text(result, encoding="utf-8", newline="\n")
    print(f"Validated {len(rows)} unique entries, both catalog views and the model comparison.")


if __name__ == "__main__":
    main()
