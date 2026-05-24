# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/physical_line_partition

Source group: `group-030579-719d7cf14877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/coherency_line_size`
- **Purpose:** Sysfs cache attribute for cache line size in bytes.
- **Important value:** `64` (64-byte lines).
- **Dependencies/Integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry in `vircaps2xml` test input.
- **Risks/Study notes:** Must parse as integer bytes; wrong unit handling would break derived size checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/id`
- **Purpose:** Kernel-provided cache instance identifier.
- **Important value:** `66`.
- **Dependencies/Integration:** Used as stable identity for this cache object when multiple indices/CPUs are enumerated.
- **Risks/Study notes:** ID semantics are platform/kernel-specific; do not assume global ordering meaning beyond uniqueness in context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/level`
- **Purpose:** Cache hierarchy level.
- **Important value:** `1` (L1 cache).
- **Dependencies/Integration:** Interpreted together with `type=Instruction` to classify as L1I.
- **Risks/Study notes:** Parser should treat as numeric level, not string label.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/number_of_sets`
- **Purpose:** Number of cache sets.
- **Important value:** `64`.
- **Dependencies/Integration:** Part of size consistency equation: sets × line size × ways × partitions.
- **Risks/Study notes:** Integer parsing only; malformed values would invalidate geometry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/physical_line_partition`
- **Purpose:** Physical line partition count.
- **Important value:** `1`.
- **Dependencies/Integration:** Multiplier in cache capacity derivation.
- **Risks/Study notes:** Often `1`; code should still support non-1 values on other CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `15,39`.
- **Dependencies/Integration:** Cross-checks topology and SMT sibling relationships for shared cache reporting.
- **Risks/Study notes:** List grammar can include ranges on other systems; parser should not assume comma-only singles.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0080,00008000` (encodes CPUs 15 and 39).
- **Dependencies/Integration:** Machine-readable companion to `shared_cpu_list`; useful for consistency checks.
- **Risks/Study notes:** Hex mask chunk ordering/endianness can be easy to misread; keep parser aligned with Linux cpumap format.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important value:** `32K`.
- **Dependencies/Integration:** Should match derived size (`64 sets * 64B * 8 ways * 1 = 32768B = 32K`).
- **Risks/Study notes:** Unit suffix parsing (`K`) is required; avoid decimal-vs-binary ambiguity bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/type`
- **Purpose:** Cache type classification.
- **Important value:** `Instruction`.
- **Dependencies/Integration:** Combined with `level=1` to model L1 instruction cache in capabilities XML.
- **Risks/Study notes:** Enum/string matching should be case-robust only if intended by parser behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/uevent`
- **Purpose:** Optional uevent metadata file in sysfs cache directory.
- **Important value:** empty content.
- **Dependencies/Integration:** Confirms test coverage for empty optional files.
- **Risks/Study notes:** Reader must tolerate empty file without treating it as missing/error.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index1/ways_of_associativity`
- **Purpose:** Associativity (number of ways).
- **Important value:** `8`.
- **Dependencies/Integration:** Geometry input used with sets/line size/partition to validate cache size.
- **Risks/Study notes:** Non-power-of-two associativity can exist on some hardware; parser should not hardcode assumptions.

