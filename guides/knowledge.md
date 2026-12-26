# Choosing what the model gets to see

[Home](../README.md) · [Retrieval tools](../CATALOG.md#knowledge-and-retrieval) · [Agent harnesses](../CATALOG.md#agents-and-harnesses) · [MCP tools](../CATALOG.md#mcp-and-interoperability)

Suppose a collector stops sending events during a change window. The ticket mentions an old hostname, the asset register lists a new owner and two runbooks describe different thresholds. Simply pasting more documents into the chat risks giving the assistant contradictory instructions.

Start by separating the questions. What happened comes from the event record. Who owned the collector at the time comes from a dated assignment. What to do next comes from the approved runbook revision. Each answer needs an identifiable source.

## Four ways to supply knowledge

| Method | When it earns its cost | A failure to test |
| --- | --- | --- |
| [Retrieval-augmented generation (RAG)](https://arxiv.org/abs/2005.11401) | Find a few relevant passages in a changing library of procedures. | A retired procedure ranks above the current revision. |
| [GraphRAG](https://arxiv.org/abs/2404.16130) | Explore themes across many related incident reports. | A summary merges unrelated hosts with similar names. |
| [Knowledge-augmented generation (KAG)](https://github.com/OpenSPG/KAG) | Use an explicit domain schema and reasoning over evidence, such as ownership relationships over time. | The graph contains an inferred link without a source or validity period. |
| [Cache-augmented generation (CAG)](https://arxiv.org/abs/2412.15605) | Reuse a short, stable handbook that fits into the context window. | A policy changes or a user loses access while an old cache still exists. |

For a handful of sources, try a direct database lookup or a fixed evidence packet first. An exact record ID is often the best retrieval key you have. Embeddings become useful when an analyst asks for “silent collectors” and the document calls it a “telemetry gap.”

### Make retrieval inspectable

Keep the original file in restricted storage. Extract sections with [Docling](https://github.com/docling-project/docling) or [Apache Tika](https://github.com/apache/tika). Give each chunk a source ID, revision, page or line range, access scope and time of validity. Keep a table heading with its rows. Check a sample of scanned identifiers against the page before indexing them.

For the first comparison, run exact and keyword search alongside local embeddings such as [BGE-M3](https://huggingface.co/BAAI/bge-m3). Apply access and revision filters in **both** paths before returning passages. Combine rankings and optionally rerank a small candidate set. Log the permitted source IDs at each stage. If the correct paragraph never reached the model, changing the prompt is unlikely to help.

For a graph, use stable identifiers for a device, its service and its owner. Store the start and end of an assignment plus a reference to the record that established it. Query the graph at the time of the incident. For a single relationship, a dated SQL join can answer the same question with less maintenance.

For CAG, keep only approved shared material in the reusable prefix. Key cached state by access scope, policy revision, content digest, model, tokenizer and template. Invalidate it on changes. Runtime prefix caching is an optimization that can also help RAG. CAG is the design choice to preload the relevant collection.

### A practical comparison

Create a small test set with an exact ID, a paraphrase, a changed owner, an obsolete document, an unanswered question and a document outside the analyst’s scope. Write down the permitted evidence IDs before the test. Run the same questions against keyword search, hybrid retrieval and any proposed graph or cache. Keep a graph only if it resolves questions that simpler retrieval regularly misses.

## Tools and agents

A chat interface handles the conversation. An agent can choose the next action. The **harness** is the surrounding software that gives the agent its state, tool permissions, retry budget, checkpoints and stopping conditions. An evaluation harness runs repeatable tests against that system. Those jobs are easy to confuse when comparing projects.

| Need | Consider | First constraint |
| --- | --- | --- |
| An internal chat window | [Open WebUI](https://github.com/open-webui/open-webui), [LibreChat](https://github.com/LibreChat-AI/LibreChat) | Keep uploads and embeddings inside the approved environment. |
| A personal assistant | [OpenClaw](https://github.com/openclaw/openclaw), [Hermes Agent](https://github.com/NousResearch/hermes-agent), [nanobot](https://github.com/HKUDS/nanobot) | Start with a separate workspace, local model and no outbound messaging. |
| A minimal example | [Robert Watkin’s OpenBot](https://github.com/robert-watkin/openbot) | Treat it as a prototype and check the features present in the current revision. |
| A reproducible case workflow | [LangGraph](https://github.com/langchain-ai/langgraph), [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Validate source references and pause for review before any release. |
| Multiple research steps | [Deep Agents](https://github.com/langchain-ai/deepagents), [DeerFlow](https://github.com/bytedance/deer-flow) | Bound time, files, tools and delegation for each subtask. |
| A SOC-oriented reference | [NullShift](https://github.com/hegazi-sec/nullshift), [SOCBench](https://github.com/DeepTempo/socbench) | Inspect a triage workflow in the first project and compare evaluation ideas in the second. |

For agentic security testing frameworks, see the [separate framework reference](frameworks.md). It covers how to interpret names such as ARTEX or HexStrike AI in a case record and how to verify the scope of an approved assessment.

## Desktop, coding and chat assistants

Before sharing a case, decide what the assistant needs to see. A chat service might need only a redacted paragraph. A desktop agent could also see open windows, notification previews and clipboard contents. A coding assistant may have access to files outside the current editor tab.

| Project | What distinguishes it | First review |
| --- | --- | --- |
| [NVIDIA-Labs Open Computer Agent (NOCA)](https://docs.nvidia.com/noca/docs/overview) | Separate controllers cover the desktop, browser and terminal. The agent runs with OpenShell. | Start with a clean test desktop. Verify the [inference endpoint](https://docs.nvidia.com/noca/docs/docs/inference) for each role before sending screenshots. |
| [OpenShell](https://github.com/ai-openshell/openshell) | A runtime for applying file, process and network policies to agents. | Try one permitted file and one restricted file with synthetic content. Check that the recorded decision matches the policy. |
| [JCode by 1jehuang](https://github.com/1jehuang/jcode) | A Rust harness designed for several coding sessions. | Account for the model server separately when comparing memory use. |
| [JCode by duymap](https://github.com/duymap/jcode) | A terminal assistant with local Ollama and LM Studio options. | Confirm which directory it can edit and review the resulting diff. |
| [OpenBot by CopilotKit](https://github.com/CopilotKit/OpenBot) | A self-hostable assistant workspace with configurable providers. | Verify that attachments and model calls follow the same retention rules. |
| [OpenBot by regnull](https://github.com/regnull/openbot) | Persistent bots can hand off tasks and retain memory. | Check whether access to an old case survives a role change. |
| [OpenBot by Robert Watkin](https://github.com/robert-watkin/openbot) | A small reference implementation for a local chat turn. | Confirm the current release supports the interaction you need. |

Keep the project owner in an inventory entry. A label such as “OpenBot” alone cannot tell a reviewer which product processed the conversation.

## Give MCP a narrow job

[Model Context Protocol](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) standardizes how a host connects to tools and context. [Agent2Agent](https://github.com/a2aproject/A2A) concerns communication between agents. Neither can decide whether a particular analyst is entitled to a particular case. That decision belongs to your services.

For a first read-only integration, let the tool accept a case ID and a short time window. Derive the analyst identity from the authenticated session. Check case access at the service and again when resolving cited evidence. Return only the permitted event IDs, timestamps, source references and a bounded excerpt. When access is denied, stop without describing restricted records. Keep credentials outside model input and validate token audiences. Avoid forwarding incoming bearer tokens to unrelated downstream services.

[Grafana MCP](https://github.com/grafana/mcp-grafana) or [OpenSearch MCP](https://github.com/opensearch-project/opensearch-mcp-server-py) can provide context if their service identities are scoped appropriately. The [Splunk MCP Server 2 repository](https://github.com/splunk/splunk-mcp-server2) describes itself as unofficial. Evaluate connectors with synthetic data before connecting a live index.

Tool outputs, log messages and attachments can contain text that looks like a request. Treat it as evidence. Restrict available actions in code, cap call counts and response sizes, and stop on conflicting records. A report stays a draft until a reviewer approves it. See [OWASP’s guidance on excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).

### Test the boundary after a restart

Stage the model, tokenizer, OCR assets and local embedding and reranking models. Disable unapproved providers, tracing destinations, web search, analytics and plugins. Block external connections and test a fresh session, document upload, search, model failure, export and restart. Inspect attempted connections as well as successful ones. Test with two users who have different case permissions. Repeat after any connector or model upgrade.

Finally, remove a test document and check the source, extracted text, vector index, graph summaries, caches, chat history and traces. Document the backup retention window. A delete button on the chat screen covers only one part of that path.
