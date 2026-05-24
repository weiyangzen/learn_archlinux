## CHUNK Notes — [sources/virtualization-containers/moby/api/docs/v1.35.yaml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/api/docs/v1.35.yaml) (bytes 0–262144, chunk 1/2)

### Purpose
Defines Docker Engine API v1.35 as a Swagger 2.0 spec used for:
- HTTP API documentation (ReDoc-friendly markdown descriptions)
- Client/server type generation and contract validation
- Versioned API behavior (`basePath: /v1.35`) and shared error/auth conventions

### Important symbols and configuration
- Global API contract:
  - `swagger: "2.0"`, schemes `http|https`, JSON/text consumes/produces
  - Versioning rules: explicit `/vX.Y` prefix preferred; unversioned paths deprecated
  - Open-schema note: clients must tolerate additional response fields
- Documentation structure:
  - `tags` order controls ReDoc navigation (`Container`, `Image`, `Network`, `Swarm`, `System`, etc.)
  - `operationId` convention `NounVerb` drives generated method naming
- Core schema building blocks in this chunk:
  - Runtime/container config: `ContainerConfig`, `HostConfig`, `Resources`, `RestartPolicy`, `HealthConfig`, `Mount*`
  - Networking: `NetworkSettings`, `EndpointSettings`, `PortMap`, `PortBinding`, `IPAM`
  - Image/system/swarm models: `Image`, `ImageSummary`, `SystemInfo`, `SwarmSpec`, `TaskSpec`, `ServiceSpec`, `Node*`
  - Security/auth: `AuthConfig`, registry headers (`X-Registry-Auth`, `X-Registry-Config`)
- Paths covered in this chunk (partial list):
  - Container lifecycle, IO, archive, stats, exec (`/containers/*`, `/exec/*`)
  - Image lifecycle/build/push/pull/load/export/search/prune (`/images/*`, `/build*`, `/commit`)
  - System endpoints (`/auth`, `/info`, `/version`, `/_ping`, `/events`, `/system/df`)
  - Volume listing begins at end of chunk (`/volumes`)

### Dependencies
- Swagger/OpenAPI 2.0 tooling and ReDoc rendering behavior
- Docker daemon runtime semantics (cgroups, namespaces, logging drivers, swarm mode)
- SwarmKit concepts referenced in schema docs (nodes/services/tasks/secrets/configs)
- OCI runtime/containerd concepts in `SystemInfo`/runtime definitions
- Registry auth contract via base64 JSON headers

### Integration role
This file is the API source-of-truth layer between daemon implementation and:
- SDK/client code generation
- API docs publication
- Backward-compatibility/version negotiation expectations for external consumers

### Risks and watchpoints
- Backward-compat pressure: many deprecated-but-present fields (especially network defaults, registry settings).
- Platform bifurcation: Linux/Windows-only fields mixed in shared models can cause client misuse.
- Streaming/hijack complexity (`attach`, `logs`, raw-stream framing) is easy to implement incorrectly.
- Security-sensitive headers (`X-Registry-Auth`) and insecure registry options need careful handling.
- Potential schema inconsistencies to verify:
  - `ProgressDetail.message` typed as integer (likely suspicious)
  - Some examples/field names may drift from actual daemon structs
  - `buildargs` query parameter type shown as integer in this chunk (likely atypical)

### Study notes
- Treat this as contract + documentation, not implementation.
- For research continuity, next chunk should be checked for:
  - Remaining path definitions and any late-added models
  - More deprecations/experimental fields
  - Additional mismatches between examples and formal types.
