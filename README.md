![Awesome Self-Hosted Security AI — local models, evidence and incident reporting](assets/field-guide.svg)

# Awesome Self-Hosted Security AI

[Browse the catalog](CATALOG.md) · [Run a model in RAM](guides/ram-inference.md) · [Choose hardware](guides/hardware.md) · [Compare retrieval methods](guides/knowledge.md) · [Review a sample case](guides/case-review.md) · [Download the CSV](catalog.csv)

An analyst opens a ticket after a collector falls silent. A model can write a convincing paragraph about the outage in seconds. Can it point to the last event, distinguish a planned change from a confirmed cause, and say which part of the timeline is still missing?

That’s the test behind this collection. It covers the pieces you can run in-house, from model weights and memory management to the report someone has to sign. Each entry has a primary source, a reason to consider it and one thing to check before using it with case data.

**Start with a question you can score.** Give two candidate stacks the same [synthetic case](examples/case.json). Read the [expected handover](guides/case-review.md#what-a-useful-draft-looks-like) after you collect their answers.

## Find a tool

| Choose a layer | A few places to start |
| --- | --- |
| [Models](CATALOG.md#models) | Qwen, Gemma, gpt-oss, Granite, BGE-M3 |
| [Inference](CATALOG.md#inference) | Ollama, llama.cpp, vLLM, SGLang, MLX LM |
| [Memory and training](CATALOG.md#memory-and-training) | Colibri, MoE-Infinity, KTransformers, PowerInfer, LMCache, Unsloth, Axolotl |
| [Chat and assistants](CATALOG.md#chat-and-assistants) | Open WebUI, LibreChat, OpenClaw, OpenBot, Hermes Agent |
| [Document processing and search](CATALOG.md#document-processing-and-search) | Docling, OCRmyPDF, pgvector, Qdrant, OpenSearch |
| [Knowledge and retrieval](CATALOG.md#knowledge-and-retrieval) | Haystack, GraphRAG, LightRAG, KAG, CAG |
| [Agents and harnesses](CATALOG.md#agents-and-harnesses) | NullShift, LangGraph, Deep Agents, Pydantic AI, DeerFlow |
| [Computer use and coding agents](CATALOG.md#computer-use-and-coding-agents) | NVIDIA-Labs Open Computer Agent (NOCA), JCode by 1jehuang and duymap |
| [MCP and interoperability](CATALOG.md#mcp-and-interoperability) | MCP SDK, ContextForge, Grafana, OpenSearch, Splunk, A2A |
| [Agentic security testing frameworks](CATALOG.md#agentic-security-testing-frameworks) | ARTEX, HexStrike AI, ArikExploit-AI, OpenHack v2, Shannon, Cairn, PentAGI, CyberStrikeAI, Strix |
| [Security evidence](CATALOG.md#security-evidence) | Wazuh, Zeek, Sigma, OCSF, MISP, OpenCTI |
| [Cases and reporting](CATALOG.md#cases-and-reporting) | DFIR-IRIS, OWASP Faction, DefectDojo, SysReptor, Dradis CE |
| [Isolation and governance](CATALOG.md#isolation-and-governance) | OPA, OpenBao, gVisor, Presidio, Cosign |
| [Evaluation and observability](CATALOG.md#evaluation-and-observability) | SOCBench, Ragas, Langfuse, Phoenix, OpenTelemetry |

## Large models on a small GPU

With 32 GiB of RAM and 4 GiB of VRAM, try a quantized model on the CPU first. At a 4,096-token context, the example 14B file and its attention cache total roughly **9.01 GiB**. The 30B mixture-of-experts example comes to **17.70 GiB**. Both need additional memory for the runtime and operating system.

The [RAM inference walkthrough](guides/ram-inference.md) covers a CPU-only run, a small GPU split, keeping experts in RAM and reading Ollama’s placement report. The [offline calculator](#offline-explorer) includes both model presets so you can change context length and concurrency.

If even system RAM is tight, [Colibri by JustVugg](guides/ram-inference.md#colibri-on-windows) can keep frequently used experts in memory and read others from storage for supported models. Try its hardware check before downloading weights.

## Which assistant do you mean?

Several projects share the names JCode and OpenBot. The [assistant comparison](guides/knowledge.md#desktop-coding-and-chat-assistants) distinguishes them by maintainer and explains how NVIDIA NOCA handles desktop access and model routing.

## When a framework name appears in an alert

An analyst finds **HexStrike AI** in a web log during an approved assessment. The name is a clue. To decide whether that request belongs to the exercise, the analyst still needs the testing window, the source identity and the service that received it.

The [framework reference](guides/frameworks.md) separates incident reports about **ARTEX** and **CyberStrikeAI** from network reputation labels, published research and project listings such as **ArikExploit-AI**. The [catalog category](CATALOG.md#agentic-security-testing-frameworks) gives each name a source and a question to ask during review. In the [offline explorer](#offline-explorer), select **Reference** under **Form**.

## Compare local models

Choose a model for the task at hand. A small classifier may be enough to extract names from a report. A team drafting handovers will also care about context length, how accurately a model cites the evidence and how much memory remains for other users.

[![27 local models grouped by evidence review, generation and retrieval](assets/models.svg)](guides/models.md)

[Open the comparison with source links](guides/models.md) · [View the full-size graphic](assets/models.svg) · [Download the model data](assets/model-specs.csv)

The two memory columns estimate raw weight storage at different precisions. Allow additional room for the attention cache, runtime buffers and other services. The [memory guide](guides/hardware.md) works through a four-user example.

## If you already have a security platform

| What you run | A first experiment |
| --- | --- |
| Splunk | Try [DFIR Copilot](https://github.com/dfirvault/DFIRCopilot) with a small, sanitized search result and local Ollama. Check whether each claim maps back to an event. |
| Wazuh | Compare [SOC Triage Bot](https://github.com/jzollinger196/soc-triage-bot) with [NullShift](https://github.com/hegazi-sec/nullshift) on the same alert. Score factual accuracy separately from severity. |
| A case system with an internal API | Study how [Vigil](https://github.com/Vigil-SOC/vigil) records investigation decisions. Test a read-only handover before considering any change to a live record. |
| A library of intelligence reports | Compare [SecureBERT 2.0 NER](https://huggingface.co/cisco-ai/SecureBERT2.0-NER) with an instruction model on entity extraction. Keep the original text spans for review. |

## How the pieces fit

The first design choice is who gets to read which records. A shared inference server can answer requests for several teams. Each request still needs its own identity, allowed sources and evidence trail.

```mermaid
flowchart TD
    A["Analyst and case ID"] --> B["Check identity and case access"]
    B --> C["Read-only evidence tools"]
    B --> D["Permitted runbooks and notes"]
    C --> E["Evidence packet with source IDs"]
    D --> E
    E --> F["Local model and bounded workflow"]
    F --> G["Draft with citations and open questions"]
    G --> H{"Human review"}
    H -->|Revise| E
    H -->|Approve| I["Case record or signed report"]
    F -.-> J["Redacted metrics and evaluation"]
    classDef evidence fill:#ddf7ef,stroke:#167c75,color:#132d34
    classDef review fill:#e7f8bd,stroke:#658b38,color:#132d34
    class C,D,E evidence
    class H,I review
```

### Three starting points

**A workstation for one analyst.** Start with [llama.cpp](https://github.com/ggml-org/llama.cpp) or [Ollama](https://github.com/ollama/ollama), a small quantized instruction model and a folder of approved runbooks. Use the runtime’s own interface while you measure response time. Add [Open WebUI](https://github.com/open-webui/open-webui) for chat history or file handling. A short packet that fits comfortably in context gives you a baseline for judging retrieval later.

**A shared SOC assistant.** Compare [vLLM](https://github.com/vllm-project/vllm) and [SGLang](https://github.com/sgl-project/sglang) under concurrent requests. Retrieve exact IDs and related text through an authorized [OpenSearch](https://github.com/opensearch-project/OpenSearch) view. Let [LangGraph](https://github.com/langchain-ai/langgraph) pause for human review, then have the analyst record the result in [DFIR-IRIS](https://github.com/dfir-iris/iris-web). Track queue time and how many claims reviewers had to correct.

**A restricted reporting environment.** Stage approved weights, parsers and dependencies inside the boundary. Convert documents with [Docling](https://github.com/docling-project/docling), preserve page references, and search with a local embedding model and [pgvector](https://github.com/pgvector/pgvector). For assessment work, evaluate [OWASP Faction](https://owasp.org/projects/faction) for review and retests or [SysReptor](https://github.com/Syslifters/sysreptor) for templated PDF delivery. Try the entire workflow while external connections are blocked, including a restart and an export.

These are design sketches. Each integration needs a compatibility check for your versions, hardware and license terms. A project may offer paid editions or optional cloud services. Hosting its UI locally tells you very little about where embeddings, traces, attachments and backups go.

## Decisions worth making early

| Question | Practical answer |
| --- | --- |
| Can I use system RAM when VRAM runs out? | Yes. [Compare CPU and mixed placement on 14B and 30B models](guides/ram-inference.md) or [work through the memory calculation](guides/hardware.md#work-the-numbers). |
| Can I train the assistant to know our policies? | Retrieve the current policy by revision. Consider adapters for stable behavior, such as a recurring report format. [Compare fine-tuning options](guides/hardware.md#when-to-fine-tune). |
| What if similar names belong to different hosts? | Use exact identifiers first. Add graph relationships when the answer depends on ownership at a particular time. [Compare RAG, GraphRAG, KAG and CAG](guides/knowledge.md). |
| Does every step need an agent? | A fixed sequence is easier to audit. Let an agent choose a next step only where the choice has measurable value. [Design the harness and MCP boundary](guides/knowledge.md#tools-and-agents). |
| How can we tell if the result is useful? | Measure unsupported claims, missed evidence and time to an approved note. [Try the review exercise](guides/case-review.md). |

## Offline explorer

[Download the repository ZIP](https://github.com/majidershadi/awesome-self-hosted-security-ai/archive/refs/heads/main.zip), extract it and open [explorer.html](explorer.html) in a browser. The file contains its own catalog, filters and inference memory estimator. It runs without a server or external scripts. Opening a project link takes you to the publisher’s site.

For spreadsheets or your own dashboard, use [catalog.csv](catalog.csv). The [contribution guide](CONTRIBUTING.md) explains how to propose an entry and rebuild both views.

## About this collection

The focus is defensive security operations, evidence handling and reporting. The catalog links to upstream projects and model cards for deployment information. Framework references link to advisories, research and evidence notes. The examples use fictional data.

Inspired by Ed Marcavage’s [Awesome Security Agent Harnesses](https://github.com/Ed-Marcavage/awesome-security-agent-harnesses). This collection follows a case from the workstation to the reviewer’s desk.

Maintained by [Majid Ershadi · Tailor](https://github.com/majidershadi).
