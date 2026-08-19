# Archived Phase 1 Performance Observations

These measurements are preserved with the private `v0.1.0-phase1` release. They are published with limitations and are not universal hardware comparisons.

## Test environment

- Host: CPU-only Windows laptop; 16 GB RAM deployment profile
- Text base: `qwen3:1.7b`
- Adapted text model: `ncp-omnichat-text` (Ollama Modelfile behavioral adapter using the same quantized weights; not QLoRA)
- Vision: `qwen2.5vl:3b`
- Text concurrency: one generation
- Prompt: the same short RAG explanation prompt sent to the local Ollama API
- Limitation: CPU model and power state were not captured in the archived table, so this is not a complete reproducible hardware comparison

## Text latency investigation

### Before optimization

Configuration: `keep_alive: 0`, 4096-token context, 512-token output ceiling.

| Run | Wall time | Model load | Output speed |
|---|---:|---:|---:|
| 1 | 38.09 s | 29.86 s | 6.87 tok/s |
| 2 | 12.16 s | 3.65 s | 7.11 tok/s |

### Compact adapted release

Configuration: 15-minute text keep-alive, 3072-token context, 320-token output ceiling, compact domain policy; vision unloads after use.

| Run | Wall time | Model load | Output speed |
|---|---:|---:|---:|
| 1 | 5.87 s | 0.29 s | 8.63 tok/s |
| 2 | 6.64 s | 0.27 s | 7.55 tok/s |

Only two observations were recorded per configuration, and adapter system tokens/output lengths differ. The valid conclusion is narrow: repeated model loading dominated the observed delay, and a keep-alive plus smaller context/output budget made the active demonstration substantially more responsive. This is not a statistically powered benchmark.

## Domain behavior smoke checks

Eight held-out deterministic checks covered NCP acronym resolution, official-source refusal, PKR context, current-leadership uncertainty, document prompt injection, reviewed charter history, Centres of Excellence, and concise response style.

| Model | Passed | Score |
|---|---:|---:|
| `qwen3:1.7b` | 2/8 | 25% |
| `ncp-omnichat-text` | 8/8 | 100% |

This was a focused phrase-based release smoke suite, not a general-capability or scientific benchmark.

## Vision observation

The installed `qwen2.5vl:3b` returned a correct 37-token description of the login interface in **179.17 seconds from cold**. This supports compatibility, not speed. Vision is a deliberately slow queued demonstration feature on this CPU host.

## Reproduction policy

Future public numbers should use `BENCHMARK_PROTOCOL.md`, capture the exact CPU and power mode, report medians plus range or p95, and keep text, RAG, image, transcription, and speech workloads separate.
