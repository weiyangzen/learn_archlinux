# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/stats/stats.proto

Source group: `group-028651-103c32cbd978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/stats/doc.go`

- **Purpose:** Keeps `github.com/containerd/cgroups/v3/cgroup1/stats` in the module graph via blank import so `metrics.proto` is vendored/available for protobuf generation and builds.
- **Important symbols/config:** Single `_` import with explicit comment documenting vendoring behavior.
- **Dependencies:** `github.com/containerd/cgroups/v3/cgroup1/stats` (import side effect only).
- **Integration role:** Build-time dependency anchor for the `linux` field type in `stats.proto` (`io.containerd.cgroups.v1.Metrics`).
- **Risks:** Easy to delete as “unused” during cleanup; doing so can break vendoring/proto toolchain consistency.
- **Study notes:** This is a common Go vendoring workaround for proto-only dependencies that otherwise look unused to Go compilation.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/stats/stats.pb.go`

- **Purpose:** Generated Go bindings for `stats.proto`; defines runtime message types, getters, oneof wrappers, descriptors, and protobuf reflection metadata.
- **Important symbols/config:**
  - `Statistics` with oneof `container` (`windows` or `linux`) and optional `vm`.
  - Windows stats types: `WindowsContainerStatistics`, `...ProcessorStatistics`, `...MemoryStatistics`, `...StorageStatistics`.
  - VM stats types: `VirtualMachineStatistics`, `...ProcessorStatistics`, `...MemoryStatistics`, `VirtualMachineMemory`.
  - Oneof wrappers: `Statistics_Windows`, `Statistics_Linux`.
  - Descriptor/bootstrap globals: `File_..._stats_proto`, raw descriptor gzip path, `TypeBuilder`.
- **Dependencies:**
  - `github.com/containerd/cgroups/v3/cgroup1/stats` (`stats.Metrics` for Linux container stats).
  - `google.golang.org/protobuf/*` runtime/reflect/protoimpl.
  - `google.golang.org/protobuf/types/known/timestamppb`.
- **Integration role:** Canonical wire/data contract in Go for runhcs shim stats exchange and serialization/deserialization.
- **Risks:**
  - Generated file: manual edits are lost on regeneration.
  - `oneof` semantics: only one of `windows`/`linux` should be set; consumers must check wrapper type.
  - Unit/meaning pitfalls (`*_ns`, byte counters, normalized counts) can cause misinterpretation in downstream metrics.
  - Schema drift risk if `stats.proto` changes without coordinated regeneration across vendored consumers.
- **Study notes:** Inspect `file_..._depIdxs` and `goTypes` to quickly map cross-message links and external proto type bindings.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/stats/stats.proto`

- **Purpose:** Source protobuf schema for container/VM statistics used by `containerd-shim-runhcs-v1`.
- **Important symbols/config:**
  - `package containerd.runhcs.stats.v1`.
  - `option go_package = ".../stats;stats"`.
  - `Statistics.container` oneof:
    - `windows` -> `WindowsContainerStatistics`
    - `linux` -> `io.containerd.cgroups.v1.Metrics`
  - `vm` -> `VirtualMachineStatistics` (outside oneof, so can coexist with either container variant).
  - Detailed Windows and VM metric messages with explicit field numbers and scalar types.
- **Dependencies:**
  - `google/protobuf/timestamp.proto`.
  - `github.com/containerd/cgroups/v3/cgroup1/stats/metrics.proto`.
- **Integration role:** Language-neutral contract that drives generated clients (`stats.pb.go`) and interoperability with containerd/cgroups metric model for Linux while defining Windows/VM-specific structures.
- **Risks:**
  - Backward-compatibility constraints: field numbers/types must remain stable.
  - Cross-platform asymmetry (Linux reuses cgroups `Metrics`, Windows uses custom schema) complicates generic consumers.
  - Integer width/sign choices (`int32` vs `uint64`) require careful interpretation and validation at ingestion boundaries.
- **Study notes:** Good schema to compare with runtime producers/collectors to verify which fields are actually populated per isolation mode (Windows process/container vs VM-backed scenarios).

