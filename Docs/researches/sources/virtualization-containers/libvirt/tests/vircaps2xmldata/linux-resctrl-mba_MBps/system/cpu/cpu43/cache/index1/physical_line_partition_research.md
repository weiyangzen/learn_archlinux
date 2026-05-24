# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/cache/index1/physical_line_partition

Source group: `group-030796-6dccb35883c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu43/cache/index1/coherency_line_size`)
- **Purpose:** Captures cache line size for this cache index in the sysfs fixture.
- **Important value:** `64` (bytes).
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry parsing in `vircaps2xml` tests.
- **Risks:** If parser assumes units or integer format differently, computed cache size checks can fail.
- **Study note:** `64` is typical x86 L1 cache line size.

### `id` (`.../cpu43/cache/index1/id`)
- **Purpose:** Kernel-exposed cache instance identifier.
- **Important value:** `67`.
- **Dependencies/Integration:** Consumer code may use this as a stable-ish label when enumerating per-CPU cache entries.
- **Risks:** IDs are platform/kernel dependent; tests must treat as fixture data, not universal constants.
- **Study note:** Useful for distinguishing cache objects beyond `index*` directory names.

### `level` (`.../cpu43/cache/index1/level`)
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1).
- **Dependencies/Integration:** Combined with `type` to classify this as L1I vs L1D/L2/L3 in capabilities XML.
- **Risks:** Misclassification here propagates into topology reporting and scheduling assumptions.
- **Study note:** `index1` is not guaranteed to mean L1I universally; `level`+`type` is authoritative.

### `number_of_sets` (`.../cpu43/cache/index1/number_of_sets`)
- **Purpose:** Records set count in cache geometry.
- **Important value:** `64`.
- **Dependencies/Integration:** Used in capacity derivation and consistency checks with `size`.
- **Risks:** Numeric parsing errors (string/newline handling) can break computed size validation.
- **Study note:** With other geometry fields, this supports reconstructing total bytes.

### `physical_line_partition` (`.../cpu43/cache/index1/physical_line_partition`)
- **Purpose:** Exposes physical partition factor per line.
- **Important value:** `1`.
- **Dependencies/Integration:** Multiplier in cache size formula consumed by topology/capability parsers.
- **Risks:** Often overlooked field; ignoring it can under/over-estimate capacity on unusual CPUs.
- **Study note:** Here it is neutral (`1`), so no scaling effect.

### `shared_cpu_list` (`.../cpu43/cache/index1/shared_cpu_list`)
- **Purpose:** Human-readable CPU list sharing this cache instance.
- **Important value:** `19,43`.
- **Dependencies/Integration:** Used to infer sharing domains (likely SMT siblings) in capability modeling.
- **Risks:** Parser must handle ranges/lists robustly across other fixtures (e.g., `0-3,8-11` forms).
- **Study note:** Indicates this L1I is shared by exactly two logical CPUs in this snapshot.

### `shared_cpu_map` (`.../cpu43/cache/index1/shared_cpu_map`)
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0800,00080000`.
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; parser may normalize both and cross-check.
- **Risks:** Endianness/word-order interpretation bugs are common when decoding cpumasks.
- **Study note:** Should correspond to CPUs `19` and `43`, matching `shared_cpu_list`.

### `size` (`.../cpu43/cache/index1/size`)
- **Purpose:** Kernel-reported cache capacity string.
- **Important value:** `32K`.
- **Dependencies/Integration:** Parsed into numeric bytes for capabilities XML; compared against computed geometry.
- **Risks:** Unit suffix parsing (`K`, `M`) must be explicit and consistent.
- **Study note:** Geometry consistency check: `64 sets * 8 ways * 64B * 1 = 32768B = 32K`.

### `type` (`.../cpu43/cache/index1/type`)
- **Purpose:** Identifies cache function.
- **Important value:** `Instruction`.
- **Dependencies/Integration:** Critical for mapping to instruction-cache entries in generated host capabilities.
- **Risks:** Case/string matching fragility (`Instruction` vs other kernels/architectures).
- **Study note:** Together with `level=1`, this is L1I.

### `uevent` (`.../cpu43/cache/index1/uevent`)
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Important value:** empty file.
- **Dependencies/Integration:** Ensures parser/test flow tolerates present-but-empty sysfs nodes.
- **Risks:** Code that assumes non-empty content may mis-handle this node.
- **Study note:** Empty `uevent` is valid in snapshots; treat as optional metadata.

### `ways_of_associativity` (`.../cpu43/cache/index1/ways_of_associativity`)
- **Purpose:** Captures associativity degree.
- **Important value:** `8`.
- **Dependencies/Integration:** Cache geometry component for computed capacity and reporting.
- **Risks:** Special values (on some systems) can mean fully associative; parser should not overfit to fixed small integers.
- **Study note:** Here it is conventional 8-way L1I associativity.

