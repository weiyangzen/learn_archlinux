# Research: sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/api/openapi.yaml

Source group: `group-033909-b7791bf50f04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/api/api.go`

- **Purpose**
  - Defines Go-side API contract types for RootlessKit’s REST endpoints, especially `GET /info`.
  - Exposes API semantic version constant: `Version = "1.1.1"` (API schema version, not daemon build version).

- **Important symbols / configuration**
  - `Info`: top-level response model for `/info` with `APIVersion`, implementation `Version`, `StateDir`, `ChildPID`, optional `NetworkDriver`, optional `PortDriver`.
  - `NetworkDriverInfo`: `Driver`, `DNS []net.IP`, `ChildIP net.IP`, `DynamicChildIP bool`.
  - `PortDriverInfo`: `Driver`, supported `Protos []string`, `DisallowLoopbackChildIP bool`.
  - JSON tags use `omitempty` on optional/nil/zero fields; comments mark fields introduced in API `v1.1.1`.

- **Dependencies**
  - Only standard library `net` (`net.IP`), no direct runtime logic here.
  - Struct layout is coupled to OpenAPI schema and JSON marshaling behavior.

- **Integration role**
  - Acts as the typed boundary between RootlessKit internals and HTTP API payloads.
  - Likely consumed by both server handlers and client code in the vendored Moby tree for introspection and port/network capability reporting.

- **Risks / edge cases**
  - API-version drift risk if `Version` constant or struct fields diverge from `openapi.yaml`.
  - `omitempty` on booleans (`DynamicChildIP`, `DisallowLoopbackChildIP`) can hide explicit `false`, which may matter for clients expecting presence vs default.
  - `net.IP` marshals as string in JSON, but nil/empty semantics can be subtle for consumers.

- **Study notes**
  - Distinguish clearly: `Info.APIVersion` (protocol) vs `Info.Version` (implementation build).
  - Field introduction comments are useful when reasoning about backward compatibility in mixed-version deployments.

---

### `sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/api/openapi.yaml`

- **Purpose**
  - Canonical OpenAPI 3.0.3 specification for RootlessKit API (`info.version: 1.1.1`), including `/info`, `/ports` (GET/POST), and `/ports/{id}` (DELETE).

- **Important symbols / configuration**
  - Server URL is nominal (`http://rootlesskit/v1`); description says host is ignored (UNIX socket usage pattern).
  - `Proto` enum includes `tcp|udp|sctp` with `4/6` variants (introduced in API 1.1.0).
  - Port mapping schemas: `PortSpec`, `PortStatus`, `PortStatuses`.
  - Introspection schemas: `Info`, `NetworkDriverInfo`, `PortDriverInfo`.
  - Validation constraints: port ranges `1..65535`; path `id` is `int64`.

- **Dependencies**
  - Spec-driven dependency for generated clients/validation and for keeping Go structs in `api.go` aligned.
  - Comment references external validation workflow (`editor.swagger.io`).

- **Integration role**
  - Defines externally visible contract for rootless networking/port-forward management.
  - Governs compatibility between daemon implementations and API clients in container/runtime integrations.

- **Risks / inconsistencies**
  - **Schema mismatch likely present:** `PortDriverInfo.required` lists `supportedProtos`, but property defined is `protos`. This can break strict OpenAPI validation/client generation.
  - Compatibility risk if comments about versioned behavior are not mirrored in implementation responses.
  - `/ports` response/error shapes are minimally specified (mostly success cases), which may leave client error handling underdefined.

- **Study notes**
  - Treat this file as source of truth for wire format; verify every field against `api.go` when updating.
  - The `/info` endpoint is explicitly marked as API `>=1.1.0`; newer fields (`childIP`, loopback constraints) need version-aware client handling.

