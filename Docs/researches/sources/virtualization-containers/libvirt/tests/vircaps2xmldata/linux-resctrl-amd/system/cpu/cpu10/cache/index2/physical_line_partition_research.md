# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/physical_line_partition

Source group: `group-030070-9905a65ec2b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/coherency_line_size`
- **Purpose:** Captures Linux sysfs cache line size for `cpu10/cache/index2`; value is `64` bytes.
- **Important symbols/config:** `coherency_line_size=64` is a key cache geometry input.
- **Dependencies/integration:** Interpreted together with `size`, `number_of_sets`, and `ways_of_associativity` by capability parsing tests.
- **Risks/study notes:** If fixture values drift from parser assumptions (byte vs KiB units), cache modeling bugs may be hidden.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/id`
- **Purpose:** Provides kernel cache identifier for this cache instance; value `26`.
- **Important symbols/config:** `id` can distinguish shared cache instances across CPUs.
- **Dependencies/integration:** Used with `shared_cpu_list/map` to correlate which logical CPUs point to same cache.
- **Risks/study notes:** ID meaning is kernel-provided and platform-specific; tests should avoid overfitting to exact numeric ID semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/level`
- **Purpose:** Declares cache hierarchy level; value `2` (L2).
- **Important symbols/config:** `level=2` drives hierarchy placement in generated capabilities XML.
- **Dependencies/integration:** Must remain consistent with `type=Unified` and size/associativity fields for realistic L2 modeling.
- **Risks/study notes:** Mislabeling level can cascade into wrong topology/capability output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/number_of_sets`
- **Purpose:** Records set count for this cache: `2048`.
- **Important symbols/config:** With line size and associativity, implies cache capacity.
- **Dependencies/integration:** Geometry check: `2048 sets * 8 ways * 64 B = 1,048,576 B` (matches `1024K`).
- **Risks/study notes:** Good consistency anchor for parser regression tests; mismatch would indicate broken fixture or parser math.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/physical_line_partition`
- **Purpose:** Captures partitioning factor per cache line; value `1`.
- **Important symbols/config:** `physical_line_partition=1` indicates no extra line partitioning.
- **Dependencies/integration:** Part of full sysfs cache schema consumed by capability extraction logic.
- **Risks/study notes:** Often constant in many systems; parsers may accidentally ignore it without immediate test failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache: `10,42`.
- **Important symbols/config:** Shows cache is shared by two logical CPUs (likely SMT siblings).
- **Dependencies/integration:** Should align with `shared_cpu_map`; used to validate CPU-cache sharing topology generation.
- **Risks/study notes:** List formatting/parsing (comma-separated IDs) is a common edge for fixture readers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of sharing set: `00000400,00000400`.
- **Important symbols/config:** Encodes CPU membership as kernel-style cpumap chunks.
- **Dependencies/integration:** Cross-checks `shared_cpu_list`; both represent the same topology in different encodings.
- **Risks/study notes:** Endianness/chunk-order interpretation is easy to mishandle; tests should ensure parser treats map format correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/size`
- **Purpose:** Declares total cache capacity: `1024K`.
- **Important symbols/config:** Unit-bearing string (`K`) rather than raw bytes.
- **Dependencies/integration:** Must be parsed consistently with computed geometry from sets/ways/line size.
- **Risks/study notes:** Unit parsing (`K` vs `KB`/bytes) is a frequent source of subtle conversion bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/type`
- **Purpose:** Specifies cache type: `Unified`.
- **Important symbols/config:** Distinguishes unified vs instruction/data caches in topology output.
- **Dependencies/integration:** Combined with `level=2` to represent an L2 unified cache in capabilities XML.
- **Risks/study notes:** String normalization/case-sensitivity can affect parser robustness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/uevent`
- **Purpose:** Placeholder for uevent metadata; empty in this fixture.
- **Important symbols/config:** Empty content is itself meaningful test input.
- **Dependencies/integration:** Ensures parser tolerates absent optional sysfs metadata.
- **Risks/study notes:** Readers that assume non-empty files may fail; empty-file handling is a useful negative-path check.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu10/cache/index2/ways_of_associativity`
- **Purpose:** Records cache associativity: `8`.
- **Important symbols/config:** `ways_of_associativity=8` is core to cache geometry.
- **Dependencies/integration:** Works with `number_of_sets` and `coherency_line_size` to validate size consistency.
- **Risks/study notes:** Numeric parsing should handle plain integers; invalid/zero ways would be important edge cases not covered here.

