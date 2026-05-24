# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/physical_line_partition

Source group: `group-030566-260d2da33749`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size at `cpu13/cache/index2`.
- **Important config:** `64` bytes cache line.
- **Dependencies/Integration:** Consumed by libvirt capability parsing tests (`vircaps2xml`) that emulate Linux `/sys/devices/system/cpu/.../cache/...`.
- **Risks/Study notes:** Must stay consistent with other geometry fields (`sets`, `ways`, `size`) when validating parser behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/id`
- **Purpose:** Cache instance identifier in the test sysfs snapshot.
- **Important config:** `72` (kernel-exposed cache ID).
- **Dependencies/Integration:** Parsed as opaque numeric metadata; used to ensure libvirt handles nontrivial cache IDs.
- **Risks/Study notes:** Treat as platform-specific fixture data, not a stable semantic ordering key.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for `index2`.
- **Important config:** `2` (L2).
- **Dependencies/Integration:** Combined with `type` and sharing info to build cache topology in capabilities XML.
- **Risks/Study notes:** Wrong level would misrepresent topology and could invalidate resctrl-related expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/number_of_sets`
- **Purpose:** Cache geometry component.
- **Important config:** `2048` sets.
- **Dependencies/Integration:** Used with `coherency_line_size` and `ways_of_associativity` to imply total cache size.
- **Risks/Study notes:** Cross-check: `64 * 2048 * 16 = 2,097,152` bytes, matching `size=2048K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/physical_line_partition`
- **Purpose:** Sysfs-reported physical line partition count.
- **Important config:** `1`.
- **Dependencies/Integration:** Part of cache attribute completeness in fixture-driven parsing.
- **Risks/Study notes:** Usually `1`; parser should not over-assume richer partitioning unless provided.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important config:** `13,37`.
- **Dependencies/Integration:** Correlates cache sharing topology; should align with `shared_cpu_map`.
- **Risks/Study notes:** Inconsistency with bitmap/map fields would indicate broken fixture or parser mismatch.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/shared_cpu_map`
- **Purpose:** Bitmap form of CPUs sharing the cache.
- **Important config:** `0020,00002000`.
- **Dependencies/Integration:** Alternative encoding to `shared_cpu_list`; tests parser support for kernel cpumap formatting.
- **Risks/Study notes:** Endianness/chunk parsing bugs are common here; list/map parity is key validation target.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/size`
- **Purpose:** Cache capacity field in fixture.
- **Important config:** `2048K` (2 MiB).
- **Dependencies/Integration:** Central value for emitted cache descriptors in capabilities XML.
- **Risks/Study notes:** Must remain numerically consistent with line size, sets, and associativity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important config:** `Unified`.
- **Dependencies/Integration:** Affects how libvirt represents instruction/data cache distinctions in capabilities output.
- **Risks/Study notes:** Mislabeling (`Data`/`Instruction` vs `Unified`) changes topology semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs snapshot.
- **Important config:** Empty content.
- **Dependencies/Integration:** Ensures test coverage for optional/empty sysfs files during traversal.
- **Risks/Study notes:** Parser should tolerate empty files without treating them as missing-data failures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity field.
- **Important config:** `16` ways.
- **Dependencies/Integration:** Works with `line_size` and `number_of_sets` to define cache geometry in tests.
- **Risks/Study notes:** Geometry sanity check against `size` is important to catch fixture drift.

