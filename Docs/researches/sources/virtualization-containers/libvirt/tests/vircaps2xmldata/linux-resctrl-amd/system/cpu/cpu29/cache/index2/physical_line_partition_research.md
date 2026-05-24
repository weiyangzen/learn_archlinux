# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/physical_line_partition

Source group: `group-030210-fc387c8e9c34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/coherency_line_size`
- **Purpose:** Test fixture for cache line size in bytes for `cpu29/cache/index2`.
- **Key config/symbol:** `64` (bytes).
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Helps libvirt validate cache geometry and XML capability output.
- **Risks/study notes:** Unit mistakes (bytes vs bits) would skew computed cache characteristics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Key config/symbol:** `41`.
- **Dependencies:** Correlated with cache `level/type/shared_cpu_*` fields, not usually used alone.
- **Integration role:** Supports stable cache object identification in topology parsing.
- **Risks/study notes:** IDs are platform/kernel-specific; avoid assuming global meaning beyond this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config/symbol:** `2` (L2).
- **Dependencies:** Must remain coherent with `size`, `type`, and sharing info.
- **Integration role:** Drives level-tagged cache entries in generated capabilities XML.
- **Risks/study notes:** Mislabeling level causes incorrect guest/host cache topology representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/number_of_sets`
- **Purpose:** Defines set count for this cache.
- **Key config/symbol:** `2048`.
- **Dependencies:** Used with line size (`64`), associativity (`8`), partition (`1`) to match `size`.
- **Integration role:** Enables geometry consistency checks in parser behavior.
- **Risks/study notes:** Cross-check: `2048*64*8*1 = 1,048,576` bytes (`1024K`), so fixture is internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor in cache geometry.
- **Key config/symbol:** `1`.
- **Dependencies:** Multiplier in cache-size derivation formula with sets/line/ways.
- **Integration role:** Confirms parser handles explicit partition values.
- **Risks/study notes:** Non-1 values are edge cases; this fixture covers the common case only.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config/symbol:** `29,61`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Used to build cache-sharing topology in capabilities output.
- **Risks/study notes:** List/map mismatch would indicate fixture or parser inconsistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs.
- **Key config/symbol:** `20000000,20000000` (comma-separated mask chunks).
- **Dependencies:** Must represent same CPUs as `shared_cpu_list` (`29,61`).
- **Integration role:** Exercises parser support for kernel cpumap encoding format.
- **Risks/study notes:** Bit ordering/chunk interpretation bugs are a common parser failure mode.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/size`
- **Purpose:** Declared cache capacity string from sysfs.
- **Key config/symbol:** `1024K`.
- **Dependencies:** Should match derived geometry from sets/ways/line/partition.
- **Integration role:** Directly emitted/normalized in capabilities cache description.
- **Risks/study notes:** Parser must handle unit suffixes correctly (`K` here).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/type`
- **Purpose:** Cache type classification.
- **Key config/symbol:** `Unified`.
- **Dependencies:** Interpreted with `level`; affects semantic labeling of L2 cache.
- **Integration role:** Ensures generated XML marks cache as unified vs instruction/data-only.
- **Risks/study notes:** String normalization/case handling matters in cross-platform fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file.
- **Key config/symbol:** Empty content.
- **Dependencies:** Typically optional for cache topology extraction.
- **Integration role:** Validates parser robustness when non-essential sysfs files are empty.
- **Risks/study notes:** Code should ignore/handle empty uevent without warnings or parse failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Key config/symbol:** `8` (8-way).
- **Dependencies:** Combined with sets/line/partition to verify `size`.
- **Integration role:** Contributes to accurate cache geometry in capabilities conversion tests.
- **Risks/study notes:** Treat as numeric field; parser should reject malformed non-numeric variants.

