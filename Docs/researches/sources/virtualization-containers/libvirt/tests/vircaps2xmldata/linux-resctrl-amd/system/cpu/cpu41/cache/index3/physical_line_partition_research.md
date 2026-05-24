# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/physical_line_partition

Source group: `group-030309-9d868c42d774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/coherency_line_size`
- Purpose: Captures sysfs cache line size for `cpu41` cache `index3`.
- Important config/symbol: `64` bytes (coherency granularity).
- Dependencies: Linux CPU cache sysfs ABI (`/system/cpu/.../cache/...`).
- Integration role: Input to libvirt `vircaps2xml` test fixture for cache capability modeling.
- Risks/study notes: Must stay consistent with `size`, `number_of_sets`, `ways_of_associativity`; mismatches can break parser assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/id`
- Purpose: Provides cache identifier for this cache instance.
- Important config/symbol: `6` (cache ID).
- Dependencies: Kernel-exported cache ID behavior on AMD topology.
- Integration role: Helps differentiate shared cache domains in generated capabilities.
- Risks/study notes: Cache ID numbering can vary by kernel/platform; fixture is topology-specific.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/level`
- Purpose: Declares cache hierarchy level.
- Important config/symbol: `3` (L3 cache).
- Dependencies: sysfs `level` semantics.
- Integration role: Ensures XML output classifies this node as last-level cache.
- Risks/study notes: Wrong level would materially change capability interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/number_of_sets`
- Purpose: Exposes cache set count for geometry.
- Important config/symbol: `16384` sets.
- Dependencies: Hardware-reported cache geometry via kernel.
- Integration role: Used with line size and associativity to validate cache sizing.
- Risks/study notes: Geometry inconsistency is a common fixture drift signal.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/physical_line_partition`
- Purpose: Records physical line partition factor.
- Important config/symbol: `1` (no extra partition multiplier).
- Dependencies: sysfs cache geometry fields.
- Integration role: Part of total cache-size derivation path in consumers.
- Risks/study notes: Non-1 values are rarer; parsers must not hardcode `1`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/shared_cpu_list`
- Purpose: Human-readable CPU sharing domain for this cache.
- Important config/symbol: `8-11,40-43`.
- Dependencies: Kernel CPU topology and SMT/package mapping.
- Integration role: Verifies libvirt can map cache-sharing relationships.
- Risks/study notes: CPU numbering is environment-specific; portability across hosts is limited by design of fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/shared_cpu_map`
- Purpose: Bitmask form of cache-sharing CPUs.
- Important config/symbol: `00000f00,00000f00` (matches CPUs 8-11 and 40-43).
- Dependencies: Kernel cpumask formatting conventions.
- Integration role: Machine-oriented companion to `shared_cpu_list` for parser coverage.
- Risks/study notes: Mask formatting/endian expectations are subtle; good target for regression checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/size`
- Purpose: Declares total cache capacity string.
- Important config/symbol: `16384K` (16 MiB).
- Dependencies: sysfs size formatting (`K` suffix).
- Integration role: Directly consumed for capability emission and comparison in tests.
- Risks/study notes: Cross-check: `64 * 16384 * 16 * 1 = 16,777,216 bytes` => `16384K`, so fixture is internally consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/type`
- Purpose: Specifies cache type classification.
- Important config/symbol: `Unified`.
- Dependencies: sysfs cache type vocabulary (`Data`, `Instruction`, `Unified`).
- Integration role: Influences XML cache-type fields and downstream scheduling assumptions.
- Risks/study notes: Misclassification could cause incorrect cache capability modeling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/uevent`
- Purpose: Placeholder for sysfs uevent content at this node.
- Important config/symbol: empty file.
- Dependencies: Kernel may leave this empty for cache entries.
- Integration role: Ensures parser/test path tolerates absent uevent payload.
- Risks/study notes: Important negative test signal; consumers must not assume non-empty metadata.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/cache/index3/ways_of_associativity`
- Purpose: Captures cache associativity.
- Important config/symbol: `16` ways.
- Dependencies: Hardware cache descriptor export through sysfs.
- Integration role: Used in cache-geometry interpretation and consistency checks.
- Risks/study notes: Together with sets/line size confirms 16 MiB L3 geometry; parser should handle both numeric and architecture-variant values gracefully.

