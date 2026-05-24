# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/shared_cpu_list

Source group: `group-030903-db6fb8983243`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/id`

- **Purpose**: Test-fixture sysfs value for cache object identity (`id=1`) for `cpu1/cache/index1`.
- **Important symbols/config**: Numeric cache ID (`1`), likely used to correlate cache entries across CPUs.
- **Dependencies**: Read together with sibling cache files (`level`, `type`, `size`, sharing fields) by libvirt capability-parsing tests.
- **Integration role**: Helps `vircaps2xml` test logic reconstruct cache topology from mocked `/sys` data.
- **Risks**: If `id` conflicts with other fixture entries, cache grouping behavior in tests may be misleading.
- **Study notes**: In this fixture, `id=1` aligns with an L1 instruction cache profile (from sibling files).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/level`

- **Purpose**: Declares cache hierarchy level (`1`).
- **Important symbols/config**: `1` means L1 cache.
- **Dependencies**: Interpreted with `type=Instruction` and `size=32K` to form an L1I cache description.
- **Integration role**: Drives emitted capability XML hierarchy and cache classification in tests.
- **Risks**: Wrong level value would shift cache into incorrect tier and invalidate topology expectations.
- **Study notes**: This is a minimal scalar field; meaning comes entirely from sibling metadata.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/shared_cpu_list`

- **Purpose**: Human-readable CPU sharing list for this cache (`1`).
- **Important symbols/config**: Single CPU index (`1`) indicates no cross-core sharing in this fixture entry.
- **Dependencies**: Must be consistent with `shared_cpu_map=002`.
- **Integration role**: Used by parsers/tests to determine cache sharing domain and per-CPU ownership.
- **Risks**: List/map mismatch can expose parser edge cases or create false negatives in fixture-based tests.
- **Study notes**: Here it models a private L1I cache for CPU1.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/shared_cpu_map`

- **Purpose**: Bitmask form of cache-sharing CPUs (`002`).
- **Important symbols/config**: Hex cpumask `0x002` corresponds to CPU1 set.
- **Dependencies**: Should match `shared_cpu_list` and CPU index in path (`cpu1`).
- **Integration role**: Validates parser handling of cpumask-form topology data in mocked sysfs.
- **Risks**: Width/format assumptions (leading zeros, hex parsing) can cause subtle parser differences.
- **Study notes**: Useful fixture value for testing bitmask decoding, not just list parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/size`

- **Purpose**: Cache capacity field (`32K`).
- **Important symbols/config**: Size string uses kernel-style unit suffix (`K`).
- **Dependencies**: Combined with level/type for full cache descriptor.
- **Integration role**: Feeds XML output fields for cache size under capabilities conversion tests.
- **Risks**: Unit parsing bugs (`K` vs bytes) can produce wrong normalized sizes.
- **Study notes**: This value is typical for L1 instruction cache fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index1/type`

- **Purpose**: Declares cache type (`Instruction`).
- **Important symbols/config**: String enum-like value identifying I-cache (vs Data/Unified).
- **Dependencies**: Interpreted with `level=1` and `size=32K`.
- **Integration role**: Determines cache subtype in capability modeling and expected test XML.
- **Risks**: Case/enum mapping issues can break parser compatibility if code expects exact tokens.
- **Study notes**: Together, sibling files define this node as a private 32K L1 instruction cache for CPU1.

