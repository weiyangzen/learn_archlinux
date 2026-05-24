# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema1/schema1.go

Source group: `group-028661-cff99494d0a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema1/schema1.go`

**Purpose**
- Windows-only (`//go:build windows`) data schema layer for HCS v1-style JSON payloads in `hcsshim`.
- Defines request/response structs used to create/modify/query containers and processes, plus telemetry/statistics/result models.
- Acts as a compatibility contract between containerd/hcsshim and Windows Host Compute Service (HCS).

**Important symbols / configuration**
- `ProcessConfig`: process launch contract (cmd/user/env/std* pipes/OCI spec for LCOW).
- `ContainerConfig`: main create-container payload; includes compute, storage, network, Hyper-V, LCOW, and lifecycle knobs.
- Storage/mount models: `Layer`, `MappedDir`, `MappedPipe`, `MappedVirtualDisk`, `AssignedDevice`.
- Query/property models: `ComputeSystemQuery`, `PropertyType` constants, `PropertyQuery`, `ContainerProperties`.
- Metrics/introspection: `Statistics`, `MemoryStats`, `ProcessorStats`, `StorageStats`, `NetworkStats`, `ProcessListItem`.
- Utility VM guest connection: `GuestDefinedCapabilities`, `GuestConnectionInfo`.
- Modify-system request envelope: `ResourceModificationRequestResponse` with `RequestType` (`Add`/`Remove`) and `ResourceType` (`Network`).
- Heavy use of `json:",omitempty"` to preserve wire compatibility and allow partial payloads.

**Dependencies**
- Standard library: `encoding/json`, `time`.
- External/internal:
  - `github.com/Microsoft/go-winio/pkg/guid` (`RuntimeID` typing).
  - `github.com/Microsoft/hcsshim/internal/hcs/schema2` as `hcsschema` (reused `Version` in guest schema support).
- No executable logic here; this file is pure type definitions.

**Integration role**
- Vendor-pinned contract used by higher-level container runtime code to serialize requests for HCS and decode responses.
- Bridges Windows containers, Hyper-V containers, and LCOW-specific options in one schema surface.
- Supports operational APIs: create/start process, query properties/stats, and runtime resource modification.

**Risks / sharp edges**
- Wire-format fragility: field names/tags must remain exact for HCS compatibility.
- Version-gated fields noted in comments (e.g., RS4/RS5) can fail or return nil on older Windows builds.
- Mixed schema coupling (`schema1` + reference to `schema2.Version`) may confuse maintainers about version boundaries.
- Many optional fields + `interface{}` (`Data`) reduce compile-time safety; invalid combinations are only caught at runtime by HCS.
- As vendored code, local edits risk divergence from upstream `hcsshim`.

**Study notes**
- Treat this file as authoritative wire schema, not business logic.
- For behavior, trace callers that populate `ContainerConfig`/`ProcessConfig` and handlers of `PropertyQuery` results.
- Pay attention to comments marking LCOW/Hyper-V/Windows-server-container-only fields; they indicate runtime mode branches elsewhere.

