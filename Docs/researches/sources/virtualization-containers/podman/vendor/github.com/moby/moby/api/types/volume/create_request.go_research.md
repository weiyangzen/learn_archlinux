# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/create_request.go

Source group: `group-035352-236ae1250fed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/cluster_volume.go`

- **Purpose**: Defines Docker/Moby API data models for Swarm CSI **cluster volumes** (spec, topology, lifecycle, publish state, and plugin-returned info).
- **Important symbols/config**:
  - `ClusterVolume` with Swarm object identity (`ID`, embedded `swarm.Meta`) plus `Spec`, per-node `PublishStatus`, global `Info`.
  - `ClusterVolumeSpec`: `Group`, `AccessMode`, `AccessibilityRequirements`, `CapacityRange`, `Secrets`, `Availability`.
  - Enums/constants: `Availability{active,pause,drain}`, `Scope{single,multi}`, `SharingMode{none,readonly,onewriter,all}`, `PublishState` transitions.
  - Access type split: `TypeMount` vs `TypeBlock` (mutually exclusive by contract, not by type enforcement).
  - CSI-topology structs: `TopologyRequirement` (`Requisite`/`Preferred`) and `Topology{Segments map[string]string}`.
- **Dependencies**:
  - External import: `github.com/moby/moby/api/types/swarm` for embedded `swarm.Meta`.
  - Internal coupling to same package via types consumed by `Volume` and `CreateRequest`.
- **Integration role**:
  - Serves as wire-format/API contract for cluster-volume create/read/update paths and scheduler/plugin coordination fields.
  - Encodes CSI semantics in comments and field shapes for daemon/client interoperability.
- **Risks / sharp edges**:
  - Several invariants are comment-level only (e.g., exactly one of `MountVolume`/`BlockVolume`; plugin capability constraints); invalid states are representable in-memory/JSON.
  - Extensive CSI behavior is documented but not enforced here; enforcement must exist elsewhere.
  - `omitempty` on many fields can blur distinction between unset vs empty/default.
- **Study notes**:
  - For behavior, trace where these structs are validated/translated before CSI RPCs and where `PublishState` transitions are advanced.
  - Check swarmkit/engine code for actual enforcement of topology/capacity/availability rules.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/create_request.go`

- **Purpose**: Swagger-generated request model for volume creation API payloads.
- **Important symbols/config**:
  - `CreateRequest` fields: `Name`, `Driver`, `DriverOpts`, `Labels`, optional `ClusterVolumeSpec`.
  - JSON keys are capitalized (`"Name"`, `"Driver"`, etc.), matching engine API schema.
- **Dependencies**:
  - Depends on `ClusterVolumeSpec` from the same package.
- **Integration role**:
  - Input DTO for create-volume endpoints; supports both classic local-driver volumes and cluster-volume creation extensions.
- **Risks / sharp edges**:
  - Generated file (`DO NOT EDIT`); manual edits will be overwritten.
  - Optional fields allow minimally constrained payloads; server-side validation is required.
- **Study notes**:
  - Verify generated schema origin (swagger spec) if changing API surface.
  - Confirm how conflict/precedence is handled when both driver options and cluster spec are provided.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/disk_usage.go`

- **Purpose**: Swagger-generated model for volume-related disk-usage reporting (e.g., system df style output).
- **Important symbols/config**:
  - `DiskUsage`: `ActiveCount`, `TotalCount`, `TotalSize`, `Reclaimable`, `Items []Volume`.
- **Dependencies**:
  - Uses `Volume` from the same package.
- **Integration role**:
  - Aggregated response DTO for API endpoints exposing storage utilization.
- **Risks / sharp edges**:
  - Semantics of “active” and “reclaimable” are not defined here; interpretation depends on producer logic.
  - Generated file overwrite risk.
- **Study notes**:
  - Inspect endpoint implementation for counting rules and whether numbers include plugin-backed non-local volumes consistently.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/list_response.go`

- **Purpose**: Swagger-generated response model for listing volumes.
- **Important symbols/config**:
  - `ListResponse`: `Volumes []Volume`, `Warnings []string`.
  - `Volumes`/`Warnings` are non-omitempty fields in JSON tags.
- **Dependencies**:
  - Uses `Volume`.
- **Integration role**:
  - Standard list endpoint payload wrapper, including partial-failure diagnostics via `Warnings`.
- **Risks / sharp edges**:
  - Consumers may assume `Warnings` empty/non-nil behavior; producer consistency matters.
  - Generated file overwrite risk.
- **Study notes**:
  - Check API handlers for warning production paths (filter parse errors, backend partial failures, etc.).

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/prune_report.go`

- **Purpose**: Defines response struct for `POST /volumes/prune`.
- **Important symbols/config**:
  - `PruneReport`: `VolumesDeleted []string`, `SpaceReclaimed uint64`.
  - No explicit JSON tags; Go encoder uses field names as keys.
- **Dependencies**:
  - No imports; standalone DTO.
- **Integration role**:
  - Return type for prune operation outcomes.
- **Risks / sharp edges**:
  - Absence of JSON tags can create casing/compat concerns if other models use explicit tags and clients expect uniformity.
  - `uint64` for reclaimed space requires careful client handling in languages with limited integer precision.
- **Study notes**:
  - Validate response key casing against API docs/client expectations in this vendored version.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/volume/volume.go`

- **Purpose**: Core Swagger-generated `Volume` model plus `UsageData`, representing volume objects across API responses.
- **Important symbols/config**:
  - `Volume` fields include identity/path/driver (`Name`, `Mountpoint`, `Driver`, `Scope`), metadata (`Labels`, `Options`, `Status`), usage (`UsageData`), and optional cluster extension (`ClusterVolume`).
  - `Scope` documented enum values: `local` or `global` (string-typed, not compile-time enum).
  - `UsageData` uses sentinel `-1` for unavailable `RefCount`/`Size`.
- **Dependencies**:
  - References `ClusterVolume` and `UsageData` in same package.
  - Uses `map[string]any` (Go 1.18+ alias behavior considerations for downstream toolchains).
- **Integration role**:
  - Central wire model used by list/inspect/df-style volume APIs; bridges local and Swarm cluster volume representations.
- **Risks / sharp edges**:
  - “Required” is documentation/schema-level; Go struct itself doesn’t enforce requiredness.
  - Mixed optional/sentinel-value conventions (`omitempty` vs `-1`) can confuse consumers.
  - Generated file overwrite risk.
- **Study notes**:
  - Check unmarshalling and client SDK behavior for `Status map[string]any` and sentinel `-1` handling.
  - Follow where `ClusterVolume` is populated to understand local-vs-global response differences.

