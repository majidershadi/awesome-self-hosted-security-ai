"""Render the model reference as accessible Markdown and a lightweight SVG."""
import csv
import re
from collections import defaultdict
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANDS = [("#c1eee6", "#116659"), ("#d5e5fc", "#214d84"), ("#e6dffb", "#583989")]


def compare(catalog):
    names = {row["url"]: row["name"] for row in catalog if row["form"] == "Weights"}
    sections = defaultdict(list)
    seen = set()
    with (ROOT / "assets/model-specs.csv").open(encoding="utf-8", newline="") as src:
        for record in csv.DictReader(src):
            url = "https://huggingface.co/" + record["model_id"]
            rev = record["revision"]
            if url not in names or url in seen or not re.fullmatch("[a-f0-9]{40}", rev):
                raise ValueError(f"Check checkpoint and revision for {url}")
            seen.add(url)
            count = int(record["stored_values"])
            params = f"{count/1e9:.2f}B" if count >= 1e9 else f"{count/1e6:.1f}M"
            tokens = f'{int(record["input_tokens"]):,}'
            license_id = {"apache-2.0": "Apache 2.0", "mit": "MIT"}[record["license"]]
            four = f"{count / 2 / 2**30:.2f}"
            sixteen = f"{count * 2 / 2**30:.2f}"
            fields = [names[url], params, tokens, four, sixteen, record["role"], license_id]
            sections[record["group"]].append((fields, url, rev))
    if not seen:
        raise ValueError("Model sheet is empty")
    total = len(seen)
    width = 1440
    height = 220 + 46 * total + 54 * len(sections) + 115
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{total} local models for security teams</title>',
        '<desc id="desc">Published input limits, projected raw weight storage, suggested tasks and licenses. A text equivalent is in guides/models.md.</desc>',
        '<rect width="100%" height="100%" fill="#102b33"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
    ]

    def text(x, y, value, size=20, color="#183642", weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" font-size="{size}" fill="{color}">{escape(value)}</text>')

    def bar(y, h, color):
        svg.append(f'<rect y="{y}" width="1440" height="{h}" fill="{color}"/>')

    text(32, 127, str(total), 124, "#c8f589", 700)
    text(205, 79, "Local models for security teams", 54, "#f7faf6", 700)
    text(207, 123, "Incident review, report drafting and evidence retrieval", 27, "#b9d8d8")
    svg.append('<g transform="translate(1264 60)" fill="none" stroke="#62ccba" stroke-width="2">')
    for offset in range(0, 60, 16):
        svg.append(f'<path d="M-94 {offset}l94 43 94-43-94-43Z" fill="#174b53"/>')
    svg += ['<path d="M-94 0 0-43 94 0 0 43Z" fill="#c8f589" stroke="#c8f589"/>',
            '<path d="M-28-9 0-19 28-9Q29 9 0 21Q-29 9-28-9Z M-12-2-3 6 13-7" stroke-width="4" stroke="#113943"/></g>']
    bar(166, 54, "#1c4451")
    columns = [(82, "Model"), (509, "Values"), (664, "Tokens"), (814, "4-bit GiB"),
               (963, "16-bit GiB"), (1004, "Example use"), (1410, "License")]

    def render_row(fields, y, header=False):
        for i, ((x, _), value) in enumerate(zip(columns, fields)):
            anchor = "start" if i in (0, 5) else "end"
            color = "#ffffff" if header else ("#11665b" if i in (3, 4) else "#183642")
            text(x, y, value, 19 if header else 20, color, 700 if header or i == 0 else 400, anchor)

    text(32, 200, "#", 19, "#fff", 700)
    render_row([label for x, label in columns], 200, True)
    md = ["# Local models for security teams", "",
          "[Home](../README.md) · [Comparison graphic](../assets/models.svg) · [Source data](../assets/model-specs.csv) · [Memory guide](hardware.md)", "",
          "Start with the task. A token classifier can find names in a handover, a retriever can locate the relevant policy, and a generator can draft a summary. For each job, compare quality against the time a reviewer spends fixing the result.", "",
          "**Values** is the rounded count from the publisher’s Safetensors metadata, including stored values beyond the nominal model size where applicable. The two GiB columns show the same count multiplied by 4 or 16 bits and divided by 8 × 2³⁰. They are hypothetical raw storage costs for comparison. Actual file formats, mixed precision, tied weights, quantization support, cache and runtime overhead can change memory use substantially. Neither column predicts peak VRAM.", "",
          "**Tokens** gives the model card’s native window or default sequence limit, using the published configuration when the card omits it. In generation, input and output share the available window. A server may set a lower limit. Some models need a specific chat template or modality adapter. Verify tool calling end to end with your runtime before allowing it to access case data.", "",
          "Model names link to the publisher. The revision links pin the files reviewed for this comparison. The license column summarizes the model card tag. Check the actual terms at the source.", ""]
    y = 220
    index = 0
    for group_index, (section, rows) in enumerate(sections.items()):
        fill, ink = BANDS[group_index % len(BANDS)]
        bar(y, 54, fill)
        text(32, y+35, f"0{group_index+1}   /   {section.upper()}", 21, ink, 700)
        text(1410, y+35, f"{len(rows)} models", 19, ink, 700, "end")
        y += 54
        md += ["## " + section, "", "| Model | Values | Tokens | 4-bit GiB | 16-bit GiB | Example use | License | Revision |",
               "| --- | ---: | ---: | ---: | ---: | --- | --- | --- |"]
        for j, (fields, url, rev) in enumerate(rows):
            index += 1
            bar(y, 46, "#ffffff" if j % 2 == 0 else "#f0f5f7")
            text(32, y+30, f"{index:02}", 17, "#526b78")
            render_row(fields, y+30)
            y += 46
            md.append(f"| [{fields[0]}]({url}) | " + " | ".join(fields[1:]) + f" | [{rev[:7]}]({url}/tree/{rev}) |")
        md.append("")
    text(32, y+42, "Weight storage estimates only. Allow extra memory for quantization data, attention state and runtime buffers.", 22, "#f7faf6", 700)
    text(32, y+81, "Source cards, revisions and calculation notes   /   github.com/majidershadi/awesome-self-hosted-security-ai", 20, "#b9d8d8")
    svg += ["</g>", "</svg>"]
    md += ["## Reading the numbers", "",
           "The Gemma E-series names describe effective size. Stored embeddings also take space. For mixtures of experts, the active count describes part of the compute per token while the deployment still has to accommodate the other experts.", "",
           "SecureBERT 2.0 NER lists an 8,192-token architecture and a 1,024-token training length. Evaluate longer inputs separately. The MiniLM and MPNet rows use their default sentence-transformer truncation limits. For a reranker, account for the query and passage together.", "",
           "To choose between two rows, run the [handover exercise](case-review.md) for generators, check the rank of the current runbook for retrievers, and measure missed entities or false alarms for classifiers. A model acting as a judge can disagree with the analyst. Keep human decisions for the final score.", ""]
    yield "assets/models.svg", "\n".join(svg) + "\n"
    yield "guides/models.md", "\n".join(md)
