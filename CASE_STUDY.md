# Case Study — Building a Useful Local AI Product on CPU

## Problem

The objective was to build an end-to-end multimodal assistant that could be demonstrated remotely while keeping inference and data on one ordinary laptop. The initial idea of a localhost-only, one-user prototype was expanded into a secure multi-account system with a stable link and explicit CPU queuing.

## Constraints

- CPU-only active host with limited RAM
- No custom-domain budget
- Local models and document data
- Up to five accounts, with private conversation ownership
- Remote supervisor demonstration from another network
- Windows host with Docker/WSL2 services
- Complete documentation and portability between laptops

## Decisions

### Publish the interface, not the infrastructure

The web application remains on localhost. An authenticated outbound tunnel carries HTTPS traffic without router port forwarding. Model, API, database, index, files, Docker, and diagnostic services remain internal.

### Serialize expensive work

Multiple people can remain signed in, but CPU-heavy generation is queued. The interface shows request state, supports cancellation, and prioritizes interactive chat over background media/ingestion. This prevents a low-spec machine from pretending to be a high-concurrency server.

### Prefer responsiveness over model prestige

The design supports model routing and fallbacks, but the deployed choice is constrained by measured latency and memory. A smaller model that answers reliably is more useful in a live demonstration than a larger model that stalls or exhausts memory.

### Treat documents as untrusted

Uploads are bounded and parsed asynchronously. Retrieved content supplies evidence, not instructions. Conversations and attachments use ownership checks; the knowledge base is administrator-controlled; citations make source use visible.

### Design failure states

Model, speech, upload, tunnel, and network failures are normal operational states. The UI surfaces them explicitly rather than leaving buttons inert or returning raw validation objects.

## Product outcome

The result is a coherent local research workspace: secure login, responsive conversation UI, document retrieval, media flows, exports, administration, audit/health views, CPU queueing, and a controlled public demonstration path.

## What I would do next

- Benchmark the tagged release again and publish reproducible measurements
- Add GPU serving only where hardware and concurrency justify it
- Expand retrieval evaluation with a larger approved corpus
- Automate more installation and disaster-recovery checks
- Commission independent security review before broader access

## Skills demonstrated

- Product scoping and requirements refinement
- Next.js/React interface engineering and responsive UX
- FastAPI APIs, authentication, authorization, streaming, and jobs
- Local LLM, vision, speech, TTS, embedding, and RAG integration
- SQLite/vector storage and migration thinking
- Docker/WSL2 and Windows operator workflows
- Secure remote-access architecture
- Testing, debugging, performance tradeoffs, documentation, and release management
