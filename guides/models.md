# Local models for security teams

[Home](../README.md) · [Comparison graphic](../assets/models.svg) · [Source data](../assets/model-specs.csv) · [Memory guide](hardware.md)

Start with the task. A token classifier can find names in a handover, a retriever can locate the relevant policy, and a generator can draft a summary. For each job, compare quality against the time a reviewer spends fixing the result.

**Values** is the rounded count from the publisher’s Safetensors metadata, including stored values beyond the nominal model size where applicable. The two GiB columns show the same count multiplied by 4 or 16 bits and divided by 8 × 2³⁰. They are hypothetical raw storage costs for comparison. Actual file formats, mixed precision, tied weights, quantization support, cache and runtime overhead can change memory use substantially. Neither column predicts peak VRAM.

**Tokens** gives the model card’s native window or default sequence limit, using the published configuration when the card omits it. In generation, input and output share the available window. A server may set a lower limit. Some models need a specific chat template or modality adapter. Verify tool calling end to end with your runtime before allowing it to access case data.

Model names link to the publisher. The revision links pin the files reviewed for this comparison. The license column summarizes the model card tag. Check the actual terms at the source.

## Security and evidence review

| Model | Values | Tokens | 4-bit GiB | 16-bit GiB | Example use | License | Revision |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| [SecureBERT 2.0 NER](https://huggingface.co/cisco-ai/SecureBERT2.0-NER) | 149.6M | 8,192 | 0.07 | 0.28 | Entity extraction | Apache 2.0 | [792db5b](https://huggingface.co/cisco-ai/SecureBERT2.0-NER/tree/792db5b533118afee8c3fab86db119d09ab77ff6) |
| [ProtectAI DeBERTa v2](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2) | 184.4M | 512 | 0.09 | 0.34 | Prompt screening | Apache 2.0 | [90c9989](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/tree/90c9989b1a342275dd0d1a95aad283c04e075671) |
| [Granite Guardian 3.2 3B-A800M](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m) | 3.30B | 131,072 | 1.54 | 6.14 | Passage relevance | Apache 2.0 | [3de033d](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m/tree/3de033d89b499a18d9a573b5192bf3b967ef48c5) |
| [Granite Guardian 3.3 8B](https://huggingface.co/ibm-granite/granite-guardian-3.3-8b) | 8.17B | 131,072 | 3.80 | 15.22 | Claim support | Apache 2.0 | [b3421ed](https://huggingface.co/ibm-granite/granite-guardian-3.3-8b/tree/b3421eda4ba6fc9f9a71121d7e62de08827469a4) |
| [gpt-oss-safeguard-20b](https://huggingface.co/openai/gpt-oss-safeguard-20b) | 20.91B | 131,072 | 9.74 | 38.96 | Policy review | Apache 2.0 | [8a11e17](https://huggingface.co/openai/gpt-oss-safeguard-20b/tree/8a11e17b25c973a24099d4016bf2e17dd7ec1574) |

## Generation and case summaries

| Model | Values | Tokens | 4-bit GiB | 16-bit GiB | Example use | License | Revision |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| [Granite 4.0 Micro](https://huggingface.co/ibm-granite/granite-4.0-micro) | 3.40B | 131,072 | 1.58 | 6.34 | Brief handovers | Apache 2.0 | [56111ae](https://huggingface.co/ibm-granite/granite-4.0-micro/tree/56111ae135df9c53a78c99028e7bc24035a9e979) |
| [Phi-4 Mini Instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | 3.84B | 131,072 | 1.79 | 7.15 | Ticket summaries | MIT | [cfbefac](https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/cfbefacb99257ffa30c83adab238a50856ac3083) |
| [Qwen3 4B Instruct 2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | 4.02B | 262,144 | 1.87 | 7.49 | Structured notes | Apache 2.0 | [cdbee75](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554) |
| [Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it) | 5.12B | 131,072 | 2.39 | 9.54 | Screenshot review | Apache 2.0 | [4adf157](https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37) |
| [Granite 4.0 H Tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | 6.94B | 131,072 | 3.23 | 12.92 | Case handovers | Apache 2.0 | [791e0d3](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/tree/791e0d3d28c86e106c9b6e0b4cecdee0375b6124) |
| [Gemma 4 E4B IT](https://huggingface.co/google/gemma-4-E4B-it) | 8.00B | 131,072 | 3.72 | 14.89 | Image and text notes | Apache 2.0 | [4ecc2ba](https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c) |
| [Qwen3.5 9B](https://huggingface.co/Qwen/Qwen3.5-9B) | 9.65B | 262,144 | 4.50 | 17.98 | Dashboard context | Apache 2.0 | [c202236](https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | 20.91B | 131,072 | 9.74 | 38.96 | Evidence synthesis | Apache 2.0 | [6cee5e8](https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee) |
| [Gemma 4 26B A4B IT](https://huggingface.co/google/gemma-4-26B-A4B-it) | 25.81B | 262,144 | 12.02 | 48.07 | Mixed evidence | Apache 2.0 | [4d7ae49](https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| [Qwen3.8 27B](https://huggingface.co/Qwen/Qwen3.8-27B) | 27.78B | 262,144 | 12.94 | 51.75 | Report drafting | Apache 2.0 | [3756181](https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0) |
| [Granite 4.0 H Small](https://huggingface.co/ibm-granite/granite-4.0-h-small) | 32.21B | 131,072 | 15.00 | 59.99 | Long case histories | Apache 2.0 | [b8c0982](https://huggingface.co/ibm-granite/granite-4.0-h-small/tree/b8c0982bab7fde4eb48110f5a069527c008fab39) |
| [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | 116.83B | 131,072 | 54.40 | 217.61 | Complex reviews | Apache 2.0 | [b5c939d](https://huggingface.co/openai/gpt-oss-120b/tree/b5c939de8f754692c1647ca79fbf85e8c1e70f8a) |

## Retrieval and ranking

| Model | Values | Tokens | 4-bit GiB | 16-bit GiB | Example use | License | Revision |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | 22.7M | 256 | 0.01 | 0.04 | Short ticket search | Apache 2.0 | [1110a24](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) |
| [BGE Small EN v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) | 33.4M | 512 | 0.02 | 0.06 | English runbooks | MIT | [5c38ec7](https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a) |
| [all-mpnet-base-v2](https://huggingface.co/sentence-transformers/all-mpnet-base-v2) | 109.5M | 384 | 0.05 | 0.20 | Similar incidents | Apache 2.0 | [e8c3b32](https://huggingface.co/sentence-transformers/all-mpnet-base-v2/tree/e8c3b32edf5434bc2275fc9bab85f82640a19130) |
| [BGE Base EN v1.5](https://huggingface.co/BAAI/bge-base-en-v1.5) | 109.5M | 512 | 0.05 | 0.20 | Passage search | MIT | [a5beb1e](https://huggingface.co/BAAI/bge-base-en-v1.5/tree/a5beb1e3e68b9ab74eb54cfd186867f64f240e1a) |
| [Multilingual E5 Small](https://huggingface.co/intfloat/multilingual-e5-small) | 117.7M | 512 | 0.05 | 0.22 | Cross-language search | MIT | [614241f](https://huggingface.co/intfloat/multilingual-e5-small/tree/614241f622f53c4eeff9890bdc4f31cfecc418b3) |
| [Granite Embedding 278M](https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual) | 278.0M | 512 | 0.13 | 0.52 | Multilingual notes | Apache 2.0 | [a9cb533](https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual/tree/a9cb5338491faf32b73dd17b714a31821c021bbf) |
| [Qwen3 Embedding 0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | 595.8M | 32,768 | 0.28 | 1.11 | Document retrieval | Apache 2.0 | [97b0c61](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3) |
| [Qwen3 Embedding 4B](https://huggingface.co/Qwen/Qwen3-Embedding-4B) | 4.02B | 32,768 | 1.87 | 7.49 | Long document search | Apache 2.0 | [5cf2132](https://huggingface.co/Qwen/Qwen3-Embedding-4B/tree/5cf2132abc99cad020ac570b19d031efec650f2b) |
| [Qwen3 Reranker 0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | 595.8M | 32,768 | 0.28 | 1.11 | Passage reranking | Apache 2.0 | [e61197e](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473) |
| [Qwen3 Reranker 4B](https://huggingface.co/Qwen/Qwen3-Reranker-4B) | 4.02B | 32,768 | 1.87 | 7.49 | Candidate ranking | Apache 2.0 | [22e6836](https://huggingface.co/Qwen/Qwen3-Reranker-4B/tree/22e683669bc0f0bd69640a1354a6d0aebcfeede5) |

## Reading the numbers

The Gemma E-series names describe effective size. Stored embeddings also take space. For mixtures of experts, the active count describes part of the compute per token while the deployment still has to accommodate the other experts.

SecureBERT 2.0 NER lists an 8,192-token architecture and a 1,024-token training length. Evaluate longer inputs separately. The MiniLM and MPNet rows use their default sentence-transformer truncation limits. For a reranker, account for the query and passage together.

To choose between two rows, run the [handover exercise](case-review.md) for generators, check the rank of the current runbook for retrievers, and measure missed entities or false alarms for classifiers. A model acting as a judge can disagree with the analyst. Keep human decisions for the final score.
