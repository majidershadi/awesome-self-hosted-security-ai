# Contributing to the field guide

A useful addition answers a question someone has while building or reviewing a self-hosted defensive workflow. A small project that handles a difficult part of that workflow is welcome.

## Suggest a project

Open an issue or pull request with the upstream repository or model card, the job it does, and one limitation a team should check. Explain what can run locally and which services or assets still require a network connection. Mention relevant edition or license restrictions. For an update, include a release note or a documentation link.

Prefer primary sources and working examples. Label early research as **Lab**. Avoid mirrored repositories, affiliate links, unsupported performance claims and products that depend entirely on a hosted service. Use fictional examples and keep real cases, customer data, credentials and private addresses out of contributions.

## Edit the catalog

The source is [catalog.csv](catalog.csv). Reuse an existing layer where possible. Each row has six fields.

| Field | What to provide |
| --- | --- |
| layer | The section where the reader would look first |
| name | The upstream display name |
| form | Weights, Process, Service, Library, Lab, Standard or Reference |
| url | A direct HTTPS link to the publisher or supporting research |
| use | One practical task or what the reference establishes |
| check | One specific trade-off or verification step |

Quote fields containing commas. Keep the text plain so that it works in a spreadsheet, Markdown table and browser. If you add a layer, include it in the navigation table in [README.md](README.md).

Use **Reference** for the **Agentic security testing frameworks** category. Link to a defensive advisory, research paper or evidence note. Describe what the source establishes and identify a check an analyst can perform. One report may cover multiple names. Keep each name unique and add it to the [framework guide](guides/frameworks.md) under the appropriate evidence type. A project listing alone cannot establish misuse.

From the repository root, use Python 3.10 or later. The build uses the standard library.

```sh
python tools/build.py
python tools/build.py --check
python tools/check.py
```

Commit the source changes with both generated views, [CATALOG.md](CATALOG.md) and [explorer.html](explorer.html). Edit [the template](tools/explorer.template.html) for layout changes. Open the generated page without a network connection, try a search, combine two filters, reset them and expand the memory estimate.

The model comparison draws its names from the catalog. For a new row in [model-specs.csv](assets/model-specs.csv), record the exact revision, license tag, native token limit and Safetensors total from the model publisher. Check the generated [graphic](assets/models.svg) for overlapping labels and include the updated [text version](guides/models.md). Explain any model-specific input limits in the comparison notes.

The checks validate the local files, generated content and example structure. Open each new external link yourself and verify its current status. For a hardware comparison, report the model revision, context, concurrency, runtime and machine alongside results.
