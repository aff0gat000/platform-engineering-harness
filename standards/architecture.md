# Architecture standard

Begin with business and technical goals, constraints and measurable quality attributes. Evaluate alternatives including no change. Record significant choices in ADRs, with consequences and conditions for revisiting them.

Use focused diagrams: system context, logical/container view, deployment topology, data/control flow, network and trust boundaries. Component and sequence views are optional when they answer real questions. Each diagram identifies scope, environment, direction, protocol where relevant, external dependencies, boundary types, legend and current/target status. Use text tables alongside diagrams for accessibility and exact requirements.

Describe failure domains, storage, scalability, recovery, dependencies and cost drivers. Keep a shared logical architecture with environment-specific deployment views. Do not infer runtime reachability from a service declaration alone. Link architecture claims to evidence and note uncertainty.
