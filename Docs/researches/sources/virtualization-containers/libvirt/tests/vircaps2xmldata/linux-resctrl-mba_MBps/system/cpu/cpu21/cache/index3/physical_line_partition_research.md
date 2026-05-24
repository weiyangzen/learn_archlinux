# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/physical_line_partition

Source group: `group-030630-4d97df964924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of `cpu21` `index3`.
- **Important value:** `64` bytes, a key input for cache-capacity/geometry interpretation.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Helps `vircaps2xml` test logic validate cache topology extraction from Linux-like sysfs trees.
- **Risks/study notes:** Unit assumptions matter (bytes, not bits). Mismatch would break derived-size consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/id`
- **Purpose:** Fixture cache identifier for this cache index.
- **Important value:** `1` (cache ID, not CPU ID).
- **Dependencies:** Interpreted alongside `shared_cpu_list/map` to group CPUs sharing this cache.
- **Integration role:** Supports test coverage for cache-group identity handling in capability conversion.
- **Risks/study notes:** Easy confusion between `id` and directory `index3`; parser must treat them as distinct concepts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/level`
- **Purpose:** Cache hierarchy level fixture.
- **Important value:** `3` (L3 cache).
- **Dependencies:** Read together with `type`, `size`, and sharing fields to model LLC characteristics.
- **Integration role:** Drives expected XML/cache-level classification in tests.
- **Risks/study notes:** Incorrect level mapping would cause wrong topology in generated capabilities.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/number_of_sets`
- **Purpose:** Fixture for cache geometry (`sets`).
- **Important value:** `32768`.
- **Dependencies:** Combined with line size, associativity, and partitions for capacity math.
- **Integration role:** Enables validation of parser behavior on nontrivial L3 geometry.
- **Risks/study notes:** Large integer parsing must be robust; truncation/overflow bugs would corrupt derived cache size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/physical_line_partition`
- **Purpose:** Fixture for physical line partition factor.
- **Important value:** `1`.
- **Dependencies:** Part of standard sysfs cache-size formula inputs.
- **Integration role:** Keeps geometry complete for cache calculations in tests.
- **Risks/study notes:** Often constant on x86; parser still must not hardcode assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** Odd CPUs `1..47`.
- **Dependencies:** Should correspond logically to `shared_cpu_map`.
- **Integration role:** Validates CPU-sharing topology extraction and formatting in capability output.
- **Risks/study notes:** Range/list parsing errors are common; ordering and separator handling should be tested.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask representation of CPUs sharing this cache.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must align semantically with `shared_cpu_list`.
- **Integration role:** Exercises cpumap parsing path (hex mask format) in test conversion logic.
- **Risks/study notes:** Endianness/chunk-width interpretation is easy to get wrong; comma-separated mask segments need careful parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/size`
- **Purpose:** Reported cache size fixture.
- **Important value:** `30720K`.
- **Dependencies:** Cross-checkable against geometry fields.
- **Integration role:** Directly influences expected cache-size value in generated capabilities XML.
- **Risks/study notes:** Suffix parsing (`K`) must be exact. Geometry consistency check: `32768 * 15 * 64 * 1 = 31,457,280 B = 30,720 KiB`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/type`
- **Purpose:** Cache type fixture.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted with `level=3` to classify as unified LLC.
- **Integration role:** Ensures capability output reflects correct cache type taxonomy.
- **Risks/study notes:** String matching should be case/whitespace safe if parser normalizes values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture.
- **Important value:** Empty file.
- **Dependencies:** May be probed by generic sysfs walkers even when unused.
- **Integration role:** Confirms test behavior when optional sysfs files are present but blank.
- **Risks/study notes:** Parser should tolerate empty content without treating it as missing/error unless explicitly required.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index3/ways_of_associativity`
- **Purpose:** Fixture for cache associativity.
- **Important value:** `15` ways.
- **Dependencies:** Used with sets/line size/partition to derive capacity.
- **Integration role:** Part of full cache geometry that `vircaps2xml` tests consume.
- **Risks/study notes:** Non-power-of-two associativity can expose assumptions in parser/math logic.

