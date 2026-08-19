# Public Benchmark Protocol

The public showcase will contain measurements only after a clean run against the tagged `v0.1.0-phase1` release.

## Record for every run

- CPU model, physical/logical cores, RAM, OS, storage, power mode
- Model name, exact tag/hash, parameter class, quantization, context, and keep-alive
- Prompt/test-case ID, input/output token counts, retrieval enabled/disabled
- Cold or warm state and number of warm-up runs
- Time to first token, output tokens/second, total latency, peak host RAM
- Concurrent request count, queue wait, cancellation, and errors
- Text, RAG, image, transcription, and TTS measured separately

## Minimum suite

1. Short text response, cold and five warm runs
2. RAG response using a synthetic PDF and a question with a known citation
3. Image question using a synthetic 1024-pixel image
4. 20-second English and Urdu audio transcription
5. 100-word speech generation
6. Two overlapping chats demonstrating serialized queue state

## Publication rule

Report medians plus range or p95, not the best run. State failures and unsupported flows. Do not compare with cloud/GPU systems unless hardware, model, workload, and measurement are comparable.
