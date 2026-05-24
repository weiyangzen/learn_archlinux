# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/physical_line_partition

Source group: `group-030204-c2f96952f6bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/coherency_line_size`
- **Purpose:** Fixture for sysfs cache attribute `coherency_line_size` (bytes) for CPU28 L3 (`index3`).
- **Important value:** `64` bytes cache line.
- **Dependencies/Integration:** Consumed by libvirt capability parsing tests that read Linux cache topology from captured sysfs trees.
- **Risks/Study notes:** Wrong line size would distort derived cache geometry and any resctrl/cache reporting logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/id`
- **Purpose:** Stable cache instance identifier in sysfs fixture.
- **Important value:** `10`.
- **Dependencies/Integration:** Used with other cache attributes to distinguish this LLC from other cache indices/instances.
- **Risks/Study notes:** ID meaning is kernel/platform-defined; tests should avoid over-assuming global ordering semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for `index3`.
- **Important value:** `3` (L3 / LLC-level cache).
- **Dependencies/Integration:** Drives capability XML generation for cache level mapping.
- **Risks/Study notes:** Mislabeling level would cause incorrect topology in emitted capabilities.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/number_of_sets`
- **Purpose:** Supplies cache geometry detail.
- **Important value:** `16384` sets.
- **Dependencies/Integration:** Combined with line size and associativity for consistency checks/size derivation.
- **Risks/Study notes:** Geometry inconsistency can reveal parser bugs; here values align with reported size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/physical_line_partition`
- **Purpose:** Captures partitioning factor in cache size formula.
- **Important value:** `1`.
- **Dependencies/Integration:** Part of kernel-exposed LLC math: `line_size * sets * ways * partition`.
- **Risks/Study notes:** Non-1 values are uncommon; parser should still treat as numeric, not boolean.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this L3.
- **Important value:** `28-31,60-63` (8 logical CPUs share this cache).
- **Dependencies/Integration:** Important for cache-sharing topology and potentially NUMA/socket modeling in higher-level capabilities.
- **Risks/Study notes:** Range parsing must handle comma-separated spans correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs.
- **Important value:** `f0000000,f0000000`.
- **Dependencies/Integration:** Should correspond to `shared_cpu_list`; parsers may use either representation.
- **Risks/Study notes:** Endianness/chunk-order mistakes are common when decoding CPU bitmaps.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/size`
- **Purpose:** Reported cache capacity string from sysfs.
- **Important value:** `16384K` (16 MiB).
- **Dependencies/Integration:** Cross-check target for geometry-derived size (`64 * 16384 * 16 * 1 = 16 MiB`).
- **Risks/Study notes:** Unit parsing (`K`) must match kernel conventions; avoid decimal-vs-binary ambiguity in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Affects how libvirt labels cache roles (not split I/D at this level).
- **Risks/Study notes:** Parsers should tolerate exact kernel strings/casing expected by sysfs fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/uevent`
- **Purpose:** Placeholder for uevent metadata file in sysfs snapshot.
- **Important value:** Empty content.
- **Dependencies/Integration:** Usually non-critical for cache capability conversion; presence mirrors real sysfs layout.
- **Risks/Study notes:** Code must handle empty files gracefully without treating as missing/parse failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index3/ways_of_associativity`
- **Purpose:** Associativity component of cache geometry.
- **Important value:** `16` ways.
- **Dependencies/Integration:** Used with sets/line size/partition to validate `size`.
- **Risks/Study notes:** Must be parsed as integer; special values on some systems can exist, so parser robustness matters.

