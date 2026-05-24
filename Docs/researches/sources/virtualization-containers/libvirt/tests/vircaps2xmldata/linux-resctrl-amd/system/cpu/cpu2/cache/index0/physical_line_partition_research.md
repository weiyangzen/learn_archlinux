# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/physical_line_partition

Source group: `group-030138-e89804e0401b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/coherency_line_size`
- **Purpose:** Sysfs fixture value for cache line size of CPU2 `index0` cache.
- **Important symbol/config:** `64` (bytes), matching typical x86 L1D line size.
- **Dependencies:** Consumed by libvirt capability parsing logic that reads Linux cache topology from sysfs-like trees.
- **Integration role:** Helps test expected cache geometry in `vircaps2xml` output generation.
- **Risks/study notes:** Unit mismatch risk if parser assumes bits/words; verify parser treats this as bytes.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/id`
- **Purpose:** Cache ID for this cache instance in fixture topology.
- **Important symbol/config:** `2`.
- **Dependencies:** Used alongside `level`, `type`, and sharing fields to identify/cache-map entries.
- **Integration role:** Contributes to stable cache object identity in generated capabilities XML.
- **Risks/study notes:** IDs are platform-dependent; tests should avoid overfitting assumptions about global numbering semantics.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Interpreted jointly with `type=Data` and `size=32K`.
- **Integration role:** Drives L1 vs higher-level cache classification in output.
- **Risks/study notes:** Misread as zero-based level would break topology interpretation.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/number_of_sets`
- **Purpose:** Encodes number of cache sets.
- **Important symbol/config:** `64`.
- **Dependencies:** Works with `coherency_line_size`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Allows derived size checks (`64 sets * 8 ways * 64B * 1 = 32KiB`).
- **Risks/study notes:** Good consistency anchor; parser/test should tolerate string-to-int conversion robustly.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/physical_line_partition`
- **Purpose:** Physical line partition count in cache geometry.
- **Important symbol/config:** `1`.
- **Dependencies:** Part of Linux cache attribute set used for computed capacity validation.
- **Integration role:** Ensures complete sysfs cache model for fixture realism.
- **Risks/study notes:** Often constant on common CPUs; easy to ignore accidentally in parsers.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `2,34`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Captures SMT sibling sharing for this L1D cache in test topology.
- **Risks/study notes:** Parser must handle list syntax and possible ranges on other fixtures.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask-form CPU sharing map.
- **Important symbol/config:** `00000004,00000004`.
- **Dependencies:** Correlates with `shared_cpu_list` and CPU numbering width.
- **Integration role:** Tests mask parsing path in addition to list parsing.
- **Risks/study notes:** Endianness/chunk-order interpretation can be error-prone; cross-check against list is essential.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/size`
- **Purpose:** Cache capacity string.
- **Important symbol/config:** `32K`.
- **Dependencies:** Must be coherent with computed geometry from sets/ways/line size.
- **Integration role:** Direct input for XML-reported cache size.
- **Risks/study notes:** Suffix parsing (`K`) may vary (`KB`, `KiB`) across systems; parser normalization matters.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Data` (L1D).
- **Dependencies:** Interacts with `level` and sibling index entries (likely separate instruction/unified caches).
- **Integration role:** Determines semantic label in capabilities output.
- **Risks/study notes:** Case-sensitive parsing can cause silent mismatches if code expects canonical tokens.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Important symbol/config:** Empty content.
- **Dependencies:** Usually optional for cache topology parsing.
- **Integration role:** Verifies parser behavior when non-essential sysfs file is present but empty.
- **Risks/study notes:** Empty-file handling should avoid false errors or null dereference paths.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index0/ways_of_associativity`
- **Purpose:** Associativity metadata for cache.
- **Important symbol/config:** `8` ways.
- **Dependencies:** Combined with sets/line size/partition for geometry consistency.
- **Integration role:** Supports accurate cache characteristic reporting and internal validation.
- **Risks/study notes:** Some systems expose special values (e.g., fully associative markers); parser should handle non-standard cases beyond this fixture.

