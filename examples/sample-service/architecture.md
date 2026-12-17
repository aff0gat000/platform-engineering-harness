# Architecture

Current state: a user invokes a local Python process which returns JSON through stdout. No remote dependencies or persistence.

```mermaid
flowchart LR
  U[Local user] -->|CLI| P[Python process]
  P -->|JSON stdout| U
```

Decision: standard library only to demonstrate deterministic validation without package installation. Evidence: [service.py](service.py).
