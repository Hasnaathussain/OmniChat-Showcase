# Architecture and Trust Boundaries

```mermaid
flowchart TB
  subgraph Public[Public network]
    P[Supervisor or second laptop]
  end
  subgraph Edge[Outbound secure access]
    T[Tunnel HTTPS endpoint]
  end
  subgraph Host[Active Windows host]
    W[Next.js on 127.0.0.1]
    A[FastAPI on private container network]
    Q[Single-generation CPU queue]
    O[Ollama on host]
    DB[(SQLite)]
    VX[(Local vector index)]
    FS[Uploads exports logs]
  end
  P -->|HTTPS| T --> W
  W --> A
  A --> Q --> O
  A --> DB
  A --> VX
  A --> FS
```

## Exposed surface

Only the authenticated Next.js application is reachable through the tunnel. FastAPI, Ollama, SQLite, the vector index, files, Docker, metrics, debug endpoints, and operator commands are not public routes.

## Data flow

1. The browser authenticates using a secure server-side session.
2. The frontend calls the backend through the controlled application path.
3. Authorization checks user ownership or administrator role.
4. Chat work enters a visible queue; one heavy generation runs at a time.
5. Retrieval returns source metadata and citations before/alongside generation.
6. Exports and historical attachments require authenticated ownership checks.

## Deployment limits

This is a single-active-host deployment. Availability depends on the host, internet connection, application, model service, and tunnel. Host switching is a controlled backup/restore process, not active-active failover.
