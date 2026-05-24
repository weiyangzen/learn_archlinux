# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/physical_line_partition

Source group: `group-030644-067b6b4a2a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache metadata used by `vircaps2xml` tests.
- **Important config/symbol:** `64` bytes cache line size (L3 line granularity).
- **Dependencies:** Interpreted together with `level`, `type`, `number_of_sets`, `ways_of_associativity`.
- **Integration role:** Helps libvirt validate host cache reporting in generated capabilities XML.
- **Risks:** Parser/unit mismatch (bytes vs other units) would corrupt derived cache characteristics.
- **Study notes:** Treat as numeric scalar from Linux cache sysfs; no key/value label in file, only raw payload.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/id`
- **Purpose:** Cache instance identifier for this CPU’s `index3` cache entry.
- **Important config/symbol:** `1` (shared cache ID, not CPU ID).
- **Dependencies:** Correlates with `shared_cpu_list`/`shared_cpu_map` to define sharing domain.
- **Integration role:** Supports topology grouping logic when libvirt reconstructs cache relationships.
- **Risks:** Misreading as per-core unique ID would break cache-sharing topology.
- **Study notes:** In sysfs cache layout, `id` is often used to detect same physical cache across CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/level`
- **Purpose:** Indicates hierarchy level of this cache node.
- **Important config/symbol:** `3` → L3 cache.
- **Dependencies:** Must align with `type=Unified` and large `size` expected for LLC.
- **Integration role:** Drives XML fields that distinguish L1/L2/L3 behavior in capabilities output.
- **Risks:** Off-by-one/incorrect level mapping would misclassify LLC features.
- **Study notes:** `index3` naming is kernel enumeration index; `level` is the authoritative hierarchy indicator.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/number_of_sets`
- **Purpose:** Provides cache geometry component for this cache.
- **Important config/symbol:** `32768` sets.
- **Dependencies:** Used with line size, associativity, partitions for capacity consistency checks.
- **Integration role:** Potentially used by test logic that verifies detailed cache descriptors.
- **Risks:** Integer parsing/overflow bugs in tooling handling large set counts.
- **Study notes:** Raw sysfs scalar; no units.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache partition factor for line allocation.
- **Important config/symbol:** `1` (no additional partition multiplier).
- **Dependencies:** Part of standard cache size formula inputs.
- **Integration role:** Ensures fixture mirrors kernel-exposed cache geometry fields expected by libvirt parsers.
- **Risks:** Often ignored; if parser assumes missing/optional behavior, test realism drops.
- **Study notes:** Keep as numeric text; this field is easy to mishandle due to low visibility.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important config/symbol:** `1,3,5,...,47` (24 logical CPUs, odd-numbered set).
- **Dependencies:** Must correspond to `shared_cpu_map` bitmask and `id`.
- **Integration role:** Critical for validating cache-sharing topology in capability XML and NUMA-like placement logic.
- **Risks:** List parser edge cases (ranges vs explicit lists, commas, ordering).
- **Study notes:** This fixture intentionally uses explicit enumeration, useful for parser robustness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPU sharing domain for same cache.
- **Important config/symbol:** `aaaa,aaaaaaaa` (hex mask pattern matching odd CPUs).
- **Dependencies:** Must match `shared_cpu_list`; parser may choose either source.
- **Integration role:** Exercises bitmask decoding path in host capability discovery.
- **Risks:** Endianness/chunk-order mistakes when converting mask to CPU indices.
- **Study notes:** Comma-separated groups reflect kernel cpumap formatting conventions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/size`
- **Purpose:** Advertised cache capacity for this cache level.
- **Important config/symbol:** `30720K` (unit-suffixed size string).
- **Dependencies:** Should be consistent with geometry fields (`sets`, `ways`, line size, partition).
- **Integration role:** Feeds capacity values in generated capabilities XML.
- **Risks:** Unit parsing ambiguity (`K` vs KiB assumptions) can cause subtle value drift.
- **Study notes:** Fixture checks parser handling of sysfs-style size suffixes, not raw bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/type`
- **Purpose:** Declares cache content type.
- **Important config/symbol:** `Unified` (instruction+data).
- **Dependencies:** Interpreted with `level=3` for LLC characterization.
- **Integration role:** Affects XML semantic labeling of cache type.
- **Risks:** Case-sensitive string handling or enum mapping bugs.
- **Study notes:** Value is canonical Linux sysfs token; keep exact capitalization in fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in cache sysfs directory.
- **Important config/symbol:** Empty content.
- **Dependencies:** None for cache geometry; presence may still be expected by directory walkers.
- **Integration role:** Ensures test tree mirrors real sysfs structure, including possibly unused files.
- **Risks:** Code that assumes non-empty `uevent` may fail; tests should tolerate empty payload.
- **Study notes:** Empty fixture is useful to catch overstrict parsers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Important config/symbol:** `15` ways.
- **Dependencies:** Combined with sets/line size/partition to infer theoretical capacity.
- **Integration role:** Supports detailed cache description paths in capability extraction tests.
- **Risks:** Non-power-of-two associativity can expose assumptions in downstream calculations.
- **Study notes:** Keep as integer text; verify consumers do not hardcode “typical” associativity values.

