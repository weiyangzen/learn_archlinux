# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/cache/index2/physical_line_partition

Source group: `group-030629-d57a03a79d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu21/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cacheinfo `coherency_line_size` for CPU21, cache `index2`.
- **Important symbol/config:** `64` (bytes), a standard cache line size used in cache topology calculations.
- **Dependencies:** Consumed by libvirt’s capability parsing test path (`vircaps2xmldata`) that emulates `/sys/devices/system/cpu/.../cache/...`.
- **Integration role:** Helps validate that generated capability/XML reflects cache line granularity correctly.
- **Risks / study notes:** Unit is implicit (bytes); parser bugs around unit assumptions or string-to-int conversion would skew derived cache metrics.

### FILE: `.../cpu21/cache/index2/id`
- **Purpose:** Cache instance identifier in the sysfs snapshot.
- **Important symbol/config:** `69`.
- **Dependencies:** Used alongside other cache attributes to correlate cache objects across CPUs/siblings.
- **Integration role:** Supports stable identification of this L2 cache entry in test conversion logic.
- **Risks / study notes:** ID semantics can be platform/kernel-specific; tests should avoid overfitting to exact numeric IDs unless required.

### FILE: `.../cpu21/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Interpreted with `type`, `size`, associativity, and sharing metadata.
- **Integration role:** Ensures vircaps2xml emits the right cache level in capabilities output.
- **Risks / study notes:** Misread level would misclassify cache topology (e.g., L2 vs L3), affecting scheduling/capability reporting.

### FILE: `.../cpu21/cache/index2/number_of_sets`
- **Purpose:** Encodes set count for this cache.
- **Important symbol/config:** `2048`.
- **Dependencies:** Used with line size and associativity to cross-check cache geometry.
- **Integration role:** Part of complete cache characterization in parser tests.
- **Risks / study notes:** Geometry consistency check: `2048 sets * 16 ways * 64B = 2,097,152B` (matches `2048K`), so fixture is internally coherent.

### FILE: `.../cpu21/cache/index2/physical_line_partition`
- **Purpose:** Sysfs cache partitioning attribute.
- **Important symbol/config:** `1`.
- **Dependencies:** Parsed as integer cache property; typically combined with other geometry fields.
- **Integration role:** Keeps fixture realistic for parsers that consume full cacheinfo schema.
- **Risks / study notes:** Often constant on many systems; parser should still handle non-1 values safely.

### FILE: `.../cpu21/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sibling list sharing this cache.
- **Important symbol/config:** `21,45`.
- **Dependencies:** Cross-related with `shared_cpu_map`.
- **Integration role:** Validates topology sharing representation in capabilities conversion.
- **Risks / study notes:** List/map mismatch is a common data-quality risk; this fixture should stay synchronized with bitmap file.

### FILE: `.../cpu21/cache/index2/shared_cpu_map`
- **Purpose:** Hex bitmap form of CPUs sharing this cache.
- **Important symbol/config:** `2000,00200000`.
- **Dependencies:** Kernel bitmap formatting conventions; paired with `shared_cpu_list`.
- **Integration role:** Exercises parser handling of multi-segment CPU masks.
- **Risks / study notes:** Bitmap parsing is error-prone (endianness/chunk order/comma-separated segments). Good candidate for edge-case tests.

### FILE: `.../cpu21/cache/index2/size`
- **Purpose:** Cache capacity string from sysfs.
- **Important symbol/config:** `2048K` (2 MiB).
- **Dependencies:** Parsed with unit suffix; should align with sets/ways/line size.
- **Integration role:** Drives emitted cache size in capabilities/XML.
- **Risks / study notes:** Unit parsing (`K`) can be mishandled; fixture consistency with geometry helps detect parser regressions.

### FILE: `.../cpu21/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interpreted with `level` to model unified L2 behavior.
- **Integration role:** Ensures vircaps output labels cache type correctly (vs `Data`/`Instruction`).
- **Risks / study notes:** String matching should be robust to expected kernel values; unknown types should fail gracefully.

### FILE: `.../cpu21/cache/index2/uevent`
- **Purpose:** Optional sysfs uevent payload placeholder in fixture tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** Parser should tolerate empty/non-essential files.
- **Integration role:** Confirms test harness can include present-but-empty sysfs nodes without breaking conversion.
- **Risks / study notes:** Treat as optional metadata; avoid hard failures on empty value.

### FILE: `.../cpu21/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity attribute.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Used with `number_of_sets`, `coherency_line_size`, and `size`.
- **Integration role:** Completes cache geometry for vircaps2xml test expectations.
- **Risks / study notes:** Parsing as integer is straightforward, but incorrect handling would distort computed cache structure and validation logic.

