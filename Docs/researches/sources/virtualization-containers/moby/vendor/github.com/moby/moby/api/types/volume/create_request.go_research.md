# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/create_request.go

Source group: `group-033745-8004a803036c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/cluster_volume.go`

- **Purpose**: Defines Docker Engine API data models for Swarm CSI-backed **cluster volumes** (spec, status, topology, capacity, secrets, publish lifecycle).
- **Important symbols/config**:
  - `ClusterVolume` (Swarm object identity + `swarm.Meta`, `Spec`, `PublishStatus`, `Info`)
  - `ClusterVolumeSpec` (`Group`, `AccessMode`, `AccessibilityRequirements`, `CapacityRange`, `Secrets`, `Availability`)
  - Enums: `Availability{active,pause,drain}`, `Scope{single,multi}`, `SharingMode{none,readonly,onewriter,all}`, `PublishState` lifecycle constants
  - Type selectors: `AccessMode.MountVolume` vs `AccessMode.BlockVolume` (mutually exclusive by contract)
  - CSI topology/capacity types: `TopologyRequirement`, `Topology`, `CapacityRange`
- **Dependencies**: Directly imports `github.com/moby/moby/api/types/swarm` for embedded `swarm.Meta`; otherwise pure package-local types.
- **Integration role**: Core schema for cluster-volume CRUD/list/inspect payloads and Swarm/CSI orchestration state exchange across daemon/API clients.
- **Risks**:
  - Many invariants are **documented but not enforced in struct types** (e.g., exactly one of block/mount, plugin capability constraints).
  - String-typed enums can receive invalid values unless validated upstream.
  - `Topology.Segments` key rules are spec-level only; malformed keys may pass compile-time and require runtime validation.
- **Study notes**:
  - Track where daemon validates these contracts before CSI calls.
  - Follow transitions for `PublishState` to understand reconcile/unpublish behavior.
  - Distinguish Swarm volume `ID` vs CSI plugin `Info.VolumeID`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/create_request.go`

- **Purpose**: Swagger-generated request model for volume creation API.
- **Important symbols/config**:
  - `CreateRequest` fields: `Name`, `Driver`, `DriverOpts`, `Labels`, optional `ClusterVolumeSpec`.
  - JSON field names are capitalized (`"Name"`, `"Driver"`, etc.), matching Engine API schema.
- **Dependencies**: Uses `ClusterVolumeSpec` from same package.
- **Integration role**: Input contract for API clients calling volume create; bridges local-driver and Swarm cluster-volume creation paths.
- **Risks**:
  - Generated file (`DO NOT EDIT`): manual changes will be overwritten.
  - Optional fields may create ambiguous behavior unless server-side defaults/validation are well understood.
- **Study notes**:
  - Verify create endpoint behavior when both classic driver fields and `ClusterVolumeSpec` are set.
  - Check normalization/defaulting of empty `Name` and `Driver`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/disk_usage.go`

- **Purpose**: Swagger-generated model for volume disk-usage reporting.
- **Important symbols/config**:
  - `DiskUsage`: `ActiveCount`, `TotalCount`, `TotalSize`, `Reclaimable`, `Items []Volume`.
- **Dependencies**: Depends on `Volume` type in same package.
- **Integration role**: Returned by system usage endpoints (`/system/df`-style flows) for volume accounting.
- **Risks**:
  - Count/size metrics can drift from realtime state under concurrent volume changes.
  - Inclusion of full `Items` can be heavy for large fleets.
- **Study notes**:
  - Confirm which code path computes `Reclaimable` and meaning of “active”.
  - Compare semantics with `Volume.UsageData` (`-1` sentinel behaviors).

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/list_response.go`

- **Purpose**: Swagger-generated response model for volume list API.
- **Important symbols/config**:
  - `ListResponse` with required-style fields `Volumes []Volume`, `Warnings []string`.
- **Dependencies**: Uses `Volume`.
- **Integration role**: Standard wire format for `GET /volumes`-style responses.
- **Risks**:
  - `Warnings` is free-form text; clients must not rely on stable machine-parseable content.
- **Study notes**:
  - Check whether nil vs empty slices are normalized in API responses for compatibility.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/prune_report.go`

- **Purpose**: Defines response payload for `POST /volumes/prune`.
- **Important symbols/config**:
  - `PruneReport`: `VolumesDeleted []string`, `SpaceReclaimed uint64`.
- **Dependencies**: None beyond package basics.
- **Integration role**: Minimal cleanup result contract used by CLI/API consumers after prune operations.
- **Risks**:
  - No per-volume error details; partial failures may only surface indirectly.
  - `uint64` reclaimed space may need careful handling in clients expecting signed ints.
- **Study notes**:
  - Trace prune implementation for filtering logic and what qualifies as deletable.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/volume/volume.go`

- **Purpose**: Primary Swagger-generated volume object model plus `UsageData`.
- **Important symbols/config**:
  - `Volume` fields include classic metadata (`Name`, `Driver`, `Mountpoint`, `Options`, `Labels`, `Scope`) and extensions:
    - `ClusterVolume *ClusterVolume` for global/Swarm-backed volumes
    - `Status map[string]any` driver-defined opaque details
    - `UsageData *UsageData` for df endpoints
  - `Scope` documented enum values: `"local"` or `"global"`.
  - `UsageData`: `RefCount`, `Size` with `-1` sentinel meaning unavailable.
- **Dependencies**: Depends on `ClusterVolume` and package types; uses Go `any` for untyped status payload.
- **Integration role**: Canonical volume representation across list/inspect/usage APIs; unifies local and cluster volume surfaces.
- **Risks**:
  - `Status map[string]any` is schema-loose and driver-specific; brittle for strict clients.
  - Required fields in swagger comments are not compile-time enforced in Go struct.
  - `Scope` is plain string, so invalid values can appear without validation.
- **Study notes**:
  - Inspect serialization behavior for omitted optional fields to understand API compatibility guarantees.
  - Follow where `UsageData` is attached (only specific endpoints).

