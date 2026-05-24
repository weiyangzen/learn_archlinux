# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index2/physical_line_partition

Source group: `group-030692-d953ca8bc073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu3/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for cache line size at `cpu3` `index2`.
- **Important symbols/config:** `64` bytes line size.
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Helps libvirt test data model represent cache geometry in generated capabilities XML.
- **Risks / study notes:** Must stay consistent with other geometry fields; with current values, size math matches (`2048 * 16 * 64 = 2 MiB`).

### FILE: `.../cpu3/cache/index2/id`
- **Purpose:** Cache instance identifier fixture.
- **Important symbols/config:** `75`.
- **Dependencies:** Used with `level`/`type` to distinguish this cache object from others.
- **Integration role:** Supports stable per-cache node identity in topology parsing.
- **Risks / study notes:** Numeric IDs are platform-specific; tests relying on exact IDs can be brittle across fixture updates.

### FILE: `.../cpu3/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/config:** `2` (L2).
- **Dependencies:** Interacts with `type` and sharing fields to describe L2 topology.
- **Integration role:** Enables capability output to label this entry as level-2 cache.
- **Risks / study notes:** Mislabeling level would distort reported topology even if size/associativity are correct.

### FILE: `.../cpu3/cache/index2/number_of_sets`
- **Purpose:** Cache geometry fixture: set count.
- **Important symbols/config:** `2048`.
- **Dependencies:** Combined with line size, associativity, partitioning to derive total size.
- **Integration role:** Used to validate parser handling of set-based cache description.
- **Risks / study notes:** Cross-check integrity: `2048 sets * 16 ways * 64B * 1 partition = 2,097,152B`.

### FILE: `.../cpu3/cache/index2/physical_line_partition`
- **Purpose:** Partition multiplier in cache size formula.
- **Important symbols/config:** `1`.
- **Dependencies:** Part of total-size computation with sets/ways/line size.
- **Integration role:** Confirms parser handles the field even when neutral (`1`).
- **Risks / study notes:** Non-1 values are rare in many fixtures; test coverage may underrepresent those cases.

### FILE: `.../cpu3/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important symbols/config:** `3,27`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Drives topology sharing relationships in capability generation.
- **Risks / study notes:** Any mismatch with bitmap form can hide parser bugs or fixture drift.

### FILE: `.../cpu3/cache/index2/shared_cpu_map`
- **Purpose:** Bitmap form of CPUs sharing this cache.
- **Important symbols/config:** `0000,08000008`.
- **Dependencies:** Paired with `shared_cpu_list`.
- **Integration role:** Exercises parser support for kernel-style CPU masks.
- **Risks / study notes:** Endianness/grouping interpretation is easy to get wrong; verify decoded mask matches `3,27`.

### FILE: `.../cpu3/cache/index2/size`
- **Purpose:** Total cache capacity fixture string.
- **Important symbols/config:** `2048K`.
- **Dependencies:** Should match computed geometry from sets/ways/line/partition.
- **Integration role:** Used for emitted size attributes in XML capabilities.
- **Risks / study notes:** Unit parsing (`K`) and binary-vs-decimal assumptions can cause subtle regressions.

### FILE: `.../cpu3/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important symbols/config:** `Unified`.
- **Dependencies:** Interpreted with `level` to define L2 unified cache semantics.
- **Integration role:** Affects capability representation of instruction/data cache characteristics.
- **Risks / study notes:** Incorrect type would misstate workload-relevant cache behavior in reported host caps.

### FILE: `.../cpu3/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs-like fixture.
- **Important symbols/config:** Empty content.
- **Dependencies:** None direct for cache geometry; may be probed generically by directory walkers.
- **Integration role:** Preserves realistic file presence in mocked sysfs tree.
- **Risks / study notes:** Empty file handling should be robust; parser must not treat absence of content as fatal.

### FILE: `.../cpu3/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity fixture.
- **Important symbols/config:** `16` ways.
- **Dependencies:** Used with sets and line size to confirm total capacity.
- **Integration role:** Contributes to detailed cache characterization in test-derived capabilities.
- **Risks / study notes:** Associativity parsing errors can silently skew derived cache metrics; current value is consistent with `2048K`.

