# Coordinated Publication Copy

## LinkedIn launch

I built **OmniChat**, a private, CPU-first multimodal RAG assistant designed around a constraint many AI demos avoid: it had to run end to end on an ordinary laptop, retain its models and data locally, and still be demonstrable remotely.

The project combines a responsive Next.js workspace, FastAPI services, authenticated multi-user conversations, local LLM and vision routing, document retrieval with citations, speech/media flows, exports, administration, and a visible queue that serializes expensive inference on limited hardware.

One of the most useful lessons was that model size is not the product. Reliable failure states, evidence provenance, ownership checks, secure remote access, CPU-aware queuing, backups, and operator documentation determine whether a local AI demo actually works.

I’m publishing a sanitized engineering case study—not operational source or data. It includes the architecture, security boundary, limitations, demo, testing approach, and lessons learned.

Positioning: **A private, CPU-first multimodal RAG assistant engineered end to end under strict compute, cost, privacy, and deployment constraints.**

Suggested tags: `#AIEngineering #RAG #LocalAI #FastAPI #NextJS #LLM #CyberSecurity #ProductEngineering #PakistanTech`

## X thread

1/ I built OmniChat: a private, CPU-first multimodal RAG assistant that runs end to end on an ordinary laptop and can be demonstrated remotely.

2/ Constraint: local models + local documents + multiple accounts + no exposed model/database ports + limited RAM/CPU.

3/ The key architecture choice: multiple users can be signed in, but heavy inference is serialized through a visible queue. Honest capacity beats a demo that crashes.

4/ It includes authenticated chat, citations, document ingestion, images, voice/media flows, exports, admin controls, and responsive UX.

5/ Only the web UI is published through an outbound tunnel. Ollama, FastAPI, SQLite, vector data, files, Docker, and diagnostics stay internal.

6/ Biggest lesson: model size is not product quality. Retrieval evidence, authorization, failure states, operations, and latency matter just as much.

7/ I’m sharing a sanitized case study and demo—no operational data, secrets, model weights, private documents, or permanent credentials.

## YouTube description

OmniChat is a private, CPU-first multimodal RAG assistant built for a low-spec local Windows host. This short demonstration covers secure login, local chat, document citations, multimodal interaction, CPU request queuing, and the public-access security boundary. The operational repository and data remain private. All displayed accounts, conversations, and documents are synthetic.

## Portfolio summary

Designed and delivered a secure CPU-first multimodal RAG assistant using Next.js, FastAPI, local model serving, authenticated multi-user isolation, streaming, document citations, media pipelines, exports, administration, Docker/WSL2 operations, and outbound-tunnel access. Introduced serialized inference and explicit service states to make a complete AI product dependable on limited hardware.

## CV bullets

- Engineered a private CPU-first multimodal RAG assistant with Next.js, FastAPI, local LLM/vision/speech services, streaming, citations, and responsive multi-user UX.
- Designed account isolation, administrator controls, secure sessions/TOTP, upload defenses, audit/health surfaces, and an outbound-tunnel boundary that kept internal AI/data services private.
- Built CPU-aware serialized inference, queue/cancellation states, deployment and recovery workflows, and evidence-driven documentation/testing for a reliable low-cost demonstration.
