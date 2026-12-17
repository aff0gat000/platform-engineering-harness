# Network and security

The process executes under the local user identity and reads no credentials. No network listener or connection is implemented; the network matrix has no entries. The trust boundary is the local process and its caller.

```mermaid
flowchart LR
  subgraph Local[Local execution boundary]
    U[User] --> P[Status process]
  end
```

Threat: modified local source could execute unintended code; review the source before execution. No production access, secrets or external data. Evidence: [service.py](service.py).
