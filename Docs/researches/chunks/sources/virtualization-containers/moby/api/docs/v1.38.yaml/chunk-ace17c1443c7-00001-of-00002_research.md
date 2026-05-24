## `sources/virtualization-containers/moby/api/docs/v1.38.yaml` (chunk 1/2) — Research Notes

### Purpose
Defines Docker Engine API v1.38 as a Swagger 2.0 contract used to generate docs and client/server types.  
This chunk covers:
- Global API metadata (`basePath: /v1.38`, content types, versioning/auth guidance).
- Core schema `definitions` for container/image/network/swarm/system payloads.
- A large `paths` segment, mainly Container/Image/System/Exec endpoints.

### Important Symbols / Configuration
- Top-level contract controls: `swagger: "2.0"`, `schemes`, `consumes/produces`, `tags` menu taxonomy.
- Compatibility model: open schema semantics (clients must ignore unknown response fields).
- Auth mechanism: `X-Registry-Auth` and `/auth` identity token flow.
- Key reusable models:
  - Runtime objects: `ContainerConfig`, `HostConfig`, `Resources`, `NetworkSettings`, `Mount`, `RestartPolicy`.
  - Data-plane objects: `Image`, `ImageSummary`, `Volume`, `Network`, `EndpointSettings`.
  - Swarm control-plane objects: `ObjectVersion`, `Node*`, `Task*`, `Service*`, `Swarm*`.
  - System diagnostics: `SystemInfo`, `PluginsInfo`, `RegistryServiceConfig`, `Runtime`, `Commit`.
- Endpoint conventions:
  - Rich query filter maps encoded as JSON strings (`filters` across list/prune/events APIs).
  - Streaming/hijack behaviors (`/containers/{id}/attach`, `/containers/{id}/logs`, `/events`, `/containers/{id}/stats`).
  - Mixed response styles (JSON objects, raw streams, tarball/binary responses, status-only responses like `204`).

### Dependencies and External Coupling
- Strong coupling to Docker daemon internals and runtime stack:
  - Linux kernel/cgroups/namespace semantics.
  - OCI runtime + `containerd` integration.
  - Swarm/raft concepts from swarmkit.
- Documentation links and behavior references point to Docker docs, kernel docs, RFCs, Go runtime conventions.
- Codegen-specific vendor extensions (`x-go-name`, `x-nullable`, `x-displayName`) imply Go/client generation pipelines depend on this schema fidelity.

### Integration Role
This file is the API contract boundary between:
- Docker CLI / SDK clients and Engine daemon.
- Documentation systems (ReDoc) and generated typed interfaces.
- Orchestration and plugin ecosystems (swarm, plugins, registry auth, build backends including BuildKit selector via `version=2`).

### Risks / Gotchas
- Backward-compat pressure: deprecated fields still present (e.g., legacy network fields, auth fields) can confuse implementers.
- Streaming/hijack endpoints require special transport handling (HTTP upgrade/raw multiplex framing).
- Schema permissiveness (`additionalProperties`, open model) means strict client decoders can break on newer daemons.
- Platform-specific semantics (Linux vs Windows fields and precedence rules) can cause invalid cross-platform assumptions.
- Security-sensitive knobs are exposed (`Privileged`, insecure registries, auth headers, plugin permissions) and easy to misuse.

### Study Notes
- Read this file as a protocol spec, not just docs; many behavior constraints live in descriptions.
- Track object reuse via `$ref` chains first (`ContainerConfig` ↔ `HostConfig` ↔ `Resources`) to understand mutation/update surfaces.
- For client implementation, prioritize:
  - robust unknown-field tolerance,
  - filter-map encoding correctness,
  - stream protocol handling for attach/logs/exec.
- This chunk ends mid-definition at `/exec/{id}/start`; remaining behavior is in chunk 2.
