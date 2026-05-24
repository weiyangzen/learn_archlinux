# Research: sources/virtualization-containers/runc/types/events.go

Source group: `group-037066-664fd6625ada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/types/events.go`

### Purpose
Defines the JSON-facing data model for `runc events` cgroup/runtime telemetry. This is a stability layer: `Stats` and related structs provide a fixed schema for encode/decode across CPU, memory, pids, blkio, hugetlb, cpuset, Intel RDT, and network interface stats.

### Important symbols / configuration
- `Event`: envelope with `Type`, container `ID`, and polymorphic `Data any`.
- `Stats`: top-level snapshot schema used by event payloads.
- Type aliases:
  - `type PSIData = cgroups.PSIData`
  - `type PSIStats = cgroups.PSIStats`
  These directly re-export upstream PSI shapes.
- Resource structs:
  - CPU: `CpuUsage`, `Throttling`, `Cpu`
  - Memory: `MemoryEntry`, `Memory`
  - I/O: `BlkioEntry`, `Blkio`
  - Limits/placement: `Pids`, `CPUSet`, `Hugetlb`
  - Intel RDT: `L3CacheInfo`, `MemBwInfo`, `IntelRdt`
  - Networking: `NetworkInterface`
- JSON tags are mostly explicit snake/camel keys; notable tag option usage includes `omitzero` (non-`omitempty`).

### Dependencies
- `github.com/opencontainers/cgroups` for PSI types.
- `github.com/opencontainers/runc/libcontainer/intelrdt` for MBM/CMT NUMA stats.

### Integration role
Acts as a contract boundary between low-level collectors (`cgroups`, `intelrdt`, net stats) and external consumers of `runc events` JSON. Other packages can populate this model without exposing internal library structs directly (except explicit aliases/pointers).

### Risks / edge cases
- `Data any` in `Event` weakens type safety; consumers must branch by `Type`.
- `omitzero` tag option is non-standard for Go’s classic `encoding/json`; behavior depends on encoder/runtime support.
- PSI aliases and Intel RDT pointer slices tie wire schema to upstream external type evolution.
- `NetworkInterface` lacks explicit JSON tags; keys default to field names (`Name`, `RxBytes`, etc.), which may differ from snake_case conventions used elsewhere.
- Pointer fields (`*PSIStats`, `*[]...`) encode nullable semantics; clients must handle `null`/missing fields.

### Study notes
- Map expected `Event.Type` values to concrete `Data` payload structs in producer/consumer code.
- Verify which JSON encoder is actually used where this model is serialized; confirm `omitzero` handling.
- Check compatibility guarantees/tests around schema changes, especially for aliased external types and Intel RDT fields.

