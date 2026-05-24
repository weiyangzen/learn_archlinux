## `sources/virtualization-containers/moby/api/docs/v1.36.yaml` (CHUNK 1/2, bytes 0-262144)

### Purpose
Defines Docker Engine API v1.36 as a Swagger 2.0 spec. This file is both:
- Human-facing API documentation source (ReDoc/GitHub-flavored markdown descriptions).
- Machine-facing contract for client/server type generation and API compatibility.

### Important symbols and configuration
- Top-level API contract:
  - `swagger: "2.0"`, `basePath: "/v1.36"`, schemes `http/https`, JSON/text consume/produce.
  - Versioning rules: version-prefixed URLs, unversioned access deprecated.
  - Auth model: `X-Registry-Auth` base64(JSON), optional identity token.
- Documentation structure:
  - Ordered `tags` (`Container`, `Image`, `Network`, `Volume`, `Exec`, `Swarm`, `System`, etc.) controls ReDoc nav.
  - `operationId` naming convention (`NounVerb`).
- Core reusable schemas (`definitions`) in this chunk:
  - Container/runtime: `ContainerConfig`, `HostConfig`, `Resources`, `Mount`, `RestartPolicy`, `HealthConfig`, `NetworkSettings`, `PortMap`, `EndpointSettings`.
  - Image/build: `Image`, `ImageSummary`, `BuildInfo`, `ImageHistoryResponseItem`.
  - Swarm/orchestration: `Node`, `SwarmSpec`, `TaskSpec`, `ServiceSpec`, `ResourceObject`, `GenericResources`.
  - System: `SystemInfo`, `RegistryServiceConfig`, `Runtime`, `SwarmInfo`.
  - Shared patterns: `ErrorResponse`, `IdResponse`, heavy use of `$ref`, `allOf`, `additionalProperties`, `x-nullable`, `x-go-name`.
- Paths covered in this chunk (partial):
  - Container lifecycle + IO/logs/archive/exec/wait/prune.
  - Image lifecycle + build/push/tag/delete/load/export/prune/search/history.
  - System/auth/info/version/ping/events/data-usage.
  - Exec APIs.
  - Volume section begins but is truncated at chunk end.

### Dependencies
- Internal dependency graph is `$ref`-heavy (`#/definitions/...`) with shared models reused across many endpoints.
- External conceptual dependencies:
  - Linux kernel/cgroups/networking semantics.
  - Windows-specific isolation/credential fields.
  - SwarmKit concepts (nodes/services/tasks/secrets/configs).
  - Registry auth/token flow.
- Tooling dependency implied by comments: consumed by ReDoc and code/type generation pipeline.

### Integration role
Acts as the compatibility boundary between Docker CLI/SDK clients and daemon behavior for API v1.36. Changes here affect:
- Generated API docs.
- Request/response validation assumptions.
- Generated client/server structs and backward-compat behavior.

### Risks and inconsistencies observed in this chunk
- Spec drift / deprecated surface:
  - Many deprecated fields remain (e.g., legacy network fields in `NetworkSettings`, deprecated registry config fields).
- Contract ambiguity from “open schema model”:
  - Clients must tolerate unknown fields; strict decoders risk breakage.
- Streaming/hijack complexity:
  - `attach/logs/exec` multiplexed raw-stream framing is error-prone for client implementations.
- Platform-conditional behavior:
  - Linux/Windows-only fields intermixed in shared schemas can lead to invalid assumptions.
- Potential schema quality issues to verify in chunk 2/full file:
  - `buildargs` under `/build` appears typed as `integer` despite description expecting JSON map.
  - `ContainerSummary` is declared as `type: array`; reused as an item in `/system/df` `Containers` may imply array-of-array mismatch.
  - TODO markers indicate unresolved contract certainty (`SecondaryIPAddresses`, etc.).

### Study notes
- Read this spec in three passes:
  1. Top-level rules (`info`, versioning/auth, tags).
  2. Shared `definitions` object graph (`HostConfig`/`ContainerConfig`/`TaskSpec`/`SystemInfo`).
  3. Endpoint families (`Container`, `Image`, `System`, `Exec`) and their shared error/status patterns.
- For implementation work, prioritize wire-format-sensitive endpoints first (`attach`, `logs`, `exec`, archive APIs).
- Validate generated types against daemon behavior for deprecated/open fields to avoid strict-schema bugs.
