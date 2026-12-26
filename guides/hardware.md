# Sizing a local model server

[Home](../README.md) · [Inference choices](../CATALOG.md#inference) · [Memory and training](../CATALOG.md#memory-and-training)

A model that answers one short question on a quiet machine can stall when four analysts paste case histories at once. Start with the longest ordinary handover, decide how many people might submit one together, then size the server around that workload.

## Work the numbers

Consider a hypothetical decoder with 8 billion parameters, 32 full-attention layers, 8 key/value heads per layer and a head dimension of 128. Use 4-bit weights and a 16-bit KV cache. The key/value cache stores attention state for tokens the model has already processed.

| Allocation | Calculation | Size |
| --- | --- | ---: |
| Raw weights | 8,000,000,000 × 4 bits ÷ 8 | 3.73 GiB |
| KV per token | 2 × 32 layers × 8 KV heads × 128 values × 2 bytes | 128 KiB |
| KV for one 8,192-token stream | 128 KiB × 8,192 | 1 GiB |
| Weights plus one stream | 3.73 + 1 | 4.73 GiB |
| Weights plus four independent streams | 3.73 + 4 | 7.73 GiB |

Count prompt **and** generated tokens. The leading 2 covers keys and values. Use the number of KV heads, which can be smaller than the number of query heads. The example assumes one shared copy of the weights, equal key and value dimensions, and no prefix sharing. One GiB equals 2³⁰ bytes.

The extra 0.27 GiB on an 8 GiB card would leave very little room for scales, unquantized tensors, compute buffers, the driver and other applications. Measure actual memory use under load. A quantization label is an approximation. Inspect the size of the particular files and use the runtime’s memory report.

The [offline estimator](../README.md#offline-explorer) lets you change these inputs. Use model-specific figures for hybrid attention, sliding windows, latent attention, vision encoders or recurrent state. For mixture-of-experts models, account for **all** the weights you store, including experts that a given token skips.

## When weights spill into RAM

**Want to run a model on the CPU?** Follow the [RAM inference walkthrough](ram-inference.md) for llama.cpp and Ollama commands, two GGUF examples and a check for actual model placement.

For supported models with more weights than fit comfortably in memory, [Colibri on Windows](ram-inference.md#colibri-on-windows) compares CPU and Vulkan with the same model. The walkthrough also covers MoE-Infinity, KTransformers, PowerInfer and Unsloth.

System RAM can help a larger model fit. A discrete GPU still has its own memory and transfer limits. The useful question is which bytes need to move for each generated token.

| Approach | What changes | A useful comparison |
| --- | --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) hybrid inference | Some layers run on the CPU while others run on the GPU. | Step through different placements with one GGUF file. Record prompt processing and generation separately. |
| [vLLM](https://docs.vllm.ai/en/latest/configuration/engine_args/) weight offload | Supported configurations keep part of the weights in host memory. Check the installed version’s `--cpu-offload-gb` option. | Compare end-to-end latency with a smaller resident checkpoint. Transfers over a slow link can dominate. |
| [KTransformers](https://github.com/kvcache-ai/ktransformers) | Selected experts can run on different processors in supported MoE architectures. | Measure with realistic prompts. Expert selection and CPU memory bandwidth matter. |
| [Accelerate](https://huggingface.co/docs/accelerate/en/usage_guides/big_modeling) | A device map dispatches parts of a model across devices, CPU memory or disk. | Treat disk placement as a capacity experiment and time a full response. |
| [MLX LM](https://github.com/ml-explore/mlx-lm) | On Apple silicon, CPU and GPU share physical memory. | Track system memory pressure with the browser and index open. Leave headroom for the OS. |

**If only long requests fail**, look at attention state first. [Transformers cache strategies](https://huggingface.co/docs/transformers/kv_cache) include moving KV state to CPU. [LMCache](https://github.com/LMCache/LMCache) and [SGLang HiCache](https://docs.sglang.io/docs/advanced_features/hicache_design) can reuse previously computed state across storage tiers. That helps most when requests repeat a long prefix. Test cache misses, restrict reuse to authorized contexts and include stored state in the deletion policy.

## Choose a first test

| Available machine | Start here | What would make you change course? |
| --- | --- | --- |
| CPU-only laptop, 16 GiB RAM | Try a small 2–4B quantized instruction checkpoint and one short packet. | If generation drags, try a smaller checkpoint before buying more RAM. |
| Workstation, 8–12 GiB discrete GPU | Test a 7–9B quantized model, one user, with short and long inputs. | If only long inputs fail, reduce live tokens and compare KV strategies. |
| Apple silicon, 24–32 GiB unified memory | Compare MLX LM with llama.cpp on equivalent model revisions. | If memory pressure climbs, separate indexing from generation. |
| Shared GPU host, 24 GiB or more | Compare vLLM and SGLang on a supported model with two, four and eight simultaneous requests. | Watch queue time, memory use and completion rate as context grows. |

These are starting experiments. Check the exact model architecture, quantization, backend and driver support. [llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md) helps separate prompt processing speed from generation speed. Replay complete requests through the actual UI as well.

Record the model revision, chat template, context, quantization, runtime version, hardware and concurrency. Keep cold and warm runs separate. Report median and p95 time to first token, output tokens per second, peak host RAM and VRAM, and the number of correct handovers. Save failures alongside successful runs.

## When to fine-tune

If the answer quotes an old policy, fix ingestion and retrieval. If the correct evidence is present but the assistant repeatedly blends observations with assumptions, try an explicit output schema and a few reviewed examples. A recurring failure across many cases is a better reason to try an adapter.

[Unsloth](https://github.com/unslothai/unsloth) and [LlamaFactory](https://github.com/hiyouga/LlamaFactory) offer ways to get a first training run moving. [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) is useful for versioned recipes. [PEFT](https://github.com/huggingface/peft) and [TRL](https://github.com/huggingface/trl) give you direct control over adapters and training. [QLoRA](https://arxiv.org/abs/2305.14314) trains small adapters through a frozen quantized base. Training adds activations, gradients and optimizer state beyond the inference estimate above. [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) offers training-specific offload options.

Build examples from material you have permission to reuse. Remove identifiers and secrets, split related tickets into the same partition and keep a later time window for testing. Compare the base model, a prompted baseline and the adapter on identical evidence. Check for memorized identifiers, changes in citation quality and regressions on missing evidence. Record the base revision, adapter, tokenizer, template and evaluation results together. Retain the previous deployment for rollback.
