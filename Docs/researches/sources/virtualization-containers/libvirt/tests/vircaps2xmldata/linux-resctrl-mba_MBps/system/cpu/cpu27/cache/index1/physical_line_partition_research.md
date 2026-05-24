# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/physical_line_partition

Source group: `group-030670-b5ef851955da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size at `cpu27/cache/index1`.
- **Important value:** `64` bytes (cache coherence granularity).
- **Dependencies/integration:** Consumed by libvirt test logic that mirrors Linux cache topology into capabilities XML.
- **Risks/study notes:** Must stay consistent with `size`, `number_of_sets`, and `ways_of_associativity`; unit is implicit bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/id`
- **Purpose:** Stable cache identifier for this cache instance in the mock sysfs tree.
- **Important value:** `75`.
- **Dependencies/integration:** Parser may use this to correlate/shared-cache objects across CPUs.
- **Risks/study notes:** ID semantics are kernel/topology-derived; avoid assuming ordering meaning beyond identity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1 cache).
- **Dependencies/integration:** Drives XML cache-level emission and topology classification.
- **Risks/study notes:** Must match `type=Instruction` and typical L1 parameters in sibling files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/number_of_sets`
- **Purpose:** Provides set count for this cache.
- **Important value:** `64`.
- **Dependencies/integration:** Combined with line size, associativity, and partitioning for capacity checks.
- **Risks/study notes:** Cross-check formula: `64 sets * 64B * 8 ways * 1 partition = 32K`, matching `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/physical_line_partition`
- **Purpose:** Physical line partition factor from sysfs.
- **Important value:** `1`.
- **Dependencies/integration:** Used in cache capacity interpretation in topology parsers.
- **Risks/study notes:** Non-1 values are rare but impactful; test currently models unpartitioned lines.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important value:** `3,27`.
- **Dependencies/integration:** Indicates this L1I is shared between logical CPUs 3 and 27 (likely SMT siblings, inferred).
- **Risks/study notes:** Must agree with `shared_cpu_map`; parser robustness needed for list/range formats.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important value:** `0000,08000008`.
- **Dependencies/integration:** Alternative machine-friendly representation to validate against `shared_cpu_list`.
- **Risks/study notes:** Endianness/word-splitting interpretation can cause subtle parsing bugs; consistency with list is critical.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/size`
- **Purpose:** Declares cache capacity.
- **Important value:** `32K`.
- **Dependencies/integration:** Compared/serialized into libvirt capability output for guest/host topology awareness.
- **Risks/study notes:** Unit suffix parsing (`K`) must be handled correctly; matches derived geometric parameters.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/type`
- **Purpose:** Specifies cache function type.
- **Important value:** `Instruction`.
- **Dependencies/integration:** Distinguishes I-cache from data/unified caches in generated capabilities.
- **Risks/study notes:** String matching is case-sensitive in some parsers; must align with kernel sysfs vocabulary.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture.
- **Important value:** Empty file.
- **Dependencies/integration:** Confirms parser behavior when optional metadata is absent.
- **Risks/study notes:** Empty content should be tolerated without affecting cache topology extraction.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index1/ways_of_associativity`
- **Purpose:** Associativity value for this cache.
- **Important value:** `8` ways.
- **Dependencies/integration:** Used with sets/line size to validate or compute effective capacity.
- **Risks/study notes:** Must remain consistent with `size=32K`; associativity parsing errors can silently skew topology reports.

