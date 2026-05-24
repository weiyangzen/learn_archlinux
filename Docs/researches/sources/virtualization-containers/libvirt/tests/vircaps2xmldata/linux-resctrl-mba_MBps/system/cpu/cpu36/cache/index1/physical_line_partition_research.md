# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/physical_line_partition

Source group: `group-030740-41b1105b88ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for `cpu36/cache/index1`.
- **Important value:** `64` (bytes), used to derive cache geometry.
- **Dependencies/Integration:** Consumed by libvirt `vircaps2xml` test input parsing of `/sys/devices/system/cpu/.../cache/...`.
- **Risks/Study notes:** Parsers must treat this as numeric bytes (not string with units).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important value:** `11`.
- **Dependencies/Integration:** Helps distinguish cache objects when multiple indices/CPUs are merged into capabilities XML.
- **Risks/Study notes:** ID uniqueness assumptions can be platform-specific; tests should avoid overfitting to a single numbering pattern.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/level`
- **Purpose:** Cache hierarchy level for this index.
- **Important value:** `1` (L1).
- **Dependencies/Integration:** Drives XML cache-level classification.
- **Risks/Study notes:** Must remain numeric; mixing with `type` is required to know L1D vs L1I.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/number_of_sets`
- **Purpose:** Cache geometry field.
- **Important value:** `64` sets.
- **Dependencies/Integration:** Combined with line size, ways, partitions for capacity consistency checks.
- **Risks/Study notes:** Geometry values are plain integers; parsers should not require recomputed size match in all environments.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/physical_line_partition`
- **Purpose:** Sysfs cache partitioning attribute fixture.
- **Important value:** `1`.
- **Dependencies/Integration:** Part of standard Linux cache metadata set consumed by capability probing/tests.
- **Risks/Study notes:** Easy to ignore in downstream logic; confirm whether libvirt preserves or drops it in XML model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important value:** `12,36`.
- **Dependencies/Integration:** Indicates this cache is shared by CPUs 12 and 36 (likely SMT siblings), informing topology output.
- **Risks/Study notes:** Range/list parsing must handle commas and ranges consistently across fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU scope.
- **Important value:** `0010,00001000`.
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; parser may prefer one representation depending on code path.
- **Risks/Study notes:** Hex-mask segment formatting/endian expectations are common bug sources; keep parsing logic aligned with kernel sysfs conventions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/size`
- **Purpose:** Cache size fixture value.
- **Important value:** `32K`.
- **Dependencies/Integration:** Used in cache capacity reporting in generated capabilities XML.
- **Risks/Study notes:** Unit-suffixed parsing (`K`) must be supported; avoid assuming raw bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/type`
- **Purpose:** Cache type classification.
- **Important value:** `Instruction` (L1I given `level=1`).
- **Dependencies/Integration:** Critical for differentiating I-cache vs D-cache entries in topology/capability output.
- **Risks/Study notes:** String enum matching should be case-sensitive per fixture expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture.
- **Important value:** Empty file.
- **Dependencies/Integration:** Confirms parser/test tolerates absent or empty uevent payload.
- **Risks/Study notes:** Do not treat empty as missing-file error unless explicitly required by the code under test.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Important value:** `8` ways.
- **Dependencies/Integration:** Used with sets/line size/partition in cache characterization.
- **Risks/Study notes:** Numeric parsing should allow typical integer values; avoid hardcoded associativity assumptions.

