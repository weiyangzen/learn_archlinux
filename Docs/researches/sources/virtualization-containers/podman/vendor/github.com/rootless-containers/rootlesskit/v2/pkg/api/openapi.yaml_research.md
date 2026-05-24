# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/api/openapi.yaml

Source group: `group-035455-065303fa1ec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/api/api.go`

**Purpose**
- Defines core Go API contract types for RootlessKit’s REST surface, especially `GET /info`.
- Exposes protocol/version constant `Version = "1.1.1"` for API compatibility signaling (not implementation build version).

**Important symbols / configuration**
- `Version`: REST API schema version.
- `Info`: top-level info payload with:
  - `APIVersion`, `Version` (implementation version), `StateDir`, `ChildPID`
  - Optional `NetworkDriver` and `PortDriver`.
- `NetworkDriverInfo`:
  - `Driver`, `DNS []net.IP`, `ChildIP net.IP`, `DynamicChildIP bool`
  - `ChildIP` and `DynamicChildIP` marked as added since API v1.1.1.
- `PortDriverInfo`:
  - `Driver`, `Protos []string`, `DisallowLoopbackChildIP bool` (since API v1.1.1).

**Dependencies**
- Only direct import is Go stdlib `net` for IP representations.
- JSON wire behavior depends on struct tags and `omitempty`.

**Integration role**
- Serves as the typed bridge between daemon internals and JSON responses consumed by clients (including vendored Podman-side integrations).
- Must stay in lockstep with OpenAPI schema to avoid client/server drift.

**Risks**
- Schema drift risk with `openapi.yaml` (field naming/required mismatch can break generated clients).
- `net.IP` JSON shape is string-like but can vary with nil/empty; `omitempty` can hide absent vs unknown semantics.
- Version comments imply additive fields; older clients may ignore but stricter validation clients may fail if schema mismatch exists.

**Study notes**
- Track API evolution via “since API v1.1.1” comments.
- Verify `Info` optional sub-objects handling in consumers (nil-safe checks).
- Compare struct field names/tags against OpenAPI on every version bump.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/api/openapi.yaml`

**Purpose**
- OpenAPI 3.0.3 specification for RootlessKit REST API, including `/info` and `/ports` CRUD-like operations.
- Acts as source-of-truth contract for validation, tooling, and client generation.

**Important symbols / configuration**
- API metadata:
  - `info.version: 1.1.1`
  - server URL `http://rootlesskit/v1` (host ignored for local UNIX socket use).
- Paths:
  - `GET /info` → `Info`
  - `GET /ports` → `PortStatuses`
  - `POST /ports` with `PortSpec` → `201 PortStatus`
  - `DELETE /ports/{id}`.
- Core schemas:
  - `Proto` enum includes `tcp/udp/sctp` with `4/6` suffix variants (introduced in API 1.1.0).
  - `PortSpec` constraints: port range `1..65535`.
  - `Info`, `NetworkDriverInfo`, `PortDriverInfo` include driver/runtime metadata and optional network details.

**Dependencies**
- OpenAPI tooling ecosystem (Swagger Editor validation explicitly referenced in comment).
- Implicit dependency on implementation structs in `api.go` for parity.

**Integration role**
- Contract used by API producers/consumers; likely basis for compatibility checks and client behavior in container networking/port-forward flows.
- Documents backward-compatible additive changes (`/info` and newer fields since 1.1.x).

**Risks**
- Notable inconsistency: `PortDriverInfo.required` includes `supportedProtos`, but schema property is named `protos` (likely typo/contract bug).
- `NetworkDriverInfo.childIP` description says v4; implementation type allows generic IP (v4/v6), potential semantic ambiguity.
- Server path version (`/v1`) may be perceived as coarse-grained versus semantic `1.1.1`, requiring clear compatibility policy.

**Study notes**
- Validate generated schema and implementation parity around:
  - `PortDriverInfo.required` vs property names.
  - Optionality of newly added fields (`childIP`, `dynamicChildIP`, `disallowLoopbackChildIP`).
- For clients, prefer tolerant parsing and capability detection over strict assumptions on optional fields.

