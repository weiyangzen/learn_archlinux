# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/physical_line_partition

Source group: `group-030281-da7373aa358d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache metadata for CPU38, cache `index3`.
- **Key config/symbol:** `64` (bytes per cache line).
- **Dependencies/integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache-capacity math in libvirt capability parsing tests.
- **Risks/study notes:** Unit is implicit (bytes). Parser/test logic must avoid unit confusion.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/id`
- **Purpose:** Stable cache identifier in the fixture.
- **Key config/symbol:** `4`.
- **Dependencies/integration:** May be used to correlate this cache object with sibling CPUs sharing the same LLC.
- **Risks/study notes:** ID semantics are kernel/sysfs-defined; tests should not over-assume global uniqueness beyond fixture expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config/symbol:** `3` (L3).
- **Dependencies/integration:** Drives capability generation for LLC-related topology/resctrl behavior in `vircaps2xml` tests.
- **Risks/study notes:** If level parsing regresses, libvirt may misclassify cache scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/number_of_sets`
- **Purpose:** Set count for the cache structure.
- **Key config/symbol:** `16384`.
- **Dependencies/integration:** Participates in size consistency: `sets * ways * line_size * partition`.
- **Risks/study notes:** Numeric parsing must handle large integers safely.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/physical_line_partition`
- **Purpose:** Partition factor in cache size computation.
- **Key config/symbol:** `1`.
- **Dependencies/integration:** Multiplier in derived cache capacity calculations.
- **Risks/study notes:** Often `1`; parser should still treat as variable, not constant.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this cache.
- **Key config/symbol:** `4-7,36-39`.
- **Dependencies/integration:** Encodes LLC-sharing topology used by capability/topology tests.
- **Risks/study notes:** Range-list parsing is fragile if whitespace/format variations occur.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs.
- **Key config/symbol:** `000000f0,000000f0`.
- **Dependencies/integration:** Should correspond to `shared_cpu_list`; both forms test parser robustness.
- **Risks/study notes:** Endianness/word-splitting assumptions can cause subtle bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/size`
- **Purpose:** Reported cache capacity from sysfs fixture.
- **Key config/symbol:** `16384K` (16 MiB).
- **Dependencies/integration:** Cross-check target for derived capacity from line/set/way fields.
- **Risks/study notes:** Includes unit suffix (`K`), so parser must handle numeric+unit tokenization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/type`
- **Purpose:** Cache functional type metadata.
- **Key config/symbol:** `Unified`.
- **Dependencies/integration:** Affects how libvirt models cache capabilities (vs instruction/data split caches).
- **Risks/study notes:** String matching should be case/format tolerant only if intended by parser design.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture snapshot.
- **Key config/symbol:** empty file.
- **Dependencies/integration:** Presence may matter more than content for directory completeness.
- **Risks/study notes:** Empty content should not be treated as missing-file error.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index3/ways_of_associativity`
- **Purpose:** Associativity metadata for the cache.
- **Key config/symbol:** `16` ways.
- **Dependencies/integration:** Used with sets/line/partition to validate total size (`16384*16*64*1 = 16777216 bytes = 16384K`).
- **Risks/study notes:** Keep this synchronized with `size`; mismatches can invalidate fixture realism and test intent.

