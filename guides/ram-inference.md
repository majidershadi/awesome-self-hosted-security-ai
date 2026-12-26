# Running a large model mainly in system RAM

[Hardware guide](hardware.md) · [Offline calculator](../README.md#offline-explorer) · [Inference engines](../CATALOG.md#inference)

If the model is larger than your GPU memory, start with the CPU. Load a quantized GGUF file into system memory, limit the context and run a single request. Once you have a working baseline, move a small amount of work onto the GPU and measure the difference. More RAM can make a model fit. Decode speed will still depend on the CPU, RAM bandwidth and the amount of data moved between devices.

## Choose a model before downloading it

For a workstation with **32 GiB of RAM and 4 GiB of VRAM**, try the 14B row first. Check how much memory is actually available on the machine running inference. A browser, virtual machine or search index can take a substantial share of the installed RAM.

**Choose a path** · [Colibri on Windows](#colibri-on-windows) · [CPU-only llama.cpp](#cpu-only-inference) · [Ollama](#keep-an-existing-ollama-setup)

| Example checkpoint | Published GGUF size | KV at 4,096 tokens | KV at 8,192 tokens | File + KV at 4,096 |
| --- | ---: | ---: | ---: | ---: |
| [Qwen3 14B Q4_K_M](https://huggingface.co/Qwen/Qwen3-14B-GGUF/blob/main/Qwen3-14B-Q4_K_M.gguf) | 9.0 GB ≈ 8.38 GiB | 0.625 GiB | 1.25 GiB | ≈ 9.01 GiB |
| [Qwen3 30B-A3B Q4_K_M](https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF/blob/main/Qwen3-30B-A3B-Q4_K_M.gguf) | 18.6 GB ≈ 17.32 GiB | 0.375 GiB | 0.75 GiB | ≈ 17.70 GiB |

These are **planning estimates** for one stream with a 16-bit KV cache. The file sizes are rounded decimal GB from the publisher. The sums use unrounded conversions to GiB and exclude runtime buffers, other applications and OS overhead. Memory mapping and backend allocation affect measured residency. Leave several GiB free beyond these estimates. If a VM hosts the model, use its memory limit. If a VM only sends requests, check the inference host.

Why does the bigger model have a smaller cache? The [14B configuration](https://huggingface.co/Qwen/Qwen3-14B/blob/main/config.json) uses 40 attention layers and eight KV heads. The [30B configuration](https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/config.json) uses 48 layers and four KV heads. Both have a head size of 128. For this example the cache uses `2 × layers × KV heads × head size × 2 bytes × tokens`. Doubling the context doubles this part of the estimate. The [30B mixture of experts](https://huggingface.co/Qwen/Qwen3-30B-A3B) activates roughly 3.3 billion parameters per token. Its complete weights still need to be accessible.

## Colibri on Windows

[JustVugg’s Colibri](https://github.com/JustVugg/colibri) is worth testing when a model has more expert weights than your GPU can hold. It can keep frequently used weights on the GPU, cache others in system RAM and fetch less-used experts from SSD as needed. Its [memory hierarchy](https://justvugg.github.io/colibri/) depends on the model architecture and available hardware. Disk access can become the bottleneck.

In a reviewed Windows checkout of Colibri, open PowerShell in its top-level folder. Ask the launcher for its estimate on the **machine that will run inference**.

```powershell
.\START-HERE.bat --list
```

Compare supported model IDs before choosing one. The following are examples from the project’s catalog. File sizes describe the download. Allow extra disk space for the runtime, temporary data and any previous copies.

| Colibri ID | Example use | Approximate download |
| --- | --- | ---: |
| `qwen36-35b` | General conversation with Qwen3.6-35B-A3B | 23 GB |
| `qwen3-coder` | Code assistance with Qwen3-Coder-30B-A3B UD-Q4_K_XL | 17.7 GB |
| `qwen3-coder-q3` | A smaller quantization for comparison | 13.8 GB |

These are different checkpoints from the two GGUF examples above. The generic Qwen3-30B-A3B file and the Coder variant are distinct releases. Use the model ID shown by your installed Colibri version.

If the estimate and available storage look reasonable, the next example selects the general chat model and CPU execution. This step can download an engine and weights and start a local service. Check the release and download sources first.

```powershell
.\START-HERE.bat --model qwen36-35b --backend cpu
```

After recording one cold and one warm response, stop the test with **Ctrl+C**. For a compatible Windows graphics driver, compare the same model with Vulkan.

```powershell
.\START-HERE.bat --model qwen36-35b --backend vulkan
```

Keep the prompt and context fixed. Compare wall time, free RAM, dedicated GPU memory and sustained disk reads. The setup estimate is a starting point. When the SSD stays busy and generation slows down, a smaller checkpoint that stays in RAM may be the better fit.

### Other ways to manage limited memory

| Project | What to compare |
| --- | --- |
| [MoE-Infinity](https://github.com/EfficientMoE/MoE-Infinity) | A PyTorch serving path with expert caching and prefetching across GPU, host memory and storage. Confirm backend requirements. |
| [KTransformers](https://github.com/kvcache-ai/ktransformers) | CPU and GPU placement for supported MoE architectures. Check CPU instructions and memory bandwidth. |
| [PowerInfer](https://github.com/Tiiny-AI/PowerInfer) | Research on CPU and GPU cooperation using activation patterns. Check the required model format first. |
| [Unsloth](https://github.com/unslothai/unsloth) | Local inference and fine-tuning workflows. Checkpoint-specific offloading support varies. Budget [training memory](hardware.md#when-to-fine-tune) separately. |

## CPU-only inference

Use a current [llama.cpp CLI](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md) build for your platform. Place the selected GGUF in the current folder and make sure `llama-cli` is on your path. These PowerShell examples read a local file and do not start a network service.

```powershell
$model = '.\Qwen3-14B-Q4_K_M.gguf'
$prompt = 'In two sentences, explain how to distinguish an observation from a conclusion.'
llama-cli --model $model --device none --gpu-layers 0 --no-kv-offload --ctx-size 4096 --single-turn --predict 256 --prompt $prompt
```

`--device none` disables offloading. Zero GPU layers and the explicit KV setting make the intended placement clear. Inspect the startup log for the model and cache buffers. Keep the default loading mode for a first run. Memory mapping lets the OS bring file pages into RAM as needed. Persistent disk reads during generation are a warning that the working set may be too large.

### Try a small GPU split

With a compatible GPU build, change only placement. The following test keeps the KV cache in system memory and asks for up to four layers on the GPU. The right layer count depends on your GPU and model.

```powershell
llama-cli --model $model --gpu-layers 4 --no-kv-offload --ctx-size 4096 --single-turn --predict 256 --prompt $prompt
```

If the GPU has headroom, try eight layers with the same prompt. If memory pressure or latency increases, return to the last stable setting. For the larger MoE file, try keeping expert weights on CPU while letting the GPU handle supported work. Check that `llama-cli --help` lists `--cpu-moe` in your build.

```powershell
$model = '.\Qwen3-30B-A3B-Q4_K_M.gguf'
llama-cli --model $model --cpu-moe --gpu-layers 4 --no-kv-offload --ctx-size 4096 --single-turn --predict 256 --prompt $prompt
```

For the larger model’s CPU baseline, repeat the first command with the new file path before comparing results. A mixed run can be slower than a CPU run on some systems.

## Keep an existing Ollama setup

Ollama can split a model between system and video memory. Start by inspecting `ollama ps` on the inference host. A mixed percentage under **PROCESSOR** means some of the model already resides in system RAM. **100% CPU** means the model is loaded entirely in system memory. These figures describe placement. They do not measure processor utilization. See the [Ollama FAQ](https://docs.ollama.com/faq) and [context guide](https://docs.ollama.com/context-length).

For an NVIDIA workstation, a separate local test server lets you request CPU-only inference without rewriting the desktop app’s settings. First check `ollama list` for the local model tag. If you need the model, `ollama pull qwen3:14b-q4_K_M` downloads about 9.3 GB according to the [Ollama registry](https://registry.ollama.com/library/qwen3/tags). This is a separate artifact from the GGUF above. Use one runtime at a time to avoid loading two copies.

In a **new PowerShell window** on the inference host, use a free loopback port and the same user account as the installed models. Ensure the ordinary server is idle and has no large model loaded. These settings apply to the current process and its children.

```powershell
$env:OLLAMA_HOST = '127.0.0.1:11435'
$env:CUDA_VISIBLE_DEVICES = '-1'
$env:OLLAMA_MAX_LOADED_MODELS = '1'
$env:OLLAMA_NUM_PARALLEL = '1'
$env:OLLAMA_CONTEXT_LENGTH = '4096'
ollama serve
```

The [NVIDIA setting](https://docs.ollama.com/gpu) hides CUDA devices from this server. Other GPU backends can have separate settings. Verify placement after loading. In a **second PowerShell window** on the same host, send a small request using the locally installed tag.

```powershell
$env:OLLAMA_HOST = '127.0.0.1:11435'
$body = @{
    model = 'qwen3:14b-q4_K_M'
    prompt = 'In two sentences, explain how to distinguish an observation from a conclusion.'
    stream = $false
    keep_alive = '2m'
    options = @{ num_ctx = 4096; num_predict = 256 }
} | ConvertTo-Json -Depth 4
$result = Invoke-RestMethod -Uri 'http://127.0.0.1:11435/api/generate' -Method Post -ContentType 'application/json' -Body $body -TimeoutSec 600
$result.response
ollama ps
if ($result.eval_duration -gt 0) {
    [math]::Round($result.eval_count * 1e9 / $result.eval_duration, 2)
}
```

The last value is generated tokens per second. It excludes loading and prompt processing. A thinking model may spend the entire generation budget before producing a final answer. Check the completion reason and repeat with a higher output limit if needed. Keep the context fixed during the comparison. See the [generation timings](https://docs.ollama.com/api/generate) and [running model metadata](https://docs.ollama.com/api/ps).

Stop the test server with **Ctrl+C** and close the two test shells. The usual desktop endpoint keeps its original settings. To compare automatic placement, repeat the test in fresh windows without setting `CUDA_VISIBLE_DEVICES`.

## Decide whether the larger model is worth keeping

Use a short, public prompt and a realistic, sanitized document. Run each twice, once cold and once warm. Record available RAM, peak dedicated GPU memory, time to first useful output, generation rate and answer quality. If the machine starts paging continuously, reduce the model size or free memory. If only long prompts fail, reduce context or concurrency first.

A 4,096-token trial measures a short request. A full agent may need a much larger prompt for its tool definitions, instructions and previous turns. Measure that input before routing it to this configuration. For long documents, try [retrieving only relevant passages](knowledge.md) before increasing the context.
