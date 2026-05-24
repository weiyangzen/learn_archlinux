# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/physical_line_partition

Source group: `group-030084-78dff3674f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for CPU12 `index2` cache in this sysfs fixture.
- **Important value:** `64` bytes; core cache geometry input used in capacity/feature derivation.
- **Dependencies/Integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` by capability parsing logic.
- **Risks/Study notes:** Unit is implicit (bytes). Parsers must treat it as numeric text, trim newline, and avoid locale assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/id`
- **Purpose:** Provides kernel-exposed cache identifier for this cache instance.
- **Important value:** `8`.
- **Dependencies/Integration:** Typically correlated with other CPUs’ cache entries to detect shared cache objects.
- **Risks/Study notes:** `id` semantics are kernel/sysfs-defined and may not be globally stable across machines; tests should treat as fixture-specific.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2).
- **Dependencies/Integration:** Used to map cache records into capability XML at correct hierarchy depth.
- **Risks/Study notes:** Must be parsed as integer level, not inferred from directory name alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/number_of_sets`
- **Purpose:** Supplies cache set count for geometry.
- **Important value:** `2048`.
- **Dependencies/Integration:** Combined with line size and associativity to validate/derive total cache size.
- **Risks/Study notes:** Large numeric parsing should stay integer-safe; no separators are present.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/physical_line_partition`
- **Purpose:** Exposes physical partition factor in cache geometry.
- **Important value:** `1`.
- **Dependencies/Integration:** Factor in capacity formula: sets × line_size × ways × partition.
- **Risks/Study notes:** Often `1`; parser should not hardcode and must still include it in formula.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/shared_cpu_list`
- **Purpose:** Lists CPUs sharing this cache.
- **Important value:** `12,44`.
- **Dependencies/Integration:** Used to build cache-sharing topology (likely thread siblings sharing L2 on this fixture).
- **Risks/Study notes:** Format is list/range style in sysfs generally; parser should support both commas and ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU membership.
- **Important value:** `00001000,00001000`.
- **Dependencies/Integration:** Alternate topology representation to cross-check `shared_cpu_list`.
- **Risks/Study notes:** Comma-separated mask chunks require endianness/chunk-order aware parsing if decoded.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/size`
- **Purpose:** Human-readable cache capacity string.
- **Important value:** `1024K` (1 MiB).
- **Dependencies/Integration:** May be parsed directly or validated against geometric fields.
- **Risks/Study notes:** Suffix-based parsing (`K/M`) is required; here it matches geometry (2048×64×8×1 = 1,048,576 bytes).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Affects emitted cache capability semantics (instruction/data split vs unified).
- **Risks/Study notes:** String enum handling should be case/whitespace robust but not over-permissive.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important value:** Empty content.
- **Dependencies/Integration:** Usually non-essential for cache capability extraction in this test.
- **Risks/Study notes:** Important negative case: parser must tolerate empty files without treating as read failure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu12/cache/index2/ways_of_associativity`
- **Purpose:** Associativity value for cache geometry.
- **Important value:** `8` ways.
- **Dependencies/Integration:** Core input for size validation and topology characterization.
- **Risks/Study notes:** Should be numeric parse; together with other fields confirms this fixture models an 8-way 1 MiB unified L2 shared by CPUs 12/44.

