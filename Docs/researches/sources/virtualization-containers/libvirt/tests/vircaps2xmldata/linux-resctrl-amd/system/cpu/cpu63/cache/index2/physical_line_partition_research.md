# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/physical_line_partition

Source group: `group-030476-1213a7d5a847`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/coherency_line_size`
- **Purpose:** Captures sysfs cache attribute for L2 cache line size on `cpu63`.
- **Important value:** `64` (bytes), a standard cache line width.
- **Dependencies/integration:** Used with sets/ways/size fields to model cache topology in libvirt `vircaps2xml` test fixtures.
- **Risks/study notes:** Parser should treat as integer bytes; unit assumptions must stay consistent across architectures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/id`
- **Purpose:** Cache instance identifier for this cache object.
- **Important value:** `43`.
- **Dependencies/integration:** Helps distinguish cache objects across CPUs/indices when reconstructing topology.
- **Risks/study notes:** `id` is platform/kernel-enumeration dependent; tests should avoid assuming global semantic meaning beyond identity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/level`
- **Purpose:** Cache hierarchy level for `index2`.
- **Important value:** `2` (L2 cache).
- **Dependencies/integration:** Combined with `type`, `size`, and sharing info to emit capability XML cache descriptors.
- **Risks/study notes:** `indexN` does not universally equal cache level; code should trust `level` field, not directory index alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/number_of_sets`
- **Purpose:** Number of cache sets for this L2 instance.
- **Important value:** `2048`.
- **Dependencies/integration:** Used with line size and associativity for capacity/geometry checks.
- **Risks/study notes:** Keep numeric parsing strict; malformed values would break derived-size validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor for cache geometry.
- **Important value:** `1`.
- **Dependencies/integration:** Part of standard Linux cache size formula inputs.
- **Risks/study notes:** Often `1`; still should not be hardcoded because some platforms may differ.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L2 cache.
- **Important value:** `31,63`.
- **Dependencies/integration:** Critical for topology sharing relationships in generated capability data.
- **Risks/study notes:** Non-contiguous list format must parse correctly; implies this L2 is shared by exactly these two logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `80000000,80000000`.
- **Dependencies/integration:** Machine-friendly companion to `shared_cpu_list`; should represent same CPU set.
- **Risks/study notes:** Endianness/chunk-order handling is easy to get wrong; here it corresponds to CPUs `31` and `63`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/size`
- **Purpose:** Advertised L2 cache size.
- **Important value:** `1024K` (1 MiB).
- **Dependencies/integration:** Display/input value for capability XML; should align with derived geometry.
- **Risks/study notes:** Unit suffix parsing required. Cross-check: `64 * 2048 * 8 * 1 = 1,048,576` bytes, matching `1024K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/type`
- **Purpose:** Cache functional type.
- **Important value:** `Unified` (instructions + data).
- **Dependencies/integration:** Affects emitted cache classification in capabilities output.
- **Risks/study notes:** Parser should support expected kernel strings (`Data`, `Instruction`, `Unified`) without case-fragility.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/uevent`
- **Purpose:** Optional uevent metadata file from sysfs cache entry.
- **Important value:** Empty content.
- **Dependencies/integration:** Typically ignored for topology math; present for fixture completeness.
- **Risks/study notes:** Empty file must be handled gracefully (no parse failure, no false missing-file error).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index2/ways_of_associativity`
- **Purpose:** Associativity (ways) of this L2 cache.
- **Important value:** `8` (8-way set associative).
- **Dependencies/integration:** Used with sets and line size for capacity derivation/validation.
- **Risks/study notes:** Treat as numeric; special values (on other systems) may require defensive handling.

