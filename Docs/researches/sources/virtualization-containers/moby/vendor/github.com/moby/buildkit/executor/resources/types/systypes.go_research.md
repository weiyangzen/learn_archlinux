# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/types/systypes.go

Source group: `group-033562-35358c02ae79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/types/systypes.go`

**Purpose**
- Defines host/system-level sampling types (CPU, proc, memory, PSI) separate from per-cgroup stats.
- Provides JSON serialization behavior for stable/compact CPU float output.

**Important symbols / configuration**
- `SysCPUStat`: CPU time-share fields (`user`, `system`, `idle`, `iowait`, etc.) as `float64`.
- `SysCPUStat.MarshalJSON()`: rounds every float to 3 decimals via `math.Round(x*1000)/1000`.
- `ProcStat`: process-wide counters (`contextSwitches`, `processCreated`, `processesRunning`).
- `SysMemoryStat`: many memory fields as `*uint64` pointers, allowing partial/missing values.
- `SysSample`: top-level system sample with `Timestamp_`, optional `CPUStat`, `ProcStat`, `MemoryStat`, and optional `cpu/memory/io` pressure.
- `(*SysSample).Timestamp()`: accessor pattern mirroring other sample structs.

**Dependencies**
- Standard lib: `encoding/json`, `math`, `time`.
- Internal type dependency: `Pressure` from sibling `types.go`.

**Integration role**
- Likely emitted by resource recorder code as host context alongside cgroup samples.
- JSON tags and `omitempty` shape API/output contracts for telemetry consumers.

**Risks / caveats**
- 3-decimal rounding can hide tiny CPU changes and may affect high-frequency analyses.
- Pointer-heavy fields require nil-safe consumers; absent values are semantically meaningful.
- Field `Timestamp_` maps to JSON key `timestamp`; code must use accessor or raw field consistently.

**Study notes**
- Alias type `sysCPUStatAlias` avoids recursive `MarshalJSON` calls; common Go custom-marshal pattern.
- `Pressure` reuse suggests a unified PSI model across system and cgroup views.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/types/types.go`

**Purpose**
- Defines the core resource-sampling data model and recorder lifecycle interface for cgroup v2 metrics.
- Encodes CPU, memory, IO, PIDs, network, and PSI structures used in sampling pipelines.

**Important symbols / configuration**
- `Recorder` interface: `Start`, `Close`, `CloseAsync`, `Wait`, `Samples` lifecycle/collection contract.
- `Samples`: batch container with `Samples []*Sample` plus aggregate/system `SysCPUStat`.
- `Sample`: timestamped per-interval cgroup sample (`CPUStat`, `MemoryStat`, `IOStat`, `PIDsStat`, `NetStat`).
- `CPUStat`: usage/throttling counters (`usageNanos`, `nrThrottled`, `throttledNanos`) + `Pressure`.
- `MemoryStat`: broad memory breakdown plus event counters (`low/high/max/oom/oomKill`) + `Pressure`.
- `IOStat`: bytes/IO counts split by read/write/discard + `Pressure`.
- `PIDsStat`: current pid count.
- `Pressure` / `PressureValues`: PSI `some/full` with `avg10/avg60/avg300/total`, all pointer fields.

**Dependencies**
- Standard lib: `context`, `time`.
- No external imports; this file is foundational for adjacent recorder implementations.

**Integration role**
- Acts as schema boundary between collectors (parsing cgroup/psi files) and downstream reporting/export.
- `CloseAsync(func(context.Context) error)` indicates pluggable shutdown callback integration.

**Risks / caveats**
- Extensive pointer usage means missing metrics are possible and expected; nil handling is mandatory.
- Mixed pointer and non-pointer counters in `MemoryStat` can be easy to misinterpret in JSON output.
- `omitempty` may remove zero values for pointer fields unless explicitly set, affecting consumer assumptions.
- Interface does not encode concurrency guarantees; implementers/consumers must coordinate lifecycle ordering.

**Study notes**
- Comments explicitly target cgroup v2 controllers; useful anchor when mapping to kernel files.
- Timestamp accessor pattern (`Timestamp_` + `Timestamp()`) is consistent with `SysSample` and likely shared interfaces.

