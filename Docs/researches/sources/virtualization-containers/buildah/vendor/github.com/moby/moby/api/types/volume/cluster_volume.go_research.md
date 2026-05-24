# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/cluster_volume.go

Source group: `group-027764-4bda3b773ba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/cluster_volume.go`

- **Purpose**: Defines Swarm/CSI-specific volume API models (spec, lifecycle state, topology, capacity, publish info) used for cluster-scoped (`global`) volumes.
- **Important symbols/configuration**:
  - `ClusterVolume` embeds `swarm.Meta`, carries `ID`, desired `Spec`, node-level `PublishStatus`, and plugin-reported `Info`.
  - `ClusterVolumeSpec`: `Group`, `AccessMode`, `AccessibilityRequirements`, `CapacityRange`, `Secrets`, `Availability`.
  - Enums as string aliases: `Availability{active,pause,drain}`, `Scope{single,multi}`, `SharingMode{none,readonly,onewriter,all}`, `PublishState{pending-publish,published,pending-node-unpublish,pending-controller-unpublish}`.
  - Access type modeling: `AccessMode` allows `MountVolume` or `BlockVolume` (documented mutual exclusion, not enforced by type system).
  - Topology modeling: `TopologyRequirement` (`Requisite`/`Preferred`) and `Topology.Segments`.
- **Dependencies**:
  - External: `github.com/moby/moby/api/types/swarm` (`swarm.Meta`).
  - Internal package coupling: referenced by `Volume` and `CreateRequest` in sibling files.
- **Integration role**:
  - Canonical schema for Docker Engine API payloads around Swarm CSI volumes, including scheduling semantics and controller/node publish workflow.
- **Risks / caveats**:
  - Many constraints are doc-only (no runtime validation here): plugin capability checks, mount-vs-block exclusivity, topology invariants.
  - String enums can accept invalid values unless validated upstream.
  - `omitempty` + pointers/slices/maps can blur “unset” vs “empty explicitly set”.
- **Study notes**:
  - Treat this as API contract/types only; behavior is implemented in swarmkit/engine handlers.
  - Read alongside CSI spec semantics if debugging topology/provisioning behavior.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/create_request.go`

- **Purpose**: Request payload model for volume creation (`CreateRequest`).
- **Important symbols/configuration**:
  - Fields: `Name`, `Driver`, `DriverOpts`, `Labels`, optional `ClusterVolumeSpec`.
  - JSON keys are capitalized (`"Name"`, `"DriverOpts"`, etc.), matching Docker API schema conventions.
- **Dependencies**:
  - Uses `ClusterVolumeSpec` from `cluster_volume.go`.
  - Swagger-generated file (`go-swagger`).
- **Integration role**:
  - Input DTO for `POST /volumes/create`-style API paths; bridges local driver volumes and Swarm cluster volumes.
- **Risks / caveats**:
  - Generated file: manual edits will be overwritten.
  - No local validation of incompatible combinations (e.g., cluster spec with unsupported backend) in this type.
- **Study notes**:
  - Validation logic should be searched in API/server layers, not this model.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/disk_usage.go`

- **Purpose**: Response model for volume-related disk usage summary (`DiskUsage`).
- **Important symbols/configuration**:
  - Aggregates: `ActiveCount`, `TotalCount`, `TotalSize`, `Reclaimable`.
  - Includes per-volume list: `Items []Volume`.
- **Dependencies**:
  - Depends on `Volume` type from `volume.go`.
  - Swagger-generated.
- **Integration role**:
  - Used by system data-usage style endpoints (volume section of `df`-like responses).
- **Risks / caveats**:
  - Large `Items` payloads can be expensive for large fleets.
  - `omitempty` can hide zero-values, potentially affecting clients expecting explicit zeros.
- **Study notes**:
  - Correlate with `UsageData` in `Volume` for per-volume size/ref-count interpretation.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/list_response.go`

- **Purpose**: Volume list API response model (`ListResponse`).
- **Important symbols/configuration**:
  - `Volumes []Volume`
  - `Warnings []string`
- **Dependencies**:
  - Depends on `Volume`.
  - Swagger-generated.
- **Integration role**:
  - DTO for volume listing endpoint responses.
- **Risks / caveats**:
  - Fields are not `omitempty`; consumers should expect presence (possibly empty arrays depending on producer).
  - Warning handling is client-responsibility; easy to ignore partial-failure signals.
- **Study notes**:
  - Check call sites for when warnings are populated (driver errors, filtered failures, etc.).

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/prune_report.go`

- **Purpose**: Response model for `POST /volumes/prune`.
- **Important symbols/configuration**:
  - `VolumesDeleted []string`
  - `SpaceReclaimed uint64`
- **Dependencies**:
  - Standalone struct, same `volume` package.
- **Integration role**:
  - Returned after prune operations to report deleted volume names/IDs and reclaimed bytes.
- **Risks / caveats**:
  - No JSON tags shown; relies on Go default JSON field names (`VolumesDeleted`, `SpaceReclaimed`) which must match API expectation.
  - `uint64` may need careful handling in clients/languages with numeric precision limits.
- **Study notes**:
  - Compare with other prune report types for consistency in naming/number types.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/volume/volume.go`

- **Purpose**: Core volume entity model (`Volume`) plus usage submodel (`UsageData`).
- **Important symbols/configuration**:
  - Core identity/location/driver fields: `Name`, `Driver`, `Mountpoint`, `Scope`, `Options`, `Labels`.
  - Optional advanced fields: `ClusterVolume *ClusterVolume`, `Status map[string]any`, `UsageData *UsageData`.
  - `Scope` documented enum: `local|global`.
  - `UsageData`: `RefCount`, `Size`, with `-1` sentinel for unavailable metrics.
- **Dependencies**:
  - Uses `ClusterVolume` from `cluster_volume.go`.
  - Uses `any` (Go 1.18+ alias for `interface{}`) in `Status`.
  - Swagger-generated.
- **Integration role**:
  - Primary shared schema for create/list/inspect/df-style volume API responses.
- **Risks / caveats**:
  - Required-vs-optional semantics are doc-driven; runtime depends on producer correctness.
  - `Status map[string]any` is driver-defined and untyped; client parsing is brittle.
  - Sentinel `-1` values in `UsageData` require explicit client handling (not “real” counts/sizes).
- **Study notes**:
  - This is the anchor type for the package; most other response/request structs compose or reference it.

