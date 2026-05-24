# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/physical_line_partition

Source group: `group-030127-33a9c7bbedda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/coherency_line_size`
- **Purpose:** Captures cache line size for CPU18 `index3` (L3) in the test sysfs snapshot.
- **Important value:** `64` bytes, a core parameter for cache geometry and allocation calculations.
- **Dependencies/Integration:** Consumed with sets/ways/size fields by libvirt capability parsing tests (`vircaps2xml` fixture behavior).
- **Risks/Study notes:** If line size is parsed incorrectly, derived cache math and reported topology can become inconsistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Important value:** `8` (identifier, not cache level).
- **Dependencies/Integration:** Used to distinguish cache objects when multiple CPUs expose shared cache instances.
- **Risks/Study notes:** ID semantics are kernel-defined and may not be globally stable across machines; test fixtures should treat as snapshot data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/level`
- **Purpose:** States cache hierarchy level.
- **Important value:** `3` (L3 / LLC tier).
- **Dependencies/Integration:** Cross-referenced with `type`, `shared_cpu_list/map`, and size/ways fields when building cache topology in generated XML.
- **Risks/Study notes:** Mislabeling level changes topology interpretation (per-core vs shared LLC assumptions).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/number_of_sets`
- **Purpose:** Exposes set count for cache geometry.
- **Important value:** `16384`.
- **Dependencies/Integration:** Combined with ways, line size, and partitions to validate/derive total cache capacity.
- **Risks/Study notes:** Geometry mismatch can signal parser bugs or fixture corruption.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/physical_line_partition`
- **Purpose:** Records physical line partition count used in cache size formula.
- **Important value:** `1`.
- **Dependencies/Integration:** Part of standard sysfs geometry (`size = sets * ways * line_size * partition`).
- **Risks/Study notes:** Non-1 values are rare in common setups; parser should still handle them generically.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this L3 cache.
- **Important value:** `16-19,48-51` (8 logical CPUs share this LLC).
- **Dependencies/Integration:** Critical for NUMA/cache-domain modeling and verifying shared-cache grouping in test output.
- **Risks/Study notes:** Range parsing bugs can silently alter cache-sharing topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU set.
- **Important value:** `000f0000,000f0000`, consistent with `shared_cpu_list`.
- **Dependencies/Integration:** Alternative machine-readable representation; useful for cross-checking parser logic.
- **Risks/Study notes:** Endianness/segment-order handling is a common pitfall when converting map to CPU IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important value:** `16384K` (16 MiB).
- **Dependencies/Integration:** Should align with geometry fields; here it matches `16384 sets * 16 ways * 64 B = 16 MiB`.
- **Risks/Study notes:** Unit-suffixed numeric parsing (`K`) must be robust and consistent across fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/type`
- **Purpose:** Indicates cache data/instruction behavior category.
- **Important value:** `Unified` (combined I+D cache).
- **Dependencies/Integration:** Influences emitted capability semantics versus `Data` or `Instruction` caches at lower levels.
- **Risks/Study notes:** Type misclassification can produce incorrect architecture/capability descriptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/uevent`
- **Purpose:** Placeholder for device uevent metadata in sysfs snapshot.
- **Important value:** Empty content.
- **Dependencies/Integration:** Generally non-critical for cache topology extraction in this fixture.
- **Risks/Study notes:** Parsers should tolerate empty files and avoid treating missing uevent data as failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/cache/index3/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important value:** `16` ways.
- **Dependencies/Integration:** Core geometry field used with sets and line size to validate capacity and characterize LLC behavior.
- **Risks/Study notes:** Associativity parsing errors distort both reported cache properties and derived size checks.

