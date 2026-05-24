# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/physical_line_partition

Source group: `group-030190-2870a7cc36c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/coherency_line_size`

- **Purpose:** Captures Linux sysfs cache line size (bytes) for CPU26 `index3` cache in a libvirt test fixture.
- **Important symbols/config:** `64` means 64-byte coherence granularity.
- **Dependencies:** Kernel cacheinfo export at `/sys/devices/system/cpu/.../cache/index3/coherency_line_size`.
- **Integration role:** Used by `vircaps2xml` test data to model cache geometry consistently.
- **Risks:** If fixture value mismatches architecture/kernel output, capability XML expectations can drift.
- **Study notes:** 64B is typical for modern x86; cross-check with size math in related files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/id`

- **Purpose:** Stores cache instance identifier for this cache object.
- **Important symbols/config:** `14` is the kernel-provided cache ID.
- **Dependencies:** Linux cache topology enumeration.
- **Integration role:** Helps distinguish/cache-correlate shared caches across CPUs in topology parsing.
- **Risks:** ID numbering is platform/kernel-order dependent; tests relying on exact ID may be brittle across regenerated fixtures.
- **Study notes:** Treat as fixture-specific identity, not a portable semantic value.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/level`

- **Purpose:** Indicates hierarchy level of this cache entry.
- **Important symbols/config:** `3` => L3 cache.
- **Dependencies:** Kernel cacheinfo level reporting.
- **Integration role:** Drives mapping to capability XML cache level fields and resctrl relevance.
- **Risks:** Misreported level would alter topology interpretation (e.g., LLC detection).
- **Study notes:** In this dataset, `index3` is the L3/LLC entry for CPU26.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/number_of_sets`

- **Purpose:** Provides set count for cache geometry.
- **Important symbols/config:** `16384` sets.
- **Dependencies:** Kernel cache parameter export.
- **Integration role:** Combined with line size, associativity, partition to derive total size and validate geometry.
- **Risks:** Inconsistent geometry across files indicates bad fixture capture.
- **Study notes:** `16384 * 64 * 16 * 1 = 16,777,216 B` (matches `16384K` file).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/physical_line_partition`

- **Purpose:** Records physical line partition factor.
- **Important symbols/config:** `1` means no extra partition multiplier beyond normal line size.
- **Dependencies:** Kernel cacheinfo.
- **Integration role:** Part of cache size formula used by tooling/tests.
- **Risks:** Often overlooked field; ignoring it in parsers can break on non-`1` hardware.
- **Study notes:** Here it simplifies size math and indicates standard partitioning.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/shared_cpu_list`

- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbols/config:** `24-27,56-59` => L3 shared by 8 logical CPUs.
- **Dependencies:** Kernel CPU topology and SMT/core/package layout.
- **Integration role:** Critical for building shared-cache groups in capability output.
- **Risks:** Parser bugs around ranges/commas can corrupt sharing topology.
- **Study notes:** Pattern suggests two sibling CPU ranges (likely SMT pairs across cores).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/shared_cpu_map`

- **Purpose:** Bitmask representation of CPUs sharing this cache.
- **Important symbols/config:** `0f000000,0f000000` is the mask form corresponding to the shared list.
- **Dependencies:** Kernel cpumask formatting conventions.
- **Integration role:** Alternative machine-friendly topology source; useful for cross-check against list parsing.
- **Risks:** Endianness/chunk-order interpretation mistakes can map wrong CPUs.
- **Study notes:** Keep list and map consistent in fixture validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/size`

- **Purpose:** Declares total cache capacity string.
- **Important symbols/config:** `16384K` (16 MiB).
- **Dependencies:** Kernel cacheinfo size formatting.
- **Integration role:** Direct input for cache-size fields in generated capabilities XML.
- **Risks:** Unit parsing (`K`) assumptions can cause byte/KiB confusion in downstream code.
- **Study notes:** Numerically consistent with sets/line/ways/partition files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/type`

- **Purpose:** Identifies cache usage class.
- **Important symbols/config:** `Unified` means instruction+data unified LLC.
- **Dependencies:** Kernel cache type reporting.
- **Integration role:** Influences XML cache type annotation and scheduler/resource interpretations.
- **Risks:** Incorrect type can mislead optimization or placement logic in consumers.
- **Study notes:** L3 unified is standard for AMD/x86 server-class systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/uevent`

- **Purpose:** Placeholder for sysfs uevent content in fixture snapshot.
- **Important symbols/config:** Empty file.
- **Dependencies:** Sysfs uevent export behavior for this node.
- **Integration role:** Ensures test tree mirrors real sysfs layout even when field is unused/empty.
- **Risks:** Some tooling may incorrectly expect non-empty content and fail on realistic empties.
- **Study notes:** Empty value appears intentional, not necessarily missing data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index3/ways_of_associativity`

- **Purpose:** Captures associativity for cache geometry.
- **Important symbols/config:** `16` ways.
- **Dependencies:** Kernel cacheinfo attribute.
- **Integration role:** Required to reconstruct/validate cache size and represent cache characteristics.
- **Risks:** If parser treats non-numeric forms (e.g., “fully associative”) incorrectly, behavior diverges on other hardware.
- **Study notes:** With current fixture values, confirms a 16-way, 16MiB L3 shared cache group.

