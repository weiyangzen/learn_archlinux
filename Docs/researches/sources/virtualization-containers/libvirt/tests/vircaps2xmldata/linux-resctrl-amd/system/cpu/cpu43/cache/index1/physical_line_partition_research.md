# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/physical_line_partition

Source group: `group-030321-3828c53e9a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for CPU43 cache `index1`.
- **Important config/symbols:** `64` (bytes), typical cache line size.
- **Dependencies/integration:** Consumed by libvirt capability parsing tests to model cache geometry in generated caps XML.
- **Risks:** Parser must treat this as numeric bytes (not string-with-unit); wrong handling can skew derived cache calculations.
- **Study notes:** Cross-check with sets/ways/size consistency in sibling files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/id`
- **Purpose:** Cache instance identifier fixture.
- **Important config/symbols:** `27` (cache ID).
- **Dependencies/integration:** Used to correlate shared cache instances across CPUs when building topology.
- **Risks:** Assuming IDs are globally unique or stable across platforms can cause brittle logic.
- **Study notes:** Compare IDs across `shared_cpu_list` peers to confirm grouping behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/level`
- **Purpose:** Encodes cache hierarchy level.
- **Important config/symbols:** `1` (L1 cache).
- **Dependencies/integration:** Drives XML placement/order in cache hierarchy and feature interpretation.
- **Risks:** Off-by-one or string/integer parsing bugs can misclassify cache level.
- **Study notes:** Together with `type=Instruction`, this identifies L1I specifically.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/number_of_sets`
- **Purpose:** Cache set count fixture.
- **Important config/symbols:** `64` sets.
- **Dependencies/integration:** Part of cache size/shape validation by parser and tests.
- **Risks:** Treated as optional/ignored may hide topology regressions.
- **Study notes:** `64 sets * 8 ways * 64B line * partition 1 = 32KiB`, matching `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/physical_line_partition`
- **Purpose:** Physical line partitioning factor.
- **Important config/symbols:** `1` (no extra partitioning factor).
- **Dependencies/integration:** Included in derived cache-capacity math and fidelity of reported cache parameters.
- **Risks:** If parser hardcodes `1`, non-1 systems could be misrepresented.
- **Study notes:** Keep this in geometry checks; it is easy to overlook.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config/symbols:** `11,43`.
- **Dependencies/integration:** Used to model cache sharing domains (likely SMT/thread siblings here).
- **Risks:** CSV parsing and ordering assumptions can break cross-CPU matching.
- **Study notes:** Validate consistency with `shared_cpu_map`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of sharing domain.
- **Important config/symbols:** `00000800,00000800` (two 32-bit chunks; bit 11 set in each chunk).
- **Dependencies/integration:** Parser must decode Linux cpumask format to same domain as `shared_cpu_list`.
- **Risks:** Endianness/chunk-order mistakes can map wrong CPUs.
- **Study notes:** This mask aligns with CPUs `11` and `43` (`43 = 32 + 11`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/size`
- **Purpose:** Reported cache capacity fixture.
- **Important config/symbols:** `32K`.
- **Dependencies/integration:** Unit-bearing string consumed by parser; appears in generated capability output.
- **Risks:** Unit parsing (`K` vs KiB semantics) can cause subtle mismatches in assertions.
- **Study notes:** Geometry files imply 32KiB, so this is internally consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/type`
- **Purpose:** Cache type classification.
- **Important config/symbols:** `Instruction`.
- **Dependencies/integration:** Distinguishes I-cache vs D-cache/unified in capability XML and topology logic.
- **Risks:** Case-sensitive parsing or enum mapping bugs can mislabel cache type.
- **Study notes:** Combined with `level=1` indicates L1 instruction cache entry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/uevent`
- **Purpose:** Sysfs `uevent` fixture placeholder for this cache node.
- **Important config/symbols:** Empty content.
- **Dependencies/integration:** Ensures test parser tolerates missing/empty non-essential sysfs attributes.
- **Risks:** Code that assumes non-empty files may fail unexpectedly.
- **Study notes:** Good negative/edge input for robustness tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity fixture.
- **Important config/symbols:** `8` ways.
- **Dependencies/integration:** Used with sets/line size/partition for cache geometry reporting.
- **Risks:** Mishandling numeric conversion can break size consistency checks.
- **Study notes:** Confirms conventional L1I shape in this AMD fixture (`8-way`, `32K`).

