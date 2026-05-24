# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/physical_line_partition

Source group: `group-030608-d626bd3b4463`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/coherency_line_size`
- **Purpose:** Captures sysfs cache line size for `cpu19/index2` in a libvirt test fixture.
- **Important value:** `64` bytes (standard x86 cache line).
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry parsing in `vircaps2xml` tests.
- **Risks/Study notes:** If line size is parsed wrong, derived cache size checks can fail or misreport topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/id`
- **Purpose:** Stores kernel cache instance identifier.
- **Important value:** `67` (opaque cache ID, not cache level).
- **Dependencies/Integration:** Correlates cache objects across CPUs when shared caches are modeled.
- **Risks/Study notes:** Treat as identifier only; don’t infer ordering or hierarchy from this number.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/level`
- **Purpose:** Defines cache hierarchy level.
- **Important value:** `2` (L2 cache).
- **Dependencies/Integration:** Combined with `type` and `size` to emit capability XML cache descriptors.
- **Risks/Study notes:** Mislabeling level changes guest-visible topology and scheduling assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/number_of_sets`
- **Purpose:** Records cache set count.
- **Important value:** `2048`.
- **Dependencies/Integration:** Geometry consistency check with line size and associativity (`2048 * 16 * 64 = 2 MiB`).
- **Risks/Study notes:** Parser/unit conversion mistakes here can silently skew computed size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/physical_line_partition`
- **Purpose:** Captures physical partitioning factor for cache lines.
- **Important value:** `1` (no extra partitioning).
- **Dependencies/Integration:** Part of full cache attribute set consumed by topology parsing.
- **Risks/Study notes:** Rarely non-1 on common systems; code should still handle non-default values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `19,43`.
- **Dependencies/Integration:** Used to build shared-cache relationships; likely SMT siblings sharing L2 in this fixture.
- **Risks/Study notes:** List parsing must handle ranges/commas in general, even though this sample is simple.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0800,00080000`.
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; parser must interpret kernel cpumap segment format correctly.
- **Risks/Study notes:** Endianness/segment-order mistakes are common; cross-check against `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/size`
- **Purpose:** Declares cache capacity string from sysfs.
- **Important value:** `2048K` (2 MiB).
- **Dependencies/Integration:** Should match computed geometry from sets/ways/line size; used directly in capability output.
- **Risks/Study notes:** Unit parsing (`K` vs bytes) is a frequent conversion edge case.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified` (instruction + data).
- **Dependencies/Integration:** Affects emitted cache semantics in XML and how consumers interpret hierarchy.
- **Risks/Study notes:** Must not be conflated with separate `Data`/`Instruction` cache entries in other fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent payload in sysfs snapshot.
- **Important value:** Empty file.
- **Dependencies/Integration:** Presence mirrors real sysfs tree completeness; typically ignored by topology parser.
- **Risks/Study notes:** Code should tolerate empty/absent auxiliary files without failing capability generation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index2/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important value:** `16` (16-way set associative).
- **Dependencies/Integration:** Key geometry input with sets and line size; validates against `size=2048K`.
- **Risks/Study notes:** Associativity may be reported as special values on some platforms; parser should not assume power-of-two everywhere.

