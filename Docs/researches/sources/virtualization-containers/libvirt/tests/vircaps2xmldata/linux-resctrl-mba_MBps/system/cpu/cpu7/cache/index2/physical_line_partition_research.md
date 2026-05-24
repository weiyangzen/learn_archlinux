# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/cache/index2/physical_line_partition

Source group: `group-030846-8d6542509d55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Captures cache line size for `cpu7` cache `index2` in a libvirt sysfs test fixture.
- **Important value:** `64` bytes.
- **Dependencies / integration:** Used with `number_of_sets`, `ways_of_associativity`, and `size` to model cache geometry during `vircaps2xml` capability parsing tests.
- **Risks:** If mismatched with other geometry files, tests may silently model unrealistic hardware.
- **Study notes:** `64B` is typical for x86; good anchor for validating cache-size arithmetic.

### `id`
- **Purpose:** Provides kernel-reported cache ID for this cache instance.
- **Important value:** `65`.
- **Dependencies / integration:** Helps distinguish cache objects when multiple CPUs/siblings are described in fixtures.
- **Risks:** ID semantics can be platform/kernel-dependent; avoid assuming global ordering beyond fixture scope.
- **Study notes:** Treat as identifier metadata, not a performance parameter.

### `level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2 cache).
- **Dependencies / integration:** Parsed alongside `type` and `size` to emit CPU cache topology in capabilities XML.
- **Risks:** Wrong level changes topology interpretation and may skew scheduler/NUMA-related capability behavior in tests.
- **Study notes:** Confirms `index2` corresponds to L2 on this fixture.

### `number_of_sets`
- **Purpose:** Defines set count in this cache.
- **Important value:** `2048`.
- **Dependencies / integration:** Combines with line size and associativity for cache capacity validation.
- **Risks:** Inconsistency with `size` can indicate corrupt fixture data.
- **Study notes:** `2048 * 16 * 64 = 2,097,152 bytes` aligns with `2048K`.

### `physical_line_partition`
- **Purpose:** Exposes physical line partitioning factor from sysfs.
- **Important value:** `1`.
- **Dependencies / integration:** Part of complete cache attribute surface consumed by topology parsers.
- **Risks:** Rarely used directly, so regressions here may go unnoticed unless explicitly asserted.
- **Study notes:** Value `1` indicates no extra partition multiplier.

### `shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important value:** `7,31`.
- **Dependencies / integration:** Cross-checks cache-sharing topology against `shared_cpu_map`; informs sibling relationships in capability modeling.
- **Risks:** If list/map diverge, parser behavior may vary by which source is trusted.
- **Study notes:** Suggests this L2 is shared by exactly two logical CPUs.

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value:** `0000,80000080`.
- **Dependencies / integration:** Machine-friendly counterpart to `shared_cpu_list`; used in parsers that read cpumasks.
- **Risks:** Endianness/format parsing bugs can misidentify sibling CPUs.
- **Study notes:** Should decode to CPUs `7` and `31`, matching `shared_cpu_list`.

### `size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important value:** `2048K`.
- **Dependencies / integration:** Major input for emitted cache capability values.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause subtle size errors.
- **Study notes:** Geometrically consistent with sets/ways/line-size values in this fixture.

### `type`
- **Purpose:** Declares cache content type.
- **Important value:** `Unified`.
- **Dependencies / integration:** Affects XML/type classification (vs Instruction/Data split caches).
- **Risks:** Mislabeling changes topology semantics for consumers.
- **Study notes:** Unified L2 is common; aligns with many modern core designs.

### `uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Important value:** empty file.
- **Dependencies / integration:** Presence mirrors real sysfs layout; usually not central to cache-cap parsing.
- **Risks:** If parser unexpectedly requires non-empty content, tests may miss that dependency.
- **Study notes:** Empty value likely intentional to keep fixture minimal.

### `ways_of_associativity`
- **Purpose:** Indicates cache associativity.
- **Important value:** `16` ways.
- **Dependencies / integration:** Used with sets and line size for capacity/topology coherence checks.
- **Risks:** Wrong associativity can still pass superficial tests unless geometry is validated.
- **Study notes:** Together with other fields, confirms a 2 MiB 16-way L2 model for this shared cache fixture.

