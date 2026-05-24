# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/physical_line_partition

Source group: `group-030147-8c60c8ad222e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu20` cache `index2`.
- **Important config:** `64` bytes line size.
- **Dependencies:** Linux sysfs cache topology (`/sys/devices/system/cpu/.../cache/index2/*`).
- **Integration role:** Used by libvirt test fixtures to emulate host cache attributes during `vircaps2xml` capability conversion.
- **Risks:** Wrong line size would skew derived cache geometry and guest tuning decisions.
- **Study notes:** Matches typical x86 cache line size; consistent with other geometry fields in this group.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/id`
- **Purpose:** Identifies this cache instance in kernel topology export.
- **Important config:** `48`.
- **Dependencies:** Kernel-assigned cache ID semantics.
- **Integration role:** Helps distinguish cache objects when building capability XML from sysfs.
- **Risks:** ID meaning is platform/kernel dependent; treat as opaque identifier.
- **Study notes:** Do not assume ordering or stability across machines/kernels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config:** `2` (L2).
- **Dependencies:** Kernel CPU cache enumeration.
- **Integration role:** Drives XML placement of this cache as L2, affecting topology interpretation.
- **Risks:** Mislabeling level changes scheduling/tuning logic in consumers.
- **Study notes:** Coherent with `size=1024K` and `ways=8` for an L2 profile.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/number_of_sets`
- **Purpose:** Exposes set count for cache geometry.
- **Important config:** `2048`.
- **Dependencies:** Kernel-reported cache parameters.
- **Integration role:** Combined with line size and associativity to validate/derive cache size.
- **Risks:** Inconsistency here causes impossible geometry and test fixture drift.
- **Study notes:** With line size 64 and ways 8, yields 1,048,576 bytes (matches `1024K`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/physical_line_partition`
- **Purpose:** Reports physical partitions per line.
- **Important config:** `1`.
- **Dependencies:** Sysfs cache metadata.
- **Integration role:** Part of full cache geometry model in capability parsing.
- **Risks:** Rarely discussed field; parser assumptions may ignore or mishandle non-`1` values.
- **Study notes:** Here it is neutral (no extra partitioning effect).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPUs sharing this cache.
- **Important config:** `20,52`.
- **Dependencies:** SMT/core topology exported by kernel.
- **Integration role:** Indicates cache sharing domain for topology/capabilities output.
- **Risks:** Parsing list/ranges incorrectly can corrupt sibling relationships.
- **Study notes:** Suggests this L2 is shared by two logical CPUs (likely thread siblings).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU set.
- **Important config:** `00100000,00100000`.
- **Dependencies:** Kernel cpumap formatting rules.
- **Integration role:** Machine-parsable sibling map; should agree with `shared_cpu_list`.
- **Risks:** Endianness/chunk-order misunderstandings are common when decoding cpumasks.
- **Study notes:** Appears consistent with CPUs 20 and 52 being set across two 32-bit chunks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/size`
- **Purpose:** Total cache capacity.
- **Important config:** `1024K`.
- **Dependencies:** Kernel size string formatting (`K` suffix).
- **Integration role:** Directly consumed for capability reporting and validation of cache geometry.
- **Risks:** Unit parsing bugs (`K` vs KiB assumptions) can cause subtle mismatches.
- **Study notes:** Numerically consistent with sets/ways/line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/type`
- **Purpose:** Cache data/instruction behavior classification.
- **Important config:** `Unified`.
- **Dependencies:** Sysfs type export (`Data`, `Instruction`, `Unified`).
- **Integration role:** Determines how cache is represented in topology XML and scheduling heuristics.
- **Risks:** Misclassification changes model semantics for consumers.
- **Study notes:** Fits expected L2 on many AMD/x86 systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs snapshot.
- **Important config:** Empty content.
- **Dependencies:** Kernel may leave this empty for cache entries.
- **Integration role:** Presence tests parser robustness against empty optional files.
- **Risks:** Code that assumes non-empty file may fail in fixtures like this.
- **Study notes:** Valuable negative-case input for test stability.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity value.
- **Important config:** `8` ways.
- **Dependencies:** Kernel cache metadata.
- **Integration role:** Used with sets and line size to verify/derive cache size in capabilities.
- **Risks:** Parsing as string vs integer or mishandling special values (`0`, `fully associative`) can break generality.
- **Study notes:** Here it is a normal finite associativity; consistent with `1024K` total size.

