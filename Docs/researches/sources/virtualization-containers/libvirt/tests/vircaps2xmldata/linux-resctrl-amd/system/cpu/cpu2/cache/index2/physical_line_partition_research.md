# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/physical_line_partition

Source group: `group-030140-123c94256035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/coherency_line_size`
- **Purpose:** Sysfs fixture value for cache line size used by libvirt capability parsing tests.
- **Important value:** `64` (bytes).
- **Dependencies/Integration:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry handling.
- **Risks:** Unit assumptions (bytes) must match parser logic; wrong unit conversion would corrupt derived cache size checks.
- **Study notes:** Consistent with typical x86 L2/L3 line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/id`
- **Purpose:** Cache instance identifier in the synthetic sysfs tree.
- **Important value:** `2`.
- **Dependencies/Integration:** Consumed as metadata for cache indexing/grouping in capability extraction.
- **Risks:** If parser assumes global uniqueness scope differently (per-CPU vs system-wide), grouping bugs may appear.
- **Study notes:** Keep correlation with `index2` path and sibling cache entries.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache object.
- **Important value:** `2` (L2).
- **Dependencies/Integration:** Used in capability XML to classify cache layer; influences resctrl-related topology interpretation.
- **Risks:** Mislabeling level changes semantics of sharing and allocation logic in tests.
- **Study notes:** Cross-check with `type=Unified` and `size=1024K` for expected AMD topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/number_of_sets`
- **Purpose:** Provides cache set count in fixture data.
- **Important value:** `2048`.
- **Dependencies/Integration:** Participates in geometry consistency checks with line size/associativity/partition.
- **Risks:** Parser integer handling or overflow assumptions could break on larger fixtures.
- **Study notes:** With other fields, computes exactly 1 MiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/physical_line_partition`
- **Purpose:** Sysfs cache partition factor.
- **Important value:** `1`.
- **Dependencies/Integration:** Geometry term in Linux cacheinfo model (`sets * ways * line_size * partition`).
- **Risks:** Often constant; easy to ignore accidentally, causing subtle size mismatch on non-`1` systems.
- **Study notes:** Here it is neutral but still important for parser completeness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important value:** `2,34`.
- **Dependencies/Integration:** Compared with `shared_cpu_map`; used to model cache-sharing topology in capabilities output.
- **Risks:** String parsing edge cases (ranges, commas) not exercised heavily here; this case is sparse dual-core sharing.
- **Study notes:** Indicates cross-thread/core pairing across two CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU set.
- **Important value:** `00000004,00000004`.
- **Dependencies/Integration:** Must decode consistently with `shared_cpu_list`; tests parser bitmask endianness/chunk ordering.
- **Risks:** High risk area for off-by-32 and mask-order bugs.
- **Study notes:** Matches CPUs `2` and `34` (bit 2 in each 32-bit segment).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/size`
- **Purpose:** Reported cache capacity string.
- **Important value:** `1024K`.
- **Dependencies/Integration:** Parsed as size-with-suffix; should align with computed geometry.
- **Risks:** Suffix parsing (`K` vs KiB interpretation) can diverge if parser is inconsistent.
- **Study notes:** Geometry check passes: `2048 * 64 * 8 * 1 = 1,048,576 bytes` (= 1024 KiB).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Affects capability XML cache-type labeling and downstream scheduling assumptions.
- **Risks:** Enum/string mapping issues (case sensitivity, unknown types) can break parsing.
- **Study notes:** Unified L2 is common and a good baseline fixture value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent payload in fixture.
- **Important value:** empty content.
- **Dependencies/Integration:** Verifies parser robustness when optional sysfs files are blank/uninformative.
- **Risks:** Code that assumes non-empty reads may fail unexpectedly.
- **Study notes:** Useful negative/neutral test input; keep empty unless test intent changes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity value in fixture.
- **Important value:** `8`.
- **Dependencies/Integration:** Core geometry field alongside sets and line size; feeds size consistency.
- **Risks:** Some platforms expose non-numeric strings (e.g., “fully associative”); this fixture only covers numeric path.
- **Study notes:** Numeric associativity here aligns with computed `1024K` size and L2 expectations.

