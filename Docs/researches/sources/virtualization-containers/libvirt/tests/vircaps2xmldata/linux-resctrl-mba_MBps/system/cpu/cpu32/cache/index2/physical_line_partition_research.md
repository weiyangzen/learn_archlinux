# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index2/physical_line_partition

Source group: `group-030713-3cac93acb73c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cacheinfo line size at `cpu32/cache/index2`.
- **Important config/symbol:** `64` (bytes), typical cache line width.
- **Dependencies:** Consumed by libvirt test logic that reads sysfs-like cache metadata for `vircaps2xmldata`.
- **Integration role:** Helps build cache descriptors in generated capabilities XML; participates in cache geometry consistency checks.
- **Risks:** If parser assumes non-byte units or different defaults, output XML can drift.
- **Study notes:** Cross-validates with `size`, `number_of_sets`, and `ways_of_associativity` math.

### `id`
- **Purpose:** Cache identifier fixture for this cache index entry.
- **Important config/symbol:** `2` (cache ID, kernel-provided).
- **Dependencies:** Dependent on Linux cacheinfo conventions; parser may map IDs to logical cache entries.
- **Integration role:** Distinguishes this cache from other indexes/levels in capability extraction.
- **Risks:** ID stability is platform/kernel dependent; brittle tests if hardcoded expectations over-assume ordering.
- **Study notes:** Treat as metadata label, not necessarily globally unique across all CPUs.

### `level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important config/symbol:** `2` (L2 cache).
- **Dependencies:** Used alongside `type` and `size` by cache topology parsing code.
- **Integration role:** Ensures generated XML marks this as level-2 cache.
- **Risks:** Misread level would misclassify cache topology and downstream scheduling/capabilities interpretation.
- **Study notes:** `index2` is not guaranteed to mean “L2” generally; this fixture explicitly does.

### `number_of_sets`
- **Purpose:** Provides set count for cache geometry.
- **Important config/symbol:** `2048` sets.
- **Dependencies:** Interpreted with line size and associativity.
- **Integration role:** Supports reconstruction/validation of effective cache capacity.
- **Risks:** Integer parsing/unit mistakes can cause silent geometry mismatch.
- **Study notes:** `2048 * 16 * 64 = 2,097,152 bytes` aligns with `size=2048K`.

### `physical_line_partition`
- **Purpose:** Cache physical line partitioning factor fixture.
- **Important config/symbol:** `1` (no extra partition multiplier).
- **Dependencies:** Linux cacheinfo field; some parsers include it in size calculations.
- **Integration role:** Completes full cache geometry input set for capabilities conversion.
- **Risks:** Ignoring this field is usually harmless at `1`, but breaks on platforms where it differs.
- **Study notes:** Here it is neutral; still important for parser completeness.

### `shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing topology for this cache.
- **Important config/symbol:** `8,32` (cache shared by CPUs 8 and 32).
- **Dependencies:** Must agree with `shared_cpu_map`.
- **Integration role:** Drives sibling/shared-cache relationships in generated host capabilities.
- **Risks:** Topology assumptions can become stale across kernel/CPU layouts; mismatch with map indicates fixture inconsistency.
- **Study notes:** Suggests SMT/core pairing across distant CPU IDs.

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbol:** `0001,00000100` (kernel cpumap text format).
- **Dependencies:** Paired with `shared_cpu_list`; parser must handle comma-separated mask segments.
- **Integration role:** Machine-readable sibling mapping used by topology/capabilities extraction.
- **Risks:** Endianness/segment-order parsing bugs are common in cpumap handling.
- **Study notes:** Should resolve to the same CPUs as list form (`8,32`).

### `size`
- **Purpose:** Declares cache capacity string from sysfs.
- **Important config/symbol:** `2048K` (2 MiB).
- **Dependencies:** Parsed with unit suffix; checked against sets/ways/line size.
- **Integration role:** Primary capacity value surfaced in output capabilities XML.
- **Risks:** `K` interpretation (KiB vs KB) can cause off-by-factor issues if parser is inconsistent.
- **Study notes:** Geometry files in this fixture are internally consistent with 2 MiB.

### `type`
- **Purpose:** Cache functional type for this level.
- **Important config/symbol:** `Unified` (instruction + data).
- **Dependencies:** Linux cacheinfo taxonomy (`Data`, `Instruction`, `Unified`).
- **Integration role:** Affects cache type emitted by `vircaps2xml` test expectations.
- **Risks:** String matching is case/locale sensitive if parser is brittle.
- **Study notes:** Unified L2 is common on x86 server/workstation CPUs.

### `uevent`
- **Purpose:** Placeholder for sysfs uevent payload in fixture.
- **Important config/symbol:** Empty content.
- **Dependencies:** Parser should tolerate empty/missing optional uevent data.
- **Integration role:** Confirms test path does not require uevent details for cache parsing.
- **Risks:** Code that incorrectly treats empty as error may fail this fixture.
- **Study notes:** Good negative/neutral input for robustness.

### `ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important config/symbol:** `16` ways.
- **Dependencies:** Used with sets and line size for capacity sanity.
- **Integration role:** Contributes to detailed cache description in capabilities processing.
- **Risks:** Special kernel values (e.g., fully associative markers on some systems) need defensive parsing; not present here.
- **Study notes:** Combined geometry confirms intended 2 MiB unified L2 shared by CPUs 8/32.

