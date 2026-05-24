# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/physical_line_partition

Source group: `group-030706-ae864142a153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line granularity for CPU31 `index2` cache in this libvirt sysfs fixture.
- **Value / config:** `64` bytes line size.
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry checks.
- **Integration role:** Used by `vircaps2xml` test parsing to model host cache characteristics.
- **Risks / study notes:** Wrong line size would distort computed capacity and cache tuning assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/id`
- **Purpose:** Kernel cache identifier for this cache instance.
- **Value / config:** `65`.
- **Dependencies:** Correlates with kernel sysfs cache indexing; mostly metadata, not usually standalone logic input.
- **Integration role:** Helps preserve realistic sysfs shape in fixture snapshots.
- **Risks / study notes:** ID semantics can be platform-specific; avoid over-interpreting across architectures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Value / config:** `2` (L2).
- **Dependencies:** Cross-read with `type`, `shared_cpu_list`, and size/associativity for topology mapping.
- **Integration role:** Important for capability XML generation where cache levels are reported.
- **Risks / study notes:** Mislabeling level causes incorrect topology/capability reporting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/number_of_sets`
- **Purpose:** Provides set count in cache geometry.
- **Value / config:** `2048`.
- **Dependencies:** Combined with line size and ways to validate capacity.
- **Integration role:** Supports realistic cache parameter ingestion in tests.
- **Risks / study notes:** Inconsistency with `size` can reveal malformed fixture or parser bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/physical_line_partition`
- **Purpose:** Exposes physical line partitioning factor from sysfs.
- **Value / config:** `1` (no extra partitioning multiplier).
- **Dependencies:** Part of standard cacheinfo schema; used with geometry fields.
- **Integration role:** Preserves completeness of cache descriptor input.
- **Risks / study notes:** Often constant on common systems, so parser paths may be under-tested for non-`1` values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Value / config:** `7,31`.
- **Dependencies:** Should align with `shared_cpu_map`; interpreted with host CPU topology.
- **Integration role:** Critical for representing which logical CPUs share L2 in generated capabilities.
- **Risks / study notes:** List/map mismatch is a key edge case for parser validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Value / config:** `0000,80000080` (matches CPUs 7 and 31).
- **Dependencies:** Must be coherent with `shared_cpu_list`.
- **Integration role:** Exercises parser handling of kernel cpumap formatting.
- **Risks / study notes:** Endianness/bit-order parsing mistakes are common in cpumask handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/size`
- **Purpose:** Declared total cache capacity.
- **Value / config:** `2048K` (2 MiB).
- **Dependencies:** Should equal `coherency_line_size * number_of_sets * ways_of_associativity` (64*2048*16 = 2,097,152 bytes).
- **Integration role:** Used directly in capability reporting and sanity checks.
- **Risks / study notes:** Unit parsing (`K` vs KiB assumptions) can cause subtle conversion bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/type`
- **Purpose:** Identifies cache content type.
- **Value / config:** `Unified`.
- **Dependencies:** Interpreted with `level` to classify L2 unified cache.
- **Integration role:** Affects cache type emitted in capabilities XML.
- **Risks / study notes:** Parser should tolerate other valid kernel values (`Data`, `Instruction`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata for this sysfs node.
- **Value / config:** Empty file.
- **Dependencies:** Optional in many sysfs fixtures; typically ignored by cache parsers.
- **Integration role:** Maintains filesystem realism without contributing parsed cache parameters.
- **Risks / study notes:** Tests should ensure empty optional files do not trigger parse failures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index2/ways_of_associativity`
- **Purpose:** Declares cache associativity.
- **Value / config:** `16` ways.
- **Dependencies:** With sets and line size defines total cache capacity; ties to `size`.
- **Integration role:** Part of cache geometry consumed by libvirt capability conversion tests.
- **Risks / study notes:** Associativity edge values (fully associative or unknown markers on some kernels) are worth separate test coverage.

