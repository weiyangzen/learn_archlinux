# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/physical_line_partition

Source group: `group-030581-26ce7ba28b70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/coherency_line_size`
- **Purpose:** Fixture for sysfs cache attribute `coherency_line_size` at CPU15 L3 cache index.
- **Important value:** `64` bytes (cache line granularity used by topology/capability logic).
- **Dependencies:** Parsed together with other `index3/*` files by libvirt test input emulating Linux `/sys/devices/system/cpu/...`.
- **Integration role:** Helps `vircaps2xml` reproduce host cache metadata in generated capabilities XML.
- **Risks:** Unit mismatch bugs (bytes vs bits) or treating numeric text as missing when whitespace handling is wrong.
- **Study notes:** Cross-check with `ways_of_associativity`, `number_of_sets`, and `size` for consistency checks in parser behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important value:** `1` (likely shared cache ID across a CPU group).
- **Dependencies:** Meaningful only with `shared_cpu_list/map` and `level/type`.
- **Integration role:** Lets tests verify cache grouping/identity mapping into capabilities.
- **Risks:** Assuming IDs are globally unique per host rather than per-level/per-domain.
- **Study notes:** Compare IDs across sibling CPU fixtures to confirm expected sharing model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this index entry.
- **Important value:** `3` (L3).
- **Dependencies:** Interpreted with `type=Unified` and sharing files.
- **Integration role:** Drives XML topology placement (L3 vs L1/L2 semantics).
- **Risks:** Hard-coding index number to level instead of reading this file directly.
- **Study notes:** Ensure parser treats level as integer and does not infer from directory name only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/number_of_sets`
- **Purpose:** Cache geometry attribute in fixture.
- **Important value:** `32768` sets.
- **Dependencies:** Geometry interpretation depends on line size and associativity.
- **Integration role:** Supports complete cache descriptor extraction for capability reporting.
- **Risks:** Overflow/typing issues in small integer types; inconsistent geometry not validated.
- **Study notes:** Useful for derived-size sanity checks against `size` if code performs them.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache partitioning attribute fixture.
- **Important value:** `1` (no extra physical partition factor).
- **Dependencies:** Combined with other geometry fields for full cache math.
- **Integration role:** Ensures parser handles lesser-used cache attributes, not just size/level/type.
- **Risks:** Ignoring this field may be acceptable for XML output, but parser robustness can regress.
- **Study notes:** Keep as coverage for uncommon-but-valid sysfs keys.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `1,3,5,...,47` (odd CPUs in range shown).
- **Dependencies:** Should correspond to `shared_cpu_map` bitmap.
- **Integration role:** Tests CPU-cache sharing topology extraction used in capabilities.
- **Risks:** Parser bugs with long comma lists, ordering assumptions, or sparse/NUMA-like layouts.
- **Study notes:** Good case for validating list parsing and affinity normalization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/shared_cpu_map`
- **Purpose:** Bitmap-form CPU sharing mask companion to `shared_cpu_list`.
- **Important value:** `aaaa,aaaaaaaa` (hex mask format with comma-separated groups).
- **Dependencies:** Must stay logically aligned with `shared_cpu_list`.
- **Integration role:** Exercises parser path that prefers/accepts cpumap-style masks.
- **Risks:** Endianness/bit-order interpretation mistakes; mishandling comma-separated chunks.
- **Study notes:** Verify whether code consumes list, map, or both; this fixture can reveal precedence rules.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/size`
- **Purpose:** Cache capacity attribute fixture.
- **Important value:** `30720K` (string with unit suffix).
- **Dependencies:** Requires unit-aware parsing; relates to geometry files.
- **Integration role:** Feeds reported cache size in generated capabilities XML.
- **Risks:** Unit parsing errors (`K` handling), string-to-number conversion failures, locale assumptions.
- **Study notes:** Confirm parser supports sysfs suffix style rather than plain bytes only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/type`
- **Purpose:** Cache type classification fixture.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted jointly with `level`.
- **Integration role:** Affects capability semantics (unified vs instruction/data split).
- **Risks:** Case-sensitive matching regressions or unsupported enum values.
- **Study notes:** Ensure enum mapping is resilient to expected Linux sysfs vocabulary.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` entry in fixture tree.
- **Important value:** Empty content.
- **Dependencies:** Usually not needed for cache topology parsing.
- **Integration role:** Confirms parser/test harness tolerates present-but-empty files.
- **Risks:** Code that assumes non-empty reads may treat this as error and fail fixture ingestion.
- **Study notes:** Keep as negative/edge-case coverage for robust file reading.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity attribute fixture.
- **Important value:** `15` ways.
- **Dependencies:** Interacts with sets/line size/partition for geometry interpretation.
- **Integration role:** Completes cache descriptor dataset used by capability conversion tests.
- **Risks:** Misparsing as boolean/special value (some systems use strings like `0` or `fully` in other contexts).
- **Study notes:** Validate integer parsing and optional consistency checks with `size`.

