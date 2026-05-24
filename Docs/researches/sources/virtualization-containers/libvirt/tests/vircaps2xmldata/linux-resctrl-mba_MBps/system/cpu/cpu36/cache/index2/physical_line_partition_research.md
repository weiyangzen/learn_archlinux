# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index2/physical_line_partition

Source group: `group-030741-62f2c09fd08a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu36/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for cache line size of CPU36 `index2` cache in a libvirt `vircaps2xmldata` test sysfs snapshot.
- **Important symbols/configuration:** `64` (bytes).
- **Dependencies:** Consumed by code that parses Linux CPU cache sysfs (`/system/cpu/*/cache/index*/`).
- **Integration role:** Helps libvirt derive cache geometry and produce deterministic capabilities XML.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch with other cache fields could produce inconsistent modeled cache size.
- **Study notes:** Cross-check against `size`, `number_of_sets`, and `ways_of_associativity` for geometry consistency.

### FILE: `.../cpu36/cache/index2/id`
- **Purpose:** Cache identifier for this cache index entry.
- **Important symbols/configuration:** `11` (kernel-provided cache ID).
- **Dependencies:** Parsed alongside cache level/type/shared CPU metadata.
- **Integration role:** May help correlate shared cache instances across CPUs in topology modeling.
- **Risks:** ID semantics can vary by platform/kernel; treating as globally unique without validation is risky.
- **Study notes:** Compare IDs for sibling CPUs sharing this cache (`shared_cpu_list` indicates CPU12 and CPU36).

### FILE: `.../cpu36/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/configuration:** `2` (L2 cache).
- **Dependencies:** Interpreted with `type` and sharing fields.
- **Integration role:** Drives XML hierarchy placement (L1/L2/L3 distinction).
- **Risks:** Wrong level mapping would distort topology and downstream scheduling assumptions.
- **Study notes:** Confirm index numbering is not assumed to equal level; here `index2` corresponds to level `2`.

### FILE: `.../cpu36/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important symbols/configuration:** `2048` sets.
- **Dependencies:** Used with line size and associativity to reason about cache capacity.
- **Integration role:** Supports accurate cache description in capability output.
- **Risks:** If parser ignores large integer handling or expects formatted text, parse failures possible.
- **Study notes:** Geometry check: `2048 sets * 64B * 16 ways = 2,097,152B` (matches `2048K`).

### FILE: `.../cpu36/cache/index2/physical_line_partition`
- **Purpose:** Reports physical line partitioning factor.
- **Important symbols/configuration:** `1`.
- **Dependencies:** Linux cache sysfs semantics.
- **Integration role:** Completes cache geometry metadata even when trivial/default.
- **Risks:** Often overlooked field; dropping it may reduce fidelity for non-default hardware.
- **Study notes:** With value `1`, no extra partition multiplier is implied.

### FILE: `.../cpu36/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbols/configuration:** `12,36`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Critical for representing shared-cache topology (likely SMT/core pairing behavior in fixture).
- **Risks:** Parser bugs around list formats (ranges vs comma-separated values) can miscompute sharing groups.
- **Study notes:** Validate bidirectional consistency by inspecting CPU12’s corresponding cache entry in fixture set.

### FILE: `.../cpu36/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbols/configuration:** `0010,00001000`.
- **Dependencies:** Kernel cpumap parsing logic (hex groups, comma-separated chunks).
- **Integration role:** Machine-parseable topology source; often preferred over list form for correctness.
- **Risks:** Endianness/bit-order misinterpretation is a common parsing pitfall.
- **Study notes:** Should encode same CPU set as `shared_cpu_list` (`12,36`); this is a key parser validation point.

### FILE: `.../cpu36/cache/index2/size`
- **Purpose:** Total cache capacity for this entry.
- **Important symbols/configuration:** `2048K` (2 MiB-equivalent textual form).
- **Dependencies:** Unit parser for `K` suffix.
- **Integration role:** Directly exposed in generated host capabilities cache data.
- **Risks:** `K` parsing differences (1000 vs 1024) can cause subtle size drift.
- **Study notes:** Internal consistency with other geometry fields suggests binary interpretation (`2,048 * 1024` bytes).

### FILE: `.../cpu36/cache/index2/type`
- **Purpose:** Cache content type classification.
- **Important symbols/configuration:** `Unified`.
- **Dependencies:** Enum/string mapping in parser.
- **Integration role:** Affects how cache is reported (data/instruction/unified).
- **Risks:** Case-sensitive or locale-sensitive parsing could break if not normalized.
- **Study notes:** Unified L2 is typical; check whether test matrix also covers `Data` and `Instruction` types.

### FILE: `.../cpu36/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs snapshot.
- **Important symbols/configuration:** Empty content.
- **Dependencies:** Usually optional for cache topology parsing.
- **Integration role:** Ensures fixture mirrors real sysfs tree structure even when data is unused.
- **Risks:** Code that assumes non-empty file may fail unexpectedly.
- **Study notes:** Treat as ignorable/optional in parsers unless explicitly required.

### FILE: `.../cpu36/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important symbols/configuration:** `16` ways.
- **Dependencies:** Used with sets and line size for geometry/capacity validation.
- **Integration role:** Completes architectural cache description for capability generation.
- **Risks:** Some platforms report special values (e.g., fully associative markers); parser should handle non-standard cases.
- **Study notes:** Here value is conventional and matches computed 2 MiB cache size with provided fields.

