# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/physical_line_partition

Source group: `group-030854-a5e9df40a83c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/coherency_line_size`
- **Purpose:** Sysfs cache attribute for L3 line size.
- **Important value:** `64` bytes, a standard cache-line width.
- **Dependencies/Integration:** Combined with `number_of_sets` and `ways_of_associativity` when tools derive cache capacity/geometry.
- **Risks/Study notes:** If line size mismatches other geometry fields, parsers/tests may compute inconsistent cache size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs.
- **Important value:** `0` (likely first/only L3 cache ID in this fixture view).
- **Dependencies/Integration:** Used with sharing fields (`shared_cpu_list`, `shared_cpu_map`) to group CPUs by cache domain.
- **Risks/Study notes:** ID uniqueness is assumed by many consumers; duplicate/misaligned IDs can break topology grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/level`
- **Purpose:** Indicates cache hierarchy level.
- **Important value:** `3` => L3 cache.
- **Dependencies/Integration:** Interpreted together with `type` and size/geometry fields when emitting capability XML.
- **Risks/Study notes:** Wrong level would misclassify cache in topology output and resctrl-relevant capability reporting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/number_of_sets`
- **Purpose:** Cache geometry field (set count).
- **Important value:** `32768`.
- **Dependencies/Integration:** Works with line size and associativity to imply capacity.
- **Risks/Study notes:** Consistency check: `32768 * 64 * 15 = 30,720 KiB`, matching `size=30720K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/physical_line_partition`
- **Purpose:** Sysfs partitioning factor for physical cache lines.
- **Important value:** `1` (no extra partition multiplier).
- **Dependencies/Integration:** Included in generic cache-geometry interpretation.
- **Risks/Study notes:** Non-`1` values are rarer and can expose parser assumptions; good edge-case candidate in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** Even CPUs `0..46` (`0,2,4,...,46`), 24 logical CPUs.
- **Dependencies/Integration:** Cross-check target for `shared_cpu_map`; used to build cache-sharing topology.
- **Risks/Study notes:** List/map divergence is a common parsing pitfall; ordering and range parsing should be validated.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPU sharing domain.
- **Important value:** `5555,55555555` (hex-mask style with alternating bits, consistent with even-CPU sharing pattern).
- **Dependencies/Integration:** Machine-oriented equivalent of `shared_cpu_list`; parser must handle multiword masks.
- **Risks/Study notes:** Endianness/word-splitting interpretation can be error-prone across implementations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/size`
- **Purpose:** Reported cache capacity.
- **Important value:** `30720K` (30 MiB L3).
- **Dependencies/Integration:** Should align with geometry fields; exposed in generated capability data.
- **Risks/Study notes:** Unit parsing (`K`) must be consistent; avoid decimal/binary unit confusion in conversion code.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified` (instruction + data).
- **Dependencies/Integration:** Affects how consumers label cache nodes in topology/capabilities.
- **Risks/Study notes:** Non-unified values (`Data`, `Instruction`) should be tested separately to prevent over-assumption.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/uevent`
- **Purpose:** Optional kernel uevent metadata node.
- **Important value:** Empty content in this fixture.
- **Dependencies/Integration:** Usually ignored for cache sizing/topology, but presence is part of realistic sysfs tree shape.
- **Risks/Study notes:** Readers should tolerate empty files without treating them as missing-data errors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity (ways).
- **Important value:** `15` ways.
- **Dependencies/Integration:** Critical geometry input with sets and line size; matches reported size in this fixture.
- **Risks/Study notes:** Non-power-of-two associativity (15) is valid and important for parser robustness; avoid assumptions of 8/16-way only.

