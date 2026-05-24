# Research: sources/virtualization-containers/moby/api/types/volume/create_request.go

Source group: `group-032341-966c96f2b73b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/api/types/volume/cluster_volume.go`
- **Purpose**: Defines Swarm/CSI-specific volume API types, including desired spec (`ClusterVolumeSpec`), runtime/global status (`PublishStatus`, `Info`), and scheduling/topology semantics.
- **Important symbols/configuration**:
  - `ClusterVolume` adds Swarm identity (`ID`, embedded `swarm.Meta`) on top of normal volume concepts.
  - `ClusterVolumeSpec` fields drive provisioning/scheduling: `Group`, `AccessMode`, `AccessibilityRequirements`, `CapacityRange`, `Secrets`, `Availability`.
  - Enums/typed strings: `Availability{active,pause,drain}`, `Scope{single,multi}`, `SharingMode{none,readonly,onewriter,all}`, `PublishState` lifecycle values.
  - Access-type exclusivity is documented: exactly one of `MountVolume` or `BlockVolume` should be set.
  - CSI topology model: `TopologyRequirement{Requisite,Preferred}` + `Topology{Segments}`.
- **Dependencies**: Imports `github.com/moby/moby/api/types/swarm` for `swarm.Meta`; otherwise self-contained type definitions referenced by other volume API structs.
- **Integration role**: Backbone for cluster-volume JSON payloads across create/list/inspect paths and Swarm orchestration state reporting.
- **Risks**:
  - Many constraints are comment-level, not type-enforced (e.g., mount-vs-block mutual exclusivity, topology capability compatibility).
  - Invalid enum strings can still arrive over JSON unless validated upstream.
  - `Secrets` references by name/ID can fail at runtime if resolution/permissions are wrong.
- **Study notes**: Treat this as API contract + semantic spec; real validation/enforcement likely lives in Swarmkit/daemon handlers, not in these structs.

### `sources/virtualization-containers/moby/api/types/volume/create_request.go`
- **Purpose**: Swagger-generated request model for volume creation.
- **Important symbols/configuration**:
  - `CreateRequest` fields: `Name`, `Driver`, `DriverOpts`, `Labels`, optional `ClusterVolumeSpec`.
  - JSON field names are capitalized (`"Name"`, `"Driver"`, etc.), matching Engine API schema.
- **Dependencies**: Uses `ClusterVolumeSpec` from `cluster_volume.go`.
- **Integration role**: Input DTO for volume create endpoints; bridges regular local volume creation and cluster-volume provisioning.
- **Risks**:
  - Generated file (`DO NOT EDIT`): manual edits will be overwritten.
  - Optional `ClusterVolumeSpec` can create ambiguous behavior unless caller/handler clearly distinguishes local vs global volume intent.
- **Study notes**: Compare with API docs/handlers to see validation precedence between `Driver*` fields and `ClusterVolumeSpec`.

### `sources/virtualization-containers/moby/api/types/volume/disk_usage.go`
- **Purpose**: Swagger-generated model for system volume usage reporting.
- **Important symbols/configuration**:
  - `DiskUsage` contains aggregate metrics: `ActiveCount`, `TotalCount`, `TotalSize`, `Reclaimable`, plus `Items []Volume`.
- **Dependencies**: Depends on `Volume` type from `volume.go`.
- **Integration role**: Returned by disk-usage style endpoints (e.g., system df paths) to summarize volume footprint.
- **Risks**:
  - Metric semantics depend on daemon-side accounting quality; stale/inexact data is possible.
  - `Items` can be large in big installations, affecting payload size.
- **Study notes**: Track where `Reclaimable` is computed to understand pruning recommendations.

### `sources/virtualization-containers/moby/api/types/volume/list_response.go`
- **Purpose**: Swagger-generated model for volume list endpoint response.
- **Important symbols/configuration**:
  - `ListResponse` includes `Volumes []Volume` and `Warnings []string`.
  - Both fields are non-omitempty, so callers should expect keys even when empty.
- **Dependencies**: Depends on `Volume` from `volume.go`.
- **Integration role**: Standard response envelope for `GET /volumes`.
- **Risks**:
  - Consumers that ignore `Warnings` may miss partial-failure signals.
- **Study notes**: Check daemon list implementation for when warnings are populated vs hard errors.

### `sources/virtualization-containers/moby/api/types/volume/prune_report.go`
- **Purpose**: Response model for `POST /volumes/prune`.
- **Important symbols/configuration**:
  - `PruneReport` fields: `VolumesDeleted []string`, `SpaceReclaimed uint64`.
  - No explicit JSON tags, so Go’s default JSON field names apply.
- **Dependencies**: None beyond package-local use.
- **Integration role**: Minimal prune result contract consumed by API clients/CLI.
- **Risks**:
  - Missing explicit tags means any renaming impacts wire format more directly.
  - `uint64` may require careful client handling in languages with limited integer precision.
- **Study notes**: Contrast with other API structs that use explicit tags; consistency may vary due to hand-written vs generated code.

### `sources/virtualization-containers/moby/api/types/volume/volume.go`
- **Purpose**: Core Swagger-generated `Volume` representation plus usage sub-structure.
- **Important symbols/configuration**:
  - `Volume` mixes local and cluster metadata: `Name`, `Driver`, `Mountpoint`, `Options`, `Labels`, `Scope`, optional `ClusterVolume`, optional `Status`, optional `UsageData`.
  - `Scope` documented enum values: `"local"` or `"global"` (as string, not dedicated type here).
  - `UsageData` has required `RefCount` and `Size`, with `-1` sentinel semantics for unavailable values.
- **Dependencies**: Depends on `ClusterVolume` from `cluster_volume.go`; reused by list and disk-usage models.
- **Integration role**: Canonical volume payload across inspect/list/df workflows in Engine API.
- **Risks**:
  - `Status map[string]any` is driver-defined and loosely typed; client parsing is fragile.
  - `Scope` is plain string in code despite enum docs; invalid values need external validation.
  - `CreatedAt` is string (not `time.Time`), so format correctness depends on producer.
- **Study notes**: This is the central compatibility surface for clients; schema drift here has broad downstream impact.

