# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index0/physical_line_partition

Source group: `group-030159-bf2ad127ea38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cpu22/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache coherency line size for CPU22 `index0`.
- **Important symbol/config:** `64` (bytes implied by Linux cache sysfs conventions).
- **Dependencies:** Consumed by libvirt test parsing that mirrors `/sys/devices/system/cpu/.../cache/index*/`.
- **Integration role:** Helps `vircaps2xml` derive cache geometry fields for capabilities XML.
- **Risks:** Unit interpretation is implicit; parser bugs could mis-handle bytes vs strings.
- **Study notes:** Cross-check with `size`, `number_of_sets`, `ways_of_associativity` for internal consistency.

### `.../cpu22/cache/index0/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important symbol/config:** `50`.
- **Dependencies:** Linux kernel sysfs cache ID semantics; libvirt parser should treat as metadata, not topology truth alone.
- **Integration role:** Distinguishes this cache object from other cache entries in generated capability data.
- **Risks:** IDs are platform/kernel dependent; brittle assumptions in tests can break across fixture updates.
- **Study notes:** Verify whether libvirt uses this directly in XML or only for internal matching.

### `.../cpu22/cache/index0/level`
- **Purpose:** Declares cache hierarchy level for this cache node.
- **Important symbol/config:** `1` (L1).
- **Dependencies:** Interpreted together with `type` (`Data`) and sharing fields.
- **Integration role:** Drives correct XML labeling of cache level.
- **Risks:** Mis-parse here causes major topology misreporting (L1 vs L2/L3).
- **Study notes:** Confirm parser accepts numeric string and handles missing/new levels robustly.

### `.../cpu22/cache/index0/number_of_sets`
- **Purpose:** Set count for this cache geometry.
- **Important symbol/config:** `64`.
- **Dependencies:** Meaningful only with line size and associativity.
- **Integration role:** Used to reconstruct/validate cache capacity characteristics.
- **Risks:** If treated independently, can produce inconsistent derived size.
- **Study notes:** With `64 sets * 8 ways * 64B * 1 partition = 32KiB`, matches `size`.

### `.../cpu22/cache/index0/physical_line_partition`
- **Purpose:** Physical line partition factor in cache geometry.
- **Important symbol/config:** `1`.
- **Dependencies:** Part of Linux cache sizing formula inputs.
- **Integration role:** Needed for complete geometry representation and potential capacity calculation.
- **Risks:** Often overlooked because commonly `1`; parser may hardcode and fail on other values.
- **Study notes:** Keep explicit in fixtures to guard against hidden assumptions.

### `.../cpu22/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `22,54`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Encodes cache sharing topology (likely SMT sibling share for L1D).
- **Risks:** Topology errors if list/map parsing disagree or CPU numbering assumptions differ.
- **Study notes:** Validate bidirectional consistency with bitmask form.

### `.../cpu22/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask representation of CPUs sharing this cache.
- **Important symbol/config:** `00400000,00400000`.
- **Dependencies:** Kernel cpumap formatting rules; must correspond to `shared_cpu_list`.
- **Integration role:** Alternative machine-readable topology input for capability generation.
- **Risks:** Endianness/chunk-order parsing bugs are common in cpumap handling.
- **Study notes:** Ensure parser test coverage includes multi-word masks like this format.

### `.../cpu22/cache/index0/size`
- **Purpose:** Cache capacity string for this cache entry.
- **Important symbol/config:** `32K`.
- **Dependencies:** Must be interpreted with unit suffix; should match geometry fields.
- **Integration role:** User-visible cache size in produced capabilities XML.
- **Risks:** `K` parsing ambiguity (KB vs KiB) if conversion logic is inconsistent.
- **Study notes:** Here it is consistent with geometry-derived 32KiB.

### `.../cpu22/cache/index0/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Data` (L1D, not instruction/unified).
- **Dependencies:** Interacts with `level` and sharing data for full topology meaning.
- **Integration role:** Determines cache category output in libvirt capabilities.
- **Risks:** Case-sensitive parsing or unexpected values from kernels could regress output.
- **Study notes:** Compare handling against other fixture types (`Instruction`, `Unified`).

### `.../cpu22/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs-like fixture.
- **Important symbol/config:** empty content.
- **Dependencies:** Parser should tolerate empty or absent auxiliary files.
- **Integration role:** Likely non-essential for cache topology, but included to mirror sysfs tree completeness.
- **Risks:** Fragile file-reading logic may mis-handle empty files.
- **Study notes:** Good edge case fixture for “present but empty” behavior.

### `.../cpu22/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity for geometry.
- **Important symbol/config:** `8`.
- **Dependencies:** Used with sets, line size, partition to validate size.
- **Integration role:** Contributes to accurate cache description in capabilities conversion.
- **Risks:** Some systems expose special/non-numeric values; parser should not assume strict integer everywhere.
- **Study notes:** Combined geometry remains self-consistent with `32K` L1 Data cache.

