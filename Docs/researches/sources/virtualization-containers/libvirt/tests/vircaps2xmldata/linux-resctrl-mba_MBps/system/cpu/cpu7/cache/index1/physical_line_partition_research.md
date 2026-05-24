# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/cache/index1/physical_line_partition

Source group: `group-030845-6ab86ad56c5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu7/cache/index1/coherency_line_size`)
- **Purpose:** Captures cache line size for this cache index in the sysfs test fixture.
- **Value/Symbol:** `64` (bytes).
- **Dependencies:** Should align with `size`, `number_of_sets`, and `ways_of_associativity` for internal consistency.
- **Integration role:** Used by libvirt capability parsing tests that model host cache topology.
- **Risks/Study notes:** Wrong unit interpretation (bytes vs bits) would corrupt derived cache geometry.

### `id` (`.../cpu7/cache/index1/id`)
- **Purpose:** Cache identifier from Linux cache sysfs for this logical cache instance.
- **Value/Symbol:** `65`.
- **Dependencies:** Interpreted together with `level`, `type`, and shared CPU info.
- **Integration role:** Helps distinguish cache objects when generating capability XML.
- **Risks/Study notes:** ID semantics are kernel/sysfs-defined and not globally stable across machines.

### `level` (`.../cpu7/cache/index1/level`)
- **Purpose:** Declares cache hierarchy level.
- **Value/Symbol:** `1` (L1).
- **Dependencies:** Must be coherent with `type=Instruction` and `size=32K` for expected L1I profile.
- **Integration role:** Drives hierarchy placement in parsed CPU cache topology.
- **Risks/Study notes:** Mislabeling level would break topology ordering and capability output.

### `number_of_sets` (`.../cpu7/cache/index1/number_of_sets`)
- **Purpose:** Number of cache sets.
- **Value/Symbol:** `64`.
- **Dependencies:** Combines with line size and associativity to derive capacity.
- **Integration role:** Input for geometry validation in fixture-based tests.
- **Risks/Study notes:** Cross-check: `64 sets * 8 ways * 64B = 32KiB`, matching `size=32K`.

### `physical_line_partition` (`.../cpu7/cache/index1/physical_line_partition`)
- **Purpose:** Reports physical line partition count.
- **Value/Symbol:** `1`.
- **Dependencies:** Part of sysfs cache geometry fields.
- **Integration role:** Included so parser sees complete cache metadata set.
- **Risks/Study notes:** Often constant on common x86; parser should still treat as data, not hardcode.

### `shared_cpu_list` (`.../cpu7/cache/index1/shared_cpu_list`)
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Value/Symbol:** `7,31`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Important for modeling cache sharing/sibling relationships.
- **Risks/Study notes:** Indicates this L1I is shared by two logical CPUs (likely SMT siblings); parser must support list/range formats.

### `shared_cpu_map` (`.../cpu7/cache/index1/shared_cpu_map`)
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Value/Symbol:** `0000,80000080`.
- **Dependencies:** Machine-readable counterpart of `shared_cpu_list`.
- **Integration role:** Alternative source for affinity/sharing in low-level parsers.
- **Risks/Study notes:** Endianness/segment parsing mistakes are common; keep normalization logic tested.

### `size` (`.../cpu7/cache/index1/size`)
- **Purpose:** Advertised cache capacity.
- **Value/Symbol:** `32K`.
- **Dependencies:** Must match derived geometry from sets/ways/line size.
- **Integration role:** Display and capability emission field for cache characteristics.
- **Risks/Study notes:** Sysfs string includes suffix; parser must handle units robustly.

### `type` (`.../cpu7/cache/index1/type`)
- **Purpose:** Cache function/classification.
- **Value/Symbol:** `Instruction`.
- **Dependencies:** Interpreted with `level=1` as L1 instruction cache.
- **Integration role:** Determines cache type labels in generated capabilities.
- **Risks/Study notes:** Distinguish from `Data`/`Unified`; string matching should be strict but case-aware per source conventions.

### `uevent` (`.../cpu7/cache/index1/uevent`)
- **Purpose:** Placeholder for uevent metadata file in sysfs-like layout.
- **Value/Symbol:** empty.
- **Dependencies:** None active in this fixture snapshot.
- **Integration role:** Presence preserves realistic directory structure for parser traversal.
- **Risks/Study notes:** Consumers must tolerate empty files without treating as parse failure.

### `ways_of_associativity` (`.../cpu7/cache/index1/ways_of_associativity`)
- **Purpose:** Associativity (number of ways).
- **Value/Symbol:** `8`.
- **Dependencies:** Used with sets and line size to validate total size.
- **Integration role:** Key cache geometry input in capability extraction tests.
- **Risks/Study notes:** Non-numeric special values can exist on some platforms; this fixture uses a straightforward numeric case.

