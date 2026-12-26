# Project catalog

[Guide](README.md) · [Download the table](catalog.csv) · [Compare offline](README.md#offline-explorer)

**171 entries across 14 layers.** Each form describes how you might use the project here. Tools may support other configurations. Verify the terms for your edition and model weights.

[Models](#models) (28) · [Inference](#inference) (8) · [Memory and training](#memory-and-training) (13) · [Chat and assistants](#chat-and-assistants) (10) · [Document processing and search](#document-processing-and-search) (13) · [Knowledge and retrieval](#knowledge-and-retrieval) (9) · [Agents and harnesses](#agents-and-harnesses) (14) · [Computer use and coding agents](#computer-use-and-coding-agents) (3) · [MCP and interoperability](#mcp-and-interoperability) (9) · [Agentic security testing frameworks](#agentic-security-testing-frameworks) (18) · [Security evidence](#security-evidence) (18) · [Cases and reporting](#cases-and-reporting) (9) · [Isolation and governance](#isolation-and-governance) (8) · [Evaluation and observability](#evaluation-and-observability) (11)

**Weights** means a downloadable model checkpoint. **Process** means a program that can run on one machine. **Service** means a server, deployment or database component. **Library** means a component to embed in an application. **Lab** means a research reference, prototype or integration to study first. **Standard** means a protocol, schema or reference dataset. **Reference** means a framework documented for defensive review.

## Models

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Qwen3.5 9B](https://huggingface.co/Qwen/Qwen3.5-9B) | Weights | Try one model for ticket text and screenshots. | Test OCR on small dashboard labels and check the vision adapter in your runtime. |
| [Gemma 4 E4B IT](https://huggingface.co/google/gemma-4-E4B-it) | Weights | Compare a compact multimodal assistant on a workstation. | Size from the actual files. The effective parameter label is insufficient. |
| [ProtectAI DeBERTa v2](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2) | Weights | Flag possible instruction-like content for review before it reaches an assistant. | Test both missed warnings and false alarms on your own ticket language. |
| [Granite Guardian 3.2 3B-A800M](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m) | Weights | Assess whether retrieved passages address the question asked. | Compare the judge with a human relevance label for each query and source. |
| [Granite Guardian 3.3 8B](https://huggingface.co/ibm-granite/granite-guardian-3.3-8b) | Weights | Check a draft against the evidence provided to the generator. | Check that unsupported claims are flagged even when a citation looks plausible. |
| [gpt-oss-safeguard-20b](https://huggingface.co/openai/gpt-oss-safeguard-20b) | Weights | Apply a written content policy to draft text inside your own environment. | Version the rubric and inspect edge cases before relying on classifications. |
| [Granite 4.0 Micro](https://huggingface.co/ibm-granite/granite-4.0-micro) | Weights | Generate a compact handover from a short evidence packet. | Check how consistently the model preserves dates and UTC offsets. |
| [Phi-4 Mini Instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | Weights | Compare a small instruction model on everyday ticket summaries. | Compare omissions when the key fact appears near the end of a ticket. |
| [Qwen3 4B Instruct 2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | Weights | Convert analyst notes into predictable structured fields. | Measure valid output fields and evidence quality separately. |
| [Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it) | Weights | Evaluate an instruction-tuned model on dashboard snapshots. | Try a redacted dashboard image and verify small numbers manually. |
| [Gemma 4 26B A4B IT](https://huggingface.co/google/gemma-4-26B-A4B-it) | Weights | Combine case text and redacted visual material in a local report draft. | Measure residency for all experts and include the vision encoder. |
| [Granite 4.0 H Small](https://huggingface.co/ibm-granite/granite-4.0-h-small) | Weights | Compare a larger hybrid model on cases with long histories. | Evaluate time to first token and missed facts across long inputs. |
| [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | Weights | Try a high-capacity text model as a reference for difficult reviews. | Measure whether a larger model reduces reviewer time enough to justify the extra hardware. |
| [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | Weights | Build a lightweight semantic search baseline for brief English tickets. | Verify that truncation leaves the key detail in each chunk. |
| [BGE Small EN v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) | Weights | Test quick retrieval over short sections of English runbooks. | Start with short sections and score retrieval on product-specific terms. |
| [all-mpnet-base-v2](https://huggingface.co/sentence-transformers/all-mpnet-base-v2) | Weights | Find similar incidents by the wording of their summaries. | Group by case family before testing to avoid near-duplicate leakage. |
| [BGE Base EN v1.5](https://huggingface.co/BAAI/bge-base-en-v1.5) | Weights | Compare retrieval quality across alternative English embedding sizes. | Compare with the small variant on identical queries and chunk boundaries. |
| [Multilingual E5 Small](https://huggingface.co/intfloat/multilingual-e5-small) | Weights | Search across multilingual tickets when the query and source use different languages. | Apply the required query and passage prefixes during retrieval and indexing. |
| [Granite Embedding 278M](https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual) | Weights | Index compact sections of multilingual case notes. | Confirm the supported languages cover the tickets in your queue. |
| [Qwen3 Embedding 4B](https://huggingface.co/Qwen/Qwen3-Embedding-4B) | Weights | Compare larger document embeddings against the smaller Qwen3 checkpoint. | Measure index size and search latency against a smaller embedding model. |
| [Qwen3 Reranker 4B](https://huggingface.co/Qwen/Qwen3-Reranker-4B) | Weights | Reorder a shortlist of candidate passages before the final answer. | Check latency as you vary the shortlist size and passage length. |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | Weights | Compare structured reasoning over a bounded evidence packet. | Use a server that handles Harmony and test final answers separately from internal channels. |
| [SecureBERT 2.0 NER](https://huggingface.co/cisco-ai/SecureBERT2.0-NER) | Weights | Extract security entities from incident narratives with a dedicated token classifier. | Check the exact text spans and review ambiguous organization and product names. |
| [Qwen3 Reranker 0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | Weights | Rescore a shortlist of retrieved passages against the original question. | Measure whether ranking improves citations enough to justify the extra latency. |
| [Granite 4.0 H Tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Weights | Benchmark a hybrid architecture on short handover notes. | Check hybrid layer support before planning cache memory. |
| [Qwen3.8 27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Weights | Compare a larger multimodal checkpoint on evidence-heavy reports. | Verify architecture support in your chosen engine before moving a team endpoint. |
| [Qwen3 Embedding 0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | Weights | Try a small retrieval model for local runbooks and multilingual tickets. | Keep the query instruction stable when comparing index revisions. |
| [BGE-M3](https://huggingface.co/BAAI/bge-m3) | Weights | Compare dense, sparse and multi-vector search on mixed records. | Verify which modes the serving endpoint actually returns. |

[Back to catalog](#project-catalog)

## Inference

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | Service | Get a local model endpoint running for one analyst. | Pin the model digest and check that all selected models are local. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Process | Run GGUF weights on CPU or split work across CPU and GPU. | Measure generation speed as you change the number of GPU layers. |
| [vLLM](https://github.com/vllm-project/vllm) | Service | Batch concurrent requests for a shared model endpoint. | Budget for live tokens across all users and test queue delays under load. |
| [SGLang](https://github.com/sgl-project/sglang) | Service | Serve workloads that repeat long instruction prefixes. | Compare warm and cold requests and isolate confidential prefixes. |
| [MLX LM](https://github.com/ml-explore/mlx-lm) | Process | Generate and adapt models on Apple silicon. | Leave unified memory for macOS, the index and other processes. |
| [LocalAI](https://github.com/mudler/LocalAI) | Service | Offer a common API across local inference backends. | Stage backend assets in advance and verify feature parity for tool calls. |
| [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) | Process | Evaluate supported Intel CPUs, integrated graphics or NPUs. | Confirm model conversion and device support for the exact pipeline. |
| [LiteLLM](https://github.com/BerriAI/litellm) | Service | Route teams to approved inference endpoints through one proxy. | Remove external fallbacks and keep prompt bodies out of access logs. |

[Back to catalog](#project-catalog)

## Memory and training

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Colibri (JustVugg)](https://github.com/JustVugg/colibri) | Process | Run a supported mixture-of-experts model across VRAM, system RAM and SSD storage. | Check the exact model ID and compare a CPU run with Vulkan before relying on the speed estimate. |
| [MoE-Infinity](https://github.com/EfficientMoE/MoE-Infinity) | Library | Cache active experts on GPU and fetch others from host RAM or SSD. | Confirm GPU support and measure how often longer prompts trigger storage reads. |
| [PowerInfer](https://github.com/Tiiny-AI/PowerInfer) | Lab | Study how activation patterns can distribute computation across CPU and GPU. | Check model and preprocessing requirements before comparing it with a general GGUF runtime. |
| [KTransformers](https://github.com/kvcache-ai/ktransformers) | Lab | Place selected mixture-of-experts work on CPU and GPU. | Check processor instructions, model support and memory bandwidth first. |
| [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp) | Lab | Compare alternative CPU kernels and quantizations with llama.cpp. | Keep a baseline with identical weights, thread count and prompt. |
| [Accelerate](https://github.com/huggingface/accelerate) | Library | Dispatch oversized models across GPU, CPU and disk in Python. | Disk access can dominate latency even when loading succeeds. |
| [LMCache](https://github.com/LMCache/LMCache) | Service | Reuse attention state from CPU memory or storage. | Scope the cache by data owner and test expiry and deletion. |
| [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | Library | Offload optimizer state for training with ZeRO. | Budget host memory, transfer overhead and checkpoint space. |
| [Unsloth](https://github.com/unslothai/unsloth) | Library | Compare local inference in Unsloth Studio with LoRA or QLoRA training on sanitized examples. | Check support for the exact checkpoint and budget training memory separately from inference. |
| [PEFT](https://github.com/huggingface/peft) | Library | Train and load small adapters against a frozen base. | Record the base revision, tokenizer and adapter as a unit. |
| [TRL](https://github.com/huggingface/trl) | Library | Train on example outputs or pairs of reviewer preferences. | Split by incident family to avoid near-duplicate test cases. |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | Process | Keep training recipes in versioned configuration files. | Review the rendered chat template before a long run. |
| [LlamaFactory](https://github.com/hiyouga/LlamaFactory) | Process | Compare fine-tuning approaches through a UI or CLI. | Check which tokens contribute to the loss on a sample batch. |

[Back to catalog](#project-catalog)

## Chat and assistants

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Open WebUI](https://github.com/open-webui/open-webui) | Service | Put an analyst interface in front of a local endpoint. | Review upload storage, web search, integrations and branding terms. |
| [LibreChat](https://github.com/LibreChat-AI/LibreChat) | Service | Give a team a choice of approved model endpoints. | Check which providers, tools and file stores each role can reach. |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | Service | Pilot document chat in a workspace. | Choose local embeddings and test workspace boundaries with two accounts. |
| [OpenClaw](https://github.com/openclaw/openclaw) | Service | Route a personal assistant through messaging channels. | Treat every channel and extension as a separate data destination. |
| [OpenBot (CopilotKit)](https://github.com/CopilotKit/OpenBot) | Service | Host a shared assistant workspace with a choice of model providers. | Verify how the deployed service reaches the model and where chats and attachments persist. |
| [OpenBot (regnull)](https://github.com/regnull/openbot) | Service | Coordinate persistent assistants that can pass work to one another. | Test how memory and permissions follow a handoff between bots. |
| [OpenBot (Robert Watkin)](https://github.com/robert-watkin/openbot) | Lab | Study a minimal configuration for a local chat turn. | Prototype scope. Check current capabilities before expecting a team console. |
| [nanobot](https://github.com/HKUDS/nanobot) | Process | Inspect a small agent loop with configurable providers. | Start with a disposable workspace and no messaging integrations. |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Process | Try a personal assistant that remembers work across sessions. | Give each analyst separate state and test the memory deletion path. |
| [Dify](https://github.com/langgenius/dify) | Service | Prototype a visual workflow from intake to report draft. | Review each plugin and model provider for outgoing connections. |

[Back to catalog](#project-catalog)

## Document processing and search

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Docling](https://github.com/docling-project/docling) | Library | Preserve sections and tables in PDF runbooks. | Store page numbers and inspect tables that span pages. |
| [Apache Tika](https://github.com/apache/tika) | Process | Extract text and file metadata across mixed document formats. | Isolate parsing and cap file size, time and nested content. |
| [OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) | Process | Give scanned playbooks a searchable text layer. | Retain the original and verify digits in IDs and timestamps. |
| [MarkItDown](https://github.com/microsoft/markitdown) | Library | Convert office documents into reviewable Markdown. | Check that headings, redactions and table relationships survive. |
| [Sentence Transformers](https://github.com/huggingface/sentence-transformers) | Library | Run a local embedding model or cross-encoder reranker. | Measure recall on product names, abbreviations and multilingual notes. |
| [FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding) | Library | Compare BGE embeddings and rerankers on the same passages. | Follow the selected model’s query format and pin the revision. |
| [Text Embeddings Inference](https://github.com/huggingface/text-embeddings-inference) | Service | Share one embedding endpoint across ingest and query workers. | Version the index when you change the model or normalization. |
| [FAISS](https://github.com/facebookresearch/faiss) | Library | Build a compact similarity baseline in a local process. | Provide your own document permissions, persistence and metadata lookup. |
| [pgvector](https://github.com/pgvector/pgvector) | Service | Keep vectors beside case metadata in PostgreSQL. | Test recall after filters and enforce access on the underlying rows. |
| [Qdrant](https://github.com/qdrant/qdrant) | Service | Filter vector search by document ownership and revision. | Derive access filters on the server and index the fields you filter. |
| [Milvus](https://github.com/milvus-io/milvus) | Service | Compare vector indexes as the corpus outgrows one machine. | Include maintenance, backups and recovery time in the comparison. |
| [LanceDB](https://github.com/lancedb/lancedb) | Library | Prototype an embedded vector store on local disk. | Protect the database directory and any copies or snapshots. |
| [OpenSearch](https://github.com/opensearch-project/OpenSearch) | Service | Combine keyword and vector ranking over indexed records. | Use exact fields for case IDs and test permissions at query time. |

[Back to catalog](#project-catalog)

## Knowledge and retrieval

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Haystack](https://github.com/deepset-ai/haystack) | Library | Compose retrieval, reranking and generation as separate stages. | Record what each stage discarded when a relevant source goes missing. |
| [LlamaIndex](https://github.com/run-llama/llama_index) | Library | Connect local documents to retrievers and query engines. | Explicitly configure the LLM and embedding providers. |
| [RAGFlow](https://github.com/infiniflow/ragflow) | Service | Explore a document ingestion and citation interface. | Check storage dependencies and validate page references against originals. |
| [GraphRAG](https://github.com/microsoft/graphrag) | Lab | Summarize related themes across a large collection of case notes. | Measure extraction cost and rebuild affected summaries after changes. |
| [LightRAG](https://github.com/HKUDS/LightRAG) | Library | Compare entity and relationship retrieval with plain text search. | Test ambiguous hostnames against a manually labeled set. |
| [Graphiti](https://github.com/getzep/graphiti) | Library | Represent time-varying facts such as service ownership. | Preserve validity dates and separate observations from inferred links. |
| [KAG](https://github.com/OpenSPG/KAG) | Lab | Combine a domain schema, graph reasoning and text evidence. | Define entity identifiers and require a source for each relationship. |
| [Neo4j](https://github.com/neo4j/neo4j) | Service | Store explicit links between services, owners and cases. | Keep queries bounded by role, time and relationship type. |
| [CAG reference](https://github.com/hhhuang/CAG) | Lab | Preload a small, stable handbook and reuse its cached context. | Rebuild on revision or permission changes and measure cold starts. |

[Back to catalog](#project-catalog)

## Agents and harnesses

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [NullShift](https://github.com/hegazi-sec/nullshift) | Lab | Inspect a SOC triage assistant that can use Ollama and local playbooks. | Replay synthetic alerts first and restrict integrations to read-only data. |
| [Vigil](https://github.com/Vigil-SOC/vigil) | Lab | Study an MCP-based SOC workflow with a review trail across runs. | Disable response actions for the pilot and verify who can read previous verdicts. |
| [DFIR Copilot](https://github.com/dfirvault/DFIRCopilot) | Lab | Assess a Splunk app that sends selected search results to a local Ollama model. | Review search visibility and inspect the exact fields sent to the model. |
| [SOC Triage Bot](https://github.com/jzollinger196/soc-triage-bot) | Lab | Compare preliminary Markdown and JSON reports generated from Wazuh alerts. | Check the local model configuration and compare the reported risk with analyst labels. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Library | Pause an investigation for a reviewer and resume from a checkpoint. | Bind the checkpoint to a case, user and policy version. |
| [Deep Agents](https://github.com/langchain-ai/deepagents) | Library | Evaluate a harness with a plan, file workspace and delegated tasks. | Give subtasks the same case limits and a separate scratch directory. |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Library | Validate a structured report draft against Python types. | Check every cited record independently of schema validation. |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Library | Coordinate typed steps in Python or .NET services. | Check endpoint compatibility and how state is persisted. |
| [Google ADK](https://github.com/google/adk-python) | Library | Prototype agents with tools, sessions and evaluations. | Choose local adapters and audit session storage and telemetry. |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Library | Separate evidence collection from editorial review in a workflow. | Compare the extra model calls with a single pass and human review. |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Library | Evaluate handoffs and tracing with an alternate model provider. | Configure model and trace destinations separately for local use. |
| [DeerFlow](https://github.com/bytedance/deer-flow) | Lab | Study a longer running harness with delegated work and memory. | Use a closed document set and restrict execution and web access. |
| [DSPy](https://github.com/stanfordnlp/dspy) | Library | Tune a multistep summarization pipeline against labeled results. | Keep final evaluation cases separate from optimization examples. |
| [Outlines](https://github.com/dottxt-ai/outlines) | Library | Constrain a local model’s output to a small structured vocabulary. | Include an unknown state so a missing fact need not become a guess. |

[Back to catalog](#project-catalog)

## Computer use and coding agents

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [NVIDIA-Labs Open Computer Agent (NOCA)](https://github.com/NVIDIA/NOCA) | Process | Evaluate desktop, browser and terminal automation inside an isolated test environment. | Check model routing and which screenshots or files are visible to each controller. |
| [JCode (1jehuang)](https://github.com/1jehuang/jcode) | Process | Compare a Rust coding harness across multiple development sessions. | Distinguish harness memory from model memory and check the active provider in every session. |
| [JCode (duymap)](https://github.com/duymap/jcode) | Process | Use an Ollama or LM Studio endpoint for a local terminal coding assistant. | Restrict file access to a disposable working copy and review proposed changes. |

[Back to catalog](#project-catalog)

## MCP and interoperability

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | Library | Define a narrow interface for returning approved case evidence. | Authenticate the caller and authorize each object on the server. |
| [FastMCP](https://github.com/PrefectHQ/fastmcp) | Library | Wrap an existing read-only service as typed MCP tools. | Review tool descriptions and expose only a short allowlist. |
| [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | Process | Check tool discovery, argument validation and response shapes. | Keep the inspector private and use test credentials. |
| [ContextForge](https://github.com/IBM/mcp-context-forge) | Service | Manage a registry and gateway for multiple tool servers. | Treat registration and changes to tool definitions as reviewed operations. |
| [Grafana MCP](https://github.com/grafana/mcp-grafana) | Service | Read selected dashboards and metric context during an incident. | Use read-only mode and a restricted Grafana identity together. |
| [OpenSearch MCP](https://github.com/opensearch-project/opensearch-mcp-server-py) | Service | Connect an assistant to a limited search view. | Restrict indexes and fields in the data store and cap result sizes. |
| [Splunk MCP Server 2](https://github.com/splunk/splunk-mcp-server2) | Lab | Evaluate an unofficial connector against a lab Splunk instance. | Constrain the search role and review results for sensitive fields. |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Service | Read internal issues or change history alongside a case. | Use read-only toolsets and check where the GitHub service runs. |
| [A2A](https://github.com/a2aproject/A2A) | Standard | Exchange tasks and artifacts between independent agents. | Verify peer identity and explicitly approve what crosses a team boundary. |

[Back to catalog](#project-catalog)

## Agentic security testing frameworks

Framework names link to evidence and research. [Read the evidence guide](guides/frameworks.md) for the difference between an incident report, a detection and a project listing.

| Framework | Form | What the source establishes | Analyst check |
| --- | --- | --- | --- |
| [ARTEX](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) | Reference | Microsoft documents misuse of this agentic testing framework in incidents. | Check the assessment window and affected assets. Multiple operators can use the same framework. |
| [HexStrike AI](https://research.splunk.com/web/4557a3dc-8e46-4e58-995f-f3c8e85bc443/) | Reference | Splunk includes this MCP-connected framework in its HTTP user-agent detection. | A user-agent match can come from an authorized test. Verify the client identity and surrounding requests. |
| [ArikExploit-AI](https://github.com/majidershadi/awesome-self-hosted-security-ai/blob/main/guides/frameworks.md#arikexploit-ai) | Reference | The publisher describes a self-hosted AI security testing platform. This entry is based on project metadata. | Verify the product identity in your inventory. The listing alone establishes no incident history. |
| [Cairn](https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks) | Reference | Wiz reports seeing Cairn in incident investigations alongside other frameworks. | Separate evidence about a shared host from evidence about a specific session. |
| [PentAGI](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/434989d) | Reference | CISA names PentAGI in its advisory on abuse of agentic offensive frameworks. | Compare the reported time and scope with the approved assessment record before assigning an owner. |
| [CyberStrikeAI](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/) | Reference | Microsoft analyzes activity linked to CyberStrikeAI. Some sources write Cyber Strike AI. | Keep the AI suffix when normalizing names. AWS lists CyberStrike separately. |
| [Strix](https://research.splunk.com/web/4557a3dc-8e46-4e58-995f-f3c8e85bc443/) | Reference | Splunk documents Strix as a short label that can also match unrelated software. | Inspect the complete client string and corroborate it with identity or application logs. |
| [CyberStrike](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-waf-detects-agentic-frameworks/) | Reference | AWS tracks this label separately from CyberStrike AI in its network reputation coverage. | Save the original label and the provider that assigned it before merging alerts. |
| [RedAmon](https://www.extrahop.com/blog/new-frameworks-familiar-tools-examining-agentic-offensive-framework-infrastructure) | Reference | ExtraHop included RedAmon in a study of infrastructure associated with testing frameworks. | Check whether the source describes hosted files or observed activity involving your systems. |
| [RedCell](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-network-firewall-agentic-offensive-frameworks/) | Reference | AWS Network Firewall includes RedCell in its framework indicator coverage. | Retain the provider and observation date. Confirm which service received the traffic. |
| [ScopeWeaver](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-waf-detects-agentic-frameworks/) | Reference | AWS includes ScopeWeaver in its framework-related IP reputation coverage. | Distinguish a request blocked at the edge from one that reached the application. |
| [Xalgorix](https://www.extrahop.com/blog/new-frameworks-familiar-tools-examining-agentic-offensive-framework-infrastructure) | Reference | ExtraHop lists Xalgorix in its infrastructure survey. AWS also names it in network coverage. | Check dates and hosting changes before linking historical observations to a current address. |
| [AutoHunter](https://www.extrahop.com/blog/new-frameworks-familiar-tools-examining-agentic-offensive-framework-infrastructure) | Reference | ExtraHop identified AutoHunter in a survey of servers carrying framework artifacts. | Where several products share a host, keep their evidence separate until a link is established. |
| [Pojun](https://breach-signal.com/threat-actors/unit-42-agentic-offensive-frameworks-mitigations/) | Reference | A published summary of Unit 42 research includes the Pojun AI Pentest Framework. | Keep the report’s population and time period with any prevalence claim. |
| [OpenHack v2](https://openhack.com/trust) | Reference | Review data handling for a local security dashboard backed by a configurable model provider. | Check which source excerpts can reach the chosen provider and which findings stay on the workstation. |
| [Shannon](https://www.riskinsight-wavestone.com/en/2026/04/agentic-ai-for-offensive-security/) | Reference | Wavestone names Shannon in a review of AI security testing projects. | Distinguish the projects mentioned in the review from the one its authors benchmarked. |
| [PentestGPT](https://www.usenix.org/conference/usenixsecurity24/presentation/deng) | Reference | A USENIX Security paper describes an academic evaluation of LLM-assisted testing. | Record the study year and experimental setting before drawing conclusions about a current deployment. |
| [PentestAgent](https://arxiv.org/abs/2411.05185) | Reference | A research paper describes a framework named PentestAgent. | Use the paper title and authors to distinguish the research artifact from similarly named software. |

[Back to catalog](#project-catalog)

## Security evidence

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Fluent Bit](https://github.com/fluent/fluent-bit) | Service | Collect small streams of structured events close to the source. | Set backpressure limits and watch how much remains on disk. |
| [Vector](https://github.com/vectordotdev/vector) | Service | Transform records and remove sensitive fields before indexing. | Keep lineage to the restricted original and check failed transforms. |
| [OCSF](https://github.com/ocsf/ocsf-schema) | Standard | Normalize event categories from different security products. | Keep the source schema version and unmapped fields for review. |
| [ECS](https://github.com/elastic/ecs) | Standard | Align event and host fields across Elastic-oriented inputs. | Preserve source identifiers and distinguish ingest time from event time. |
| [Wazuh](https://github.com/wazuh/wazuh) | Service | Use endpoint alerts and inventory as inputs for a case summary. | Export a bounded view with stable alert IDs. |
| [Drain3](https://github.com/logpai/Drain3) | Library | Group repetitive messages into templates before summarizing a noisy interval. | Trace every group to the raw events and preserve rare values in a restricted view. |
| [Timesketch](https://github.com/google/timesketch) | Service | Let analysts collaborate on a forensic timeline before drafting a handover. | Verify time zones and keep tags and comments distinct from original records. |
| [Security Onion](https://github.com/Security-Onion-Solutions/securityonion) | Service | Evaluate an integrated monitoring and case environment. | Plan storage and review edition terms before adding more services. |
| [Zeek](https://github.com/zeek/zeek) | Service | Add network session context to a timeline. | Use time bounds and keep raw traffic outside the prompt. |
| [Suricata](https://github.com/OISF/suricata) | Service | Link a network alert to its EVE event and flow. | Retain the signature revision and distinguish alerts from confirmed incidents. |
| [Sigma](https://github.com/SigmaHQ/sigma) | Standard | Give a reviewer the rule context behind an alert. | Record local modifications and which log source the rule expects. |
| [pySigma](https://github.com/SigmaHQ/pySigma) | Library | Parse Sigma metadata into a consistent rule catalog. | Compare translated field mappings against known sample events. |
| [Hayabusa](https://github.com/Yamato-Security/hayabusa) | Process | Create an offline timeline from authorized Windows event logs. | Keep channel and record IDs so the analyst can reopen the event. |
| [Chainsaw](https://github.com/WithSecureOpenSource/chainsaw) | Process | Review exported Windows artifacts alongside an incident narrative. | Track original file hashes and timezone handling. |
| [MISP](https://github.com/MISP/MISP) | Service | Bring vetted intelligence, sightings and context into a case. | Respect sharing groups, distribution limits and observation dates. |
| [OpenCTI](https://github.com/OpenCTI-Platform/opencti) | Service | Follow relationships between reports, observables and sources. | Keep source confidence and marking restrictions with each fact. |
| [ATT&CK STIX data](https://github.com/mitre-attack/attack-stix-data) | Standard | Use a pinned vocabulary for analyst-reviewed classifications. | A label describes a behavior and cannot prove that it occurred. |
| [Syft](https://github.com/anchore/syft) | Process | Inventory packages in the assistant’s own deployment via an SBOM. | Keep the image digest with the inventory and refresh it on rebuild. |

[Back to catalog](#project-catalog)

## Cases and reporting

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [Tracecat](https://github.com/TracecatHQ/tracecat) | Service | Route drafts and review tasks through a security workflow. | Check retries and ensure the same case cannot create duplicate tickets. |
| [Shuffle](https://github.com/Shuffle/Shuffle) | Service | Coordinate approved handoffs between existing security tools. | Give each connector only the access its own step requires. |
| [DFIR-IRIS](https://github.com/dfir-iris/iris-web) | Service | Maintain incident timelines, evidence, assets and analyst notes. | Keep generated drafts separate from original observations. |
| [OWASP Faction](https://github.com/factionsecurity/OWASP-Faction-2) | Service | Manage assessment findings, peer review, reports and retests. | Check edition features and review evidence before a report leaves the team. |
| [DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | Service | Consolidate findings and follow remediation over time. | Test duplicate matching against recurring issues with different owners. |
| [Dradis CE](https://github.com/dradis/dradis-ce) | Service | Collect team evidence and notes for an assessment. | Check whether your required export format is available in Community Edition. |
| [SysReptor](https://github.com/Syslifters/sysreptor) | Service | Produce styled PDF reports from structured fields and Markdown. | Inspect page breaks and sensitive attachments in the final PDF. |
| [Ghostwriter](https://github.com/GhostManager/Ghostwriter) | Service | Link project information, reusable findings and report templates. | Make a named reviewer responsible for the exported version. |
| [Faraday](https://github.com/infobyte/faraday) | Service | Organize imported findings by workspace and asset. | Verify edition-specific integrations and asset matching before bulk imports. |

[Back to catalog](#project-catalog)

## Isolation and governance

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [OpenShell](https://github.com/ai-openshell/openshell) | Service | Constrain filesystem, process and network access in an agent sandbox. | Verify blocked destinations and confirm that a denied action leaves an audit event. |
| [Open Policy Agent](https://github.com/open-policy-agent/opa) | Service | Evaluate access decisions separately from the model. | Test deny cases and fail closed if policy cannot be evaluated. |
| [OpenBao](https://github.com/openbao/openbao) | Service | Manage narrowly scoped service secrets outside prompts. | Verify lease revocation and redact errors and traces. |
| [gVisor](https://github.com/gvisor/gvisor) | Process | Add isolation around document workers and temporary jobs. | Validate syscall compatibility and enforce network restrictions separately. |
| [Presidio](https://github.com/data-privacy-stack/presidio) | Library | Redact obvious personal data before building an evaluation corpus. | Add local identifiers and sample the result for missed entities. |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Library | Constrain conversation flows and inspect model interactions. | Keep permissions in the underlying services even when checks pass. |
| [Cosign](https://github.com/sigstore/cosign) | Process | Check signed artifacts against an expected publisher identity. | Define trusted issuers and plan for offline verification. |
| [Safetensors](https://github.com/safetensors/safetensors) | Library | Load tensor data in a format that avoids executable pickle payloads. | Review tokenizer files and custom model code separately. |

[Back to catalog](#project-catalog)

## Evaluation and observability

| Project | Form | Where it helps | What to check |
| --- | --- | --- | --- |
| [SOCBench](https://github.com/DeepTempo/socbench) | Lab | Compare SOC workflows on task results, reliability, latency and cost. | Check the tasks and scoring assumptions against your own queue. |
| [Loghub](https://github.com/logpai/loghub) | Lab | Replay published log datasets for parser and summarization comparisons. | Check individual dataset terms and avoid treating log labels as incident verdicts. |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Lab | Establish a repeatable model baseline before adding tools. | Repeat the evaluation on private, sanitized domain examples. |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Process | Run regression cases across local prompts and providers. | Explicitly configure local evaluators and protect result files. |
| [Ragas](https://github.com/vibrantlabsai/ragas) | Library | Score whether retrieved passages and answers support one another. | Calibrate the judge against human labels and measure citation accuracy directly. |
| [DeepEval](https://github.com/confident-ai/deepeval) | Library | Add answer-quality checks to an application test suite. | Pin the evaluator model and save its rubric with each run. |
| [Langfuse](https://github.com/langfuse/langfuse) | Service | Trace a case across retrieval, model calls and review feedback. | Mask content before collection and restrict access to traces. |
| [Phoenix](https://github.com/Arize-ai/phoenix) | Service | Explore failed retrieval and tool calls in a local trace viewer. | Check whether spans contain prompts, tokens or case fragments. |
| [OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector) | Service | Route service traces and metrics to approved internal destinations. | Review every exporter and drop sensitive attributes at the source. |
| [Prometheus](https://github.com/prometheus/prometheus) | Service | Track queue length, time to first token and failure rates. | Avoid case IDs and account names in labels. |
| [Grafana](https://github.com/grafana/grafana) | Service | Show tail latency and reviewer outcomes on a team dashboard. | Check dashboard and data-source permissions separately. |

[Back to catalog](#project-catalog)
