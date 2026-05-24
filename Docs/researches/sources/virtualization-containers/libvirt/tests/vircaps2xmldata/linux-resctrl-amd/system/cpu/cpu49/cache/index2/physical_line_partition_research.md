# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/physical_line_partition

Source group: `group-030364-7edfece9ecc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/coherency_line_size`

- **Purpose:** Records cache line size (`64` bytes) for `cpu49` cache `index2` in the sysfs fixture.
- **Important symbol/config:** `coherency_line_size=64` affects derived cache geometry/math.
- **Dependencies & integration:** Interpreted together with `size`, `number_of_sets`, and `ways_of_associativity` by capability-parsing tests (`vircaps2xml` input model).
- **Risks/study notes:** If inconsistent with other geometry files, parser/tests may still pass unless validation checks full cache math.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/id`

- **Purpose:** Provides kernel cache ID (`33`) for this cache instance.
- **Important symbol/config:** `id=33` is used to distinguish/cache-group instances across CPUs.
- **Dependencies & integration:** Correlates with `shared_cpu_list/map` for cache-sharing topology.
- **Risks/study notes:** ID values are platform-specific; tests relying on exact IDs can be brittle across fixture updates.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/level`

- **Purpose:** Declares cache hierarchy level (`2`), i.e., L2.
- **Important symbol/config:** `level=2`.
- **Dependencies & integration:** Combined with `type=Unified` and `size` when generating libvirt CPU/cache capability XML.
- **Risks/study notes:** Mislabeling level would cause semantic mismatch in emitted capabilities.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/number_of_sets`

- **Purpose:** Stores cache set count (`2048`) for this cache.
- **Important symbol/config:** `number_of_sets=2048`.
- **Dependencies & integration:** Part of cache geometry with line size, partitions, and associativity.
- **Risks/study notes:** Geometry consistency check: `2048 * 64 * 1 * 8 = 1,048,576` bytes, matching `1024K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/physical_line_partition`

- **Purpose:** Defines physical line partition factor (`1`).
- **Important symbol/config:** `physical_line_partition=1` (no extra partition multiplier).
- **Dependencies & integration:** Used in cache-size derivation from set/way/line parameters.
- **Risks/study notes:** Non-1 values are rarer; parser paths for alternate values are worth targeted test coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/shared_cpu_list`

- **Purpose:** Human-readable CPU sharing list (`17,49`) for this cache.
- **Important symbol/config:** Indicates L2 appears shared by CPUs 17 and 49 in fixture topology.
- **Dependencies & integration:** Should align with `shared_cpu_map` bitmask and cache `id`.
- **Risks/study notes:** List/map divergence is a common fixture-maintenance hazard.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/shared_cpu_map`

- **Purpose:** Bitmask form of shared CPUs (`00020000,00020000`).
- **Important symbol/config:** Encodes cache-sharing cpuset in kernel-style map format.
- **Dependencies & integration:** Machine-parsed counterpart to `shared_cpu_list`; both represent same topology.
- **Risks/study notes:** Endianness/word-order interpretation errors can silently mis-map CPUs if parser assumptions differ.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/size`

- **Purpose:** Declares cache capacity (`1024K`).
- **Important symbol/config:** `size=1024K` (1 MiB).
- **Dependencies & integration:** Must match derived geometry and is emitted into capabilities output.
- **Risks/study notes:** Unit parsing (`K`) should remain explicit in tests to avoid KB/KiB ambiguity bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/type`

- **Purpose:** Cache type classification (`Unified`).
- **Important symbol/config:** `type=Unified` means instruction+data unified cache.
- **Dependencies & integration:** Along with `level`, determines how libvirt reports cache characteristics.
- **Risks/study notes:** Type mismatches (Instruction/Data/Unified) can alter scheduling/feature interpretation downstream.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/uevent`

- **Purpose:** Placeholder for kernel uevent metadata; empty in this fixture.
- **Important symbol/config:** Empty content.
- **Dependencies & integration:** Usually non-essential for cache capability extraction in this test path.
- **Risks/study notes:** Good negative case: ensures parser tolerates absent/empty ancillary sysfs files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/cache/index2/ways_of_associativity`

- **Purpose:** Records associativity (`8` ways).
- **Important symbol/config:** `ways_of_associativity=8`.
- **Dependencies & integration:** Final geometry component with sets/line size/partition; consistent with `size=1024K`.
- **Risks/study notes:** Associativity parsing often treats special values (e.g., fully associative) differently; this fixture covers a normal finite-way case.

