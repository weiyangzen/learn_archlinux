# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/physical_line_partition

Source group: `group-030484-eb8c79d9502a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/coherency_line_size`
- **Purpose**: Fixture value mirroring Linux sysfs cache metadata for CPU7 `index3`.
- **Important symbol/config**: `64` (bytes) cache coherency line size.
- **Dependencies**: Consumed by libvirt capability parsing logic that reads cache topology from sysfs-like data.
- **Integration role**: Helps test correct XML emission for cache line granularity in `vircaps2xml` paths.
- **Risks / study notes**: Must remain consistent with sibling cache fields; line size mismatches can cause wrong cache calculations or topology reporting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/id`
- **Purpose**: Encodes cache instance identifier for this cache node.
- **Important symbol/config**: `4` (cache ID).
- **Dependencies**: Parsed alongside `shared_cpu_list/map` to group CPUs sharing the same LLC.
- **Integration role**: Used in tests validating stable cache object identity/grouping in generated capabilities XML.
- **Risks / study notes**: ID semantics are kernel/platform-derived; tests should avoid assuming globally unique meaning beyond fixture scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/level`
- **Purpose**: Declares cache hierarchy level.
- **Important symbol/config**: `3` (L3).
- **Dependencies**: Interpreted with `type`, `size`, associativity, and sharing fields.
- **Integration role**: Critical for mapping this entry to last-level cache in capability output.
- **Risks / study notes**: Wrong level changes topology interpretation (e.g., L2 vs L3) and can invalidate resctrl-related expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/number_of_sets`
- **Purpose**: Supplies set count for cache geometry.
- **Important symbol/config**: `16384` sets.
- **Dependencies**: Works with `coherency_line_size` and `ways_of_associativity`.
- **Integration role**: Supports derived cache-size consistency in parser/test logic.
- **Risks / study notes**: Geometry consistency check: `16384 * 64 * 16 = 16,777,216 bytes` (~`16384K`), matching `size`; this internal coherence is important for believable fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/physical_line_partition`
- **Purpose**: Captures physical line partition factor from sysfs.
- **Important symbol/config**: `1`.
- **Dependencies**: Part of standard Linux cacheinfo tuple.
- **Integration role**: Ensures parser handles full cacheinfo schema, even when value is default-like.
- **Risks / study notes**: Often overlooked field; dropping it in parser/tests could reduce fidelity with real sysfs inputs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing set for this cache.
- **Important symbol/config**: `4-7,36-39`.
- **Dependencies**: Must align with `shared_cpu_map`.
- **Integration role**: Drives topology grouping for shared LLC in capabilities/resctrl-related detection.
- **Risks / study notes**: Range formatting is parser-sensitive; verify handling of comma-separated ranges and non-contiguous groups.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `000000f0,000000f0`.
- **Dependencies**: Kernel cpumap formatting conventions; should correspond to `shared_cpu_list`.
- **Integration role**: Tests parser support for cpumask-based sharing metadata.
- **Risks / study notes**: Endianness/word-splitting interpretation can be error-prone; map/list cross-consistency is a key validation point.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/size`
- **Purpose**: Declares cache capacity.
- **Important symbol/config**: `16384K` (16 MiB).
- **Dependencies**: Should agree with `number_of_sets`, `ways_of_associativity`, and line size.
- **Integration role**: Surfaces LLC size in generated capabilities XML and affects resource/topology expectations.
- **Risks / study notes**: Unit parsing (`K`) must match kernel-style size strings; silent unit mishandling can skew reported capacities.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/type`
- **Purpose**: Identifies cache function category.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Parsed with `level` to classify cache node.
- **Integration role**: Confirms test coverage for unified (instruction+data) LLC representation.
- **Risks / study notes**: String matching should be robust to expected kernel vocabulary (`Data`, `Instruction`, `Unified`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent content.
- **Important symbol/config**: Empty file.
- **Dependencies**: Parser must tolerate empty optional metadata files.
- **Integration role**: Negative/edge-case coverage ensuring no failure on absent uevent payload.
- **Risks / study notes**: Avoid assuming non-empty content in sysfs snapshots; empty fixtures should remain accepted.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/cache/index3/ways_of_associativity`
- **Purpose**: Encodes cache associativity.
- **Important symbol/config**: `16` (16-way set associative).
- **Dependencies**: Combined with sets and line size for cache geometry.
- **Integration role**: Helps verify capability extraction of associativity and size consistency.
- **Risks / study notes**: Associativity parsing should handle numeric values correctly; geometry consistency with `size` is a useful regression guard.

