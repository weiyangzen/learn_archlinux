# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/physical_line_partition

Source group: `group-030491-6b3cfe36e925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs L3 cache line size on `cpu8` cache `index3`.
- **Important symbol/config:** `64` bytes (cache coherency granularity).
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Used by libvirt test input parsing (`vircaps2xml` path) to reconstruct cache topology/capabilities.
- **Risks/study notes:** Must stay internally consistent with total `size`; changing line size impacts computed cache capacity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/id`
- **Purpose:** Cache identifier within sysfs cache descriptors.
- **Important symbol/config:** `6` (platform/kernel-assigned cache ID).
- **Dependencies:** Related to cache-sharing data (`shared_cpu_list`, `shared_cpu_map`) and index path.
- **Integration role:** Helps tests verify stable parsing of cache identity/grouping metadata.
- **Risks/study notes:** ID is environment-derived; synthetic changes can break realism of fixture topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Interpreted with `type=Unified` and large `size` to represent LLC behavior.
- **Integration role:** Drives capability mapping for last-level cache in generated XML.
- **Risks/study notes:** Wrong level would misclassify cache and invalidate topology expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/number_of_sets`
- **Purpose:** Defines cache set count for this cache instance.
- **Important symbol/config:** `16384` sets.
- **Dependencies:** Combines with line size, associativity, and partition count to match `size`.
- **Integration role:** Supports detailed cache geometry parsing in tests.
- **Risks/study notes:** Inconsistent geometry values can expose parser assumptions or produce invalid modeled capacity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/physical_line_partition`
- **Purpose:** Sysfs field for physical line partitioning factor.
- **Important symbol/config:** `1` (no extra partition multiplier).
- **Dependencies:** Part of capacity equation with sets/ways/line size.
- **Integration role:** Ensures parser handles full Linux cache attribute set, even when value is neutral.
- **Risks/study notes:** Often overlooked field; changing it alters effective size interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/config:** `8-11,40-43` (8 logical CPUs share this L3 slice/domain).
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Critical for validating cache-sharing topology exported by libvirt.
- **Risks/study notes:** List/map mismatch is a key fixture integrity risk; affects NUMA/placement-related reasoning.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbol/config:** `00000f00,00000f00`.
- **Dependencies:** Encodes same sharing domain as `shared_cpu_list`.
- **Integration role:** Tests parser handling of kernel cpumap format (comma-separated mask segments).
- **Risks/study notes:** Endianness/segment interpretation mistakes are common when converting cpumasks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/size`
- **Purpose:** Reported cache capacity.
- **Important symbol/config:** `16384K` (16 MiB).
- **Dependencies:** Should equal `16384 sets * 16 ways * 64 B * 1 partition = 16 MiB`.
- **Integration role:** High-impact field for generated CPU/cache capability XML.
- **Risks/study notes:** Unit handling (`K` in sysfs) must be parsed correctly to avoid KiB/KB confusion.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Unified` (instruction + data unified cache).
- **Dependencies:** Interpreted with `level=3` as typical LLC descriptor.
- **Integration role:** Affects semantic labeling in capabilities output.
- **Risks/study notes:** Mis-typing (`Data`/`Instruction`/`Unified`) would distort modeled CPU features.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs mirror.
- **Important symbol/config:** Empty content.
- **Dependencies:** None functionally for cache geometry parsing.
- **Integration role:** Preserves filesystem shape fidelity for tests that traverse sysfs-like trees.
- **Risks/study notes:** Empty is plausible in fixtures; parser code should tolerate blank/non-essential files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity descriptor.
- **Important symbol/config:** `16` ways.
- **Dependencies:** With sets/line/partition, determines capacity and cache geometry.
- **Integration role:** Used to validate detailed cache attribute extraction.
- **Risks/study notes:** Associativity edge cases (fully associative markers on some systems) are worth separate parser checks; this fixture uses a standard fixed value.

