# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index2/physical_line_partition

Source group: `group-030238-7bdde830315e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu32/cache/index2/coherency_line_size`
- **Purpose:** Encodes cache line size for this cache index in the sysfs fixture.
- **Important symbols/config:** Value `64` (bytes).
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry.
- **Integration role:** Used by libvirt test input parsing for cache capability XML generation.
- **Risks:** Unit confusion (bytes vs bits) would skew derived cache size checks.
- **Study notes:** With sibling values, `64 * 2048 * 8 * 1 = 1,048,576` bytes (matches `1024K`).

### FILE: `.../cpu32/cache/index2/id`
- **Purpose:** Provides cache ID within sysfs cache descriptors.
- **Important symbols/config:** Value `0`.
- **Dependencies:** Related to `level` and `type` to distinguish cache objects.
- **Integration role:** Parser may use it for stable cache identity/grouping.
- **Risks:** ID semantics can vary by kernel/platform; tests must avoid over-assuming global uniqueness.
- **Study notes:** Here it appears as a minimal identifier, not enough alone to classify cache.

### FILE: `.../cpu32/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/config:** Value `2` (L2).
- **Dependencies:** Interpreted alongside `type=Unified` and `size=1024K`.
- **Integration role:** Drives emitted cache level metadata in capabilities XML.
- **Risks:** Wrong level mapping would misrepresent topology to schedulers/placement logic.
- **Study notes:** Matches typical per-core/per-thread-visible L2 characteristics.

### FILE: `.../cpu32/cache/index2/number_of_sets`
- **Purpose:** Stores set count for cache geometry.
- **Important symbols/config:** Value `2048`.
- **Dependencies:** Combined with line size, associativity, and partitions for capacity consistency.
- **Integration role:** Supports parser validation/normalization of cache attributes.
- **Risks:** Treated as string without numeric parse checks could hide malformed fixtures.
- **Study notes:** Consistent with 1 MiB, 8-way, 64B-line cache math.

### FILE: `.../cpu32/cache/index2/physical_line_partition`
- **Purpose:** Reports physical line partitions per way.
- **Important symbols/config:** Value `1`.
- **Dependencies:** Multiplier in cache size equation with sets/line/ways.
- **Integration role:** Part of complete geometry expected by kernel-like sysfs layout.
- **Risks:** Often constant, so parser bugs here can go unnoticed without varied fixtures.
- **Study notes:** `1` indicates no extra partition multiplier.

### FILE: `.../cpu32/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important symbols/config:** Value `0,32`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Critical for topology/cell/cache-sharing relationships in generated capabilities.
- **Risks:** If list-map mismatch is not validated, topology output can become inconsistent.
- **Study notes:** Suggests two logical CPUs (likely SMT pair) share this L2 instance.

### FILE: `.../cpu32/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbols/config:** Value `00000001,00000001`.
- **Dependencies:** Must correspond to `shared_cpu_list` representation.
- **Integration role:** Parser may prefer map for machine-readable CPU affinity derivation.
- **Risks:** Endianness/segment-order parsing mistakes are common in cpumap handling.
- **Study notes:** Encodes same sharing scope as list, in kernel cpumask-style chunks.

### FILE: `.../cpu32/cache/index2/size`
- **Purpose:** Declares cache capacity string.
- **Important symbols/config:** Value `1024K`.
- **Dependencies:** Should be consistent with geometry fields (`sets`, `ways`, `line`, `partition`).
- **Integration role:** Direct input to capability XML cache size fields.
- **Risks:** String unit parsing (`K` vs KiB assumptions) can introduce off-by-factor errors.
- **Study notes:** Matches computed 1,048,576 bytes from sibling geometry files.

### FILE: `.../cpu32/cache/index2/type`
- **Purpose:** States cache data/instruction policy.
- **Important symbols/config:** Value `Unified`.
- **Dependencies:** Interpreted with `level` and sharing fields for topology modeling.
- **Integration role:** Affects how libvirt reports cache capabilities (unified vs split I/D).
- **Risks:** Incorrect enum mapping could misclassify cache and alter guest tuning decisions.
- **Study notes:** Unified L2 is expected on many AMD systems.

### FILE: `.../cpu32/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Important symbols/config:** Empty content.
- **Dependencies:** Typically none for capability extraction unless parser scans all files generically.
- **Integration role:** Ensures fixture mirrors real sysfs tree completeness.
- **Risks:** Parsers that assume non-empty text may mishandle empty files.
- **Study notes:** Good edge-case input for robust file-reading logic.

### FILE: `.../cpu32/cache/index2/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important symbols/config:** Value `8`.
- **Dependencies:** Used with sets/line/partition to validate `size`.
- **Integration role:** Contributes to cache attribute fidelity in test-generated capabilities.
- **Risks:** Numeric parsing or overflow bugs (in broader cases) can distort derived metrics.
- **Study notes:** 8-way associativity aligns with the provided 1 MiB L2 geometry.

