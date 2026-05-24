# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/physical_line_partition

Source group: `group-030788-0d3a2501c0da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for cache coherency line size of `cpu42` `cache/index0`.
- **Important symbol/config:** `64` (bytes, typical sysfs cacheinfo unit).
- **Dependencies / integration:** Consumed by libvirt capability parsing tests (`vircaps2xml`) that emulate Linux sysfs cache topology.
- **Risks / study notes:** Unit assumptions matter; parser/tests must treat this as numeric bytes, not string with suffix.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/id`
- **Purpose:** Cache identifier for this cache index entry.
- **Important symbol/config:** `7` (cache ID shared by sibling CPUs for the same physical cache).
- **Dependencies / integration:** Used with `shared_cpu_list/map` to model shared-cache grouping in synthetic host data.
- **Risks / study notes:** ID uniqueness/scope is kernel-defined; tests should avoid assuming global monotonic meaning beyond grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/level`
- **Purpose:** Cache hierarchy level metadata.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies / integration:** Combined with `type=Data` and `size` to construct L1D capabilities in output XML.
- **Risks / study notes:** Level is critical for topology correctness; misread as string or wrong level would skew capability reports.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important symbol/config:** `64` sets.
- **Dependencies / integration:** Used alongside line size, partitions, associativity to represent detailed cache geometry.
- **Risks / study notes:** Geometry fields can be cross-checked (`sets * line * ways * partition`) against `size` for consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/physical_line_partition`
- **Purpose:** Cache physical line partition count.
- **Important symbol/config:** `1`.
- **Dependencies / integration:** Part of Linux cacheinfo schema; contributes to computed/validated cache geometry.
- **Risks / study notes:** Rarely non-1 on common systems; code paths may be under-tested for other values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important symbol/config:** `18,42` (cache shared between CPUs 18 and 42).
- **Dependencies / integration:** Correlates with `shared_cpu_map`; used to validate thread/core sibling cache sharing in capabilities.
- **Risks / study notes:** Parser must handle list formatting correctly (commas, ranges in other fixtures).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask-form sharing map for CPUs sharing this cache.
- **Important symbol/config:** `0400,00040000` (kernel cpumap string format).
- **Dependencies / integration:** Alternative machine-readable sibling representation; should be consistent with `shared_cpu_list`.
- **Risks / study notes:** Endianness/grouping and comma-separated chunks are easy parsing pitfalls.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/size`
- **Purpose:** Reported cache capacity.
- **Important symbol/config:** `48K`.
- **Dependencies / integration:** Size string parsing is required for capability XML normalization/comparison.
- **Risks / study notes:** Suffix parsing (`K`, possibly `M` elsewhere) must be robust; compare with geometry for sanity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Data` (L1 data cache).
- **Dependencies / integration:** Distinguishes from `Instruction`/`Unified` caches in emitted capabilities.
- **Risks / study notes:** Case-sensitive string handling can cause mismatches in strict parsers/tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs tree.
- **Important symbol/config:** Empty content in this fixture.
- **Dependencies / integration:** Ensures test tree mirrors real sysfs layout even when file content is unused.
- **Risks / study notes:** Code must tolerate empty optional files without failing capability discovery.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important symbol/config:** `12` ways.
- **Dependencies / integration:** Final geometry component with sets/line/partition; expected to align with `size=48K`.
- **Risks / study notes:** Non-power-of-two associativity appears here; code should not assume powers of two only.

