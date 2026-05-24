# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/cluster_volume.go

Source group: `group-037355-7302c0605a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/cluster_volume.go`

- **Purpose**: Defines the Swarm/CSI-specific volume API model: desired spec, runtime publish state, topology/capacity constraints, and plugin-facing metadata.
- **Important symbols/configuration**:
  - `ClusterVolume` (Swarm object wrapper): `ID`, embedded `swarm.Meta`, `Spec`, `PublishStatus`, `Info`.
  - `ClusterVolumeSpec`: `Group`, `AccessMode`, `AccessibilityRequirements`, `CapacityRange`, `Secrets`, `Availability`.
  - Enums:
    - `Availability`: `active|pause|drain`
    - `Scope`: `single|multi`
    - `SharingMode`: `none|readonly|onewriter|all`
    - `PublishState`: pending/published/unpublish transition states.
  - Access type split: `TypeMount` vs `TypeBlock` (mutually exclusive by contract, not type-enforced).
  - Topology model: `TopologyRequirement` (`Requisite`, `Preferred`) and `Topology.Segments`.
- **Dependencies**:
  - Imports `github.com/moby/moby/api/types/swarm` for embedded metadata.
  - Used by other volume API structs (notably `Volume.ClusterVolume`, `CreateRequest.ClusterVolumeSpec`).
- **Integration role**:
  - Core schema for Docker Engine API handling cluster/global volumes in Swarm with CSI semantics.
  - Bridges user intent (create spec) and control-plane/runtime status (publish info, plugin-returned info).
- **Risks**:
  - Many CSI rules are documented but not validated here; callers/server-side validation must enforce.
  - Pointer-heavy optional fields can produce ambiguous “unset vs empty” behavior.
  - `MountVolume` and `BlockVolume` exclusivity is comment-level contract only.
  - `Topology.Segments` key rules are documented but not enforced in this type.
- **Study notes**:
  - Compare with swarmkit/engine validation paths to see where invariants are actually enforced.
  - Track lifecycle transitions via `PublishState` to understand scheduling/unpublish workflows.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/create_request.go`

- **Purpose**: Swagger-generated request payload model for volume creation.
- **Important symbols/configuration**:
  - `CreateRequest` fields: `Name`, `Driver`, `DriverOpts`, `Labels`, optional `ClusterVolumeSpec`.
  - JSON uses capitalized keys (`"Name"`, `"Driver"`, `"ClusterVolumeSpec"`), matching Engine API schema.
- **Dependencies**:
  - References `ClusterVolumeSpec` from same package.
- **Integration role**:
  - Input DTO for `POST /volumes/create`-style flows; supports local driver options and cluster volume creation in one shape.
- **Risks**:
  - Generated file: manual edits will be overwritten.
  - Minimal type-level constraints; requiredness/compatibility likely enforced outside this struct.
- **Study notes**:
  - Check API version compatibility around `ClusterVolumeSpec` presence and server behavior when unsupported.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/disk_usage.go`

- **Purpose**: Swagger-generated model for volume-related system disk usage summary.
- **Important symbols/configuration**:
  - `DiskUsage`: `ActiveCount`, `Items []Volume`, `Reclaimable`, `TotalCount`, `TotalSize`.
- **Dependencies**:
  - Depends on `Volume` model in same package.
- **Integration role**:
  - Response shape used by system data-usage reporting (`/system/df` volume section).
- **Risks**:
  - Counts/sizes are plain `int64`; semantics for unavailable values are endpoint-dependent, not encoded here.
- **Study notes**:
  - Cross-check with `Volume.UsageData` conventions (`-1` sentinel) when interpreting totals and item details.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/list_response.go`

- **Purpose**: Swagger-generated response DTO for listing volumes.
- **Important symbols/configuration**:
  - `ListResponse`: `Volumes []Volume`, `Warnings []string`.
- **Dependencies**:
  - Uses `Volume` type.
- **Integration role**:
  - Canonical output shape for volume list endpoints.
- **Risks**:
  - `Warnings` is free-form strings; callers should not rely on strict message format.
- **Study notes**:
  - Verify nil vs empty slice handling in JSON clients if strict decoding/UX depends on it.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/prune_report.go`

- **Purpose**: Defines prune operation result for `POST /volumes/prune`.
- **Important symbols/configuration**:
  - `PruneReport`: `VolumesDeleted []string`, `SpaceReclaimed uint64`.
- **Dependencies**:
  - Standalone within `volume` package.
- **Integration role**:
  - Lightweight operational response model for cleanup workflows and reporting reclaimed disk.
- **Risks**:
  - No JSON tags in this file; serialization relies on Go default field-name behavior (likely intentional but worth confirming against API expectations/versioning).
- **Study notes**:
  - Compare with generated models to ensure naming/casing aligns with engine API responses consumed by this vendored client path.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/volume/volume.go`

- **Purpose**: Main Swagger-generated volume entity model plus usage sub-entity.
- **Important symbols/configuration**:
  - `Volume` core fields: `Name`, `Driver`, `Mountpoint`, `Options`, `Labels`, `Scope`, `CreatedAt`.
  - Optional extensions: `ClusterVolume` (global/Swarm CSI details), `Status` (driver-specific map), `UsageData`.
  - `Scope` documented enum: `local|global` (stored as plain `string`).
  - `UsageData`: `RefCount`, `Size` with `-1` sentinel for unavailable values.
- **Dependencies**:
  - Depends on `ClusterVolume` and `UsageData`; used by list/df responses and disk usage models.
- **Integration role**:
  - Central interchange type for most volume APIs; unifies local and cluster volume representations.
- **Risks**:
  - Required fields are documentation-level in generated code; not compile-time enforced.
  - `Status map[string]any` is schema-flexible and driver-specific, so consumers must handle unknown shapes.
  - `CreatedAt` is `string` (not typed timestamp), leaving parsing/validation to consumers.
- **Study notes**:
  - Trace where `Scope` and `ClusterVolume` are jointly set to understand local/global behavior across endpoints.
  - Audit client code for sentinel-aware handling of `UsageData` to avoid misreporting unavailable metrics.

