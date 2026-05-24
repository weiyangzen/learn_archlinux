# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/physical_line_partition

Source group: `group-030355-a0b77dca0dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/coherency_line_size)
- **Purpose:** Captures the cache line size exposed by Linux sysfs for `cpu48` `cache/index0`.
- **Important value/config:** `64` (bytes), consistent with typical x86 L1D line size.
- **Dependencies:** Read by libvirt test-input parsing that mirrors `/sys/devices/system/cpu/.../cache/...`.
- **Integration role:** Helps derive cache geometry used in capability-to-XML conversion tests.
- **Risks:** Unit assumptions (bytes vs string formatting) could break parser expectations if changed.
- **Study notes:** Cross-check with `size`, `number_of_sets`, and `ways_of_associativity` for consistency.

### FILE 2: [id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/id)
- **Purpose:** Provides kernel-reported cache ID for this cache instance.
- **Important value/config:** `32`.
- **Dependencies:** Consumers must treat it as a topology identifier, not necessarily contiguous per-CPU numbering.
- **Integration role:** Can be used to correlate shared cache instances across CPUs in fixtures.
- **Risks:** Misinterpreting `id` as index ordering can lead to wrong cache grouping.
- **Study notes:** Compare with `shared_cpu_list/map` when validating shared-cache relationships.

### FILE 3: [level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/level)
- **Purpose:** States cache hierarchy level.
- **Important value/config:** `1` (L1 cache).
- **Dependencies:** Interpreted together with `type` to classify as L1D/L1I/unified.
- **Integration role:** Drives capability modeling of per-level cache topology.
- **Risks:** If parser assumes L3-only relevance for resctrl, L1 data may be ignored or mishandled.
- **Study notes:** Here `level=1` + `type=Data` indicates L1D specifically.

### FILE 4: [number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/number_of_sets)
- **Purpose:** Exposes cache set count.
- **Important value/config:** `64`.
- **Dependencies:** Used with line size, partitions, and associativity to validate computed cache size.
- **Integration role:** Contributes to cache geometry checks in test conversion logic.
- **Risks:** Numeric parsing errors (string-to-int) can silently skew geometry.
- **Study notes:** `64 sets * 64B * 1 * 8 ways = 32768B`, matching `32K`.

### FILE 5: [physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/physical_line_partition)
- **Purpose:** Reports physical line partitions per set.
- **Important value/config:** `1`.
- **Dependencies:** Geometry formula component in Linux cache sysfs semantics.
- **Integration role:** Supports accurate reconstructed cache capacity in tests.
- **Risks:** Often constant; code may ignore it and fail on non-`1` platforms.
- **Study notes:** Keep parser generic even if fixture currently uses `1`.

### FILE 6: [shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/shared_cpu_list)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value/config:** `16,48`.
- **Dependencies:** Linux cpulist parsing rules (comma-separated list/ranges).
- **Integration role:** Defines sibling relationship for this cache instance in topology modeling.
- **Risks:** Parser bugs with ranges/large CPU IDs can break shared-cache grouping.
- **Study notes:** Indicates this L1D is shared between logical CPUs 16 and 48 (likely SMT siblings).

### FILE 7: [shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/shared_cpu_map)
- **Purpose:** Bitmap form of CPUs sharing the cache.
- **Important value/config:** `00010000,00010000`.
- **Dependencies:** Requires correct endian/word-order handling for cpumap decoding.
- **Integration role:** Machine-friendly alternative to `shared_cpu_list` for robust topology checks.
- **Risks:** High risk of mis-decoding bit positions across architectures or parser implementations.
- **Study notes:** Should correspond to CPUs in `shared_cpu_list`; discrepancies should fail validation.

### FILE 8: [size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/size)
- **Purpose:** Kernel-reported cache capacity string.
- **Important value/config:** `32K`.
- **Dependencies:** Unit-suffixed parsing (`K`, potentially `M`) in capability conversion code.
- **Integration role:** Direct capacity input for emitted XML/cache descriptors.
- **Risks:** String unit parsing and binary-vs-decimal interpretation mismatches.
- **Study notes:** Consistent with geometry-derived 32 KiB from other fields.

### FILE 9: [type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/type)
- **Purpose:** Specifies cache function.
- **Important value/config:** `Data`.
- **Dependencies:** Canonical enum mapping (`Data`, `Instruction`, `Unified`) in parser.
- **Integration role:** Distinguishes L1D from L1I for topology and feature reporting.
- **Risks:** Case/label mismatches can cause unrecognized type handling paths.
- **Study notes:** Combined with `level=1`, this fixture models L1 data cache for CPU 48.

### FILE 10: [uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/uevent)
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important value/config:** Empty content.
- **Dependencies:** Parser should tolerate empty optional files in sysfs snapshots.
- **Integration role:** Ensures test dataset resembles real sysfs layout even when unused fields are blank.
- **Risks:** Code that assumes non-empty text may fail unexpectedly.
- **Study notes:** Treat as optional/no-op unless specific uevent keys are required by new logic.

### FILE 11: [ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index0/ways_of_associativity)
- **Purpose:** Reports associativity (ways) of this cache.
- **Important value/config:** `8`.
- **Dependencies:** Integer parse and geometry consistency logic.
- **Integration role:** Completes cache-geometry tuple for capability generation tests.
- **Risks:** Some platforms may report special values (e.g., fully associative markers); parser must handle variants.
- **Study notes:** With other fields, confirms a typical `32K`, 8-way L1D cache profile.

