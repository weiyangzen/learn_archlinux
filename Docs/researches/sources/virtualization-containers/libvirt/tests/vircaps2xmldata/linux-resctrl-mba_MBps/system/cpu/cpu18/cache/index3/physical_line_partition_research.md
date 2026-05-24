# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index3/physical_line_partition

Source group: `group-030602-bbed60b01b4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache coherency line size for this sysfs fixture entry.
- **Important value:** `64` (bytes), typical cache line granularity.
- **Dependencies/Integration:** Combined with `number_of_sets` and `ways_of_associativity` to validate cache geometry in `vircaps2xmldata` parsing.
- **Risks:** Unit assumptions (bytes) must stay consistent; parser bugs here can skew computed cache size.
- **Study notes:** Cross-check formula with `size` file for consistency.

### FILE: `.../index3/id`
- **Purpose:** Cache instance identifier in sysfs.
- **Important value:** `0`.
- **Dependencies/Integration:** Used to distinguish cache objects when multiple same-level caches exist.
- **Risks:** Treating `id` as globally unique across sockets/NUMA without context can mis-group caches.
- **Study notes:** Interpret together with level/type/shared mask, not standalone.

### FILE: `.../index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies/Integration:** Drives capability XML hierarchy emitted by libvirt test conversion.
- **Risks:** Wrong level mapping would misrepresent topology and resctrl capabilities.
- **Study notes:** Pair with `type=Unified` and large `shared_cpu_list`, both consistent with LLC behavior.

### FILE: `.../index3/number_of_sets`
- **Purpose:** Set count for this cache.
- **Important value:** `32768`.
- **Dependencies/Integration:** Part of cache size derivation and topology checks.
- **Risks:** Parsing as string without numeric normalization can break derived metrics.
- **Study notes:** With line size 64 and associativity 15, supports reported `30720K` size.

### FILE: `.../index3/physical_line_partition`
- **Purpose:** Number of physical line partitions per way.
- **Important value:** `1`.
- **Dependencies/Integration:** Included in standard Linux cache size formula.
- **Risks:** Ignoring this field can be harmless here (`1`) but wrong on other hardware.
- **Study notes:** Keep parser general even if many fixtures use `1`.

### FILE: `.../index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** `0,2,4,...,46` (24 logical CPUs).
- **Dependencies/Integration:** Critical for building shared-cache topology in capabilities XML.
- **Risks:** List parsing errors (ranges, commas) can produce wrong sibling relationships.
- **Study notes:** Even-number pattern suggests SMT/affinity layout; do not over-assume beyond fixture data.

### FILE: `.../index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `5555,55555555` (hex cpumask chunks).
- **Dependencies/Integration:** Should correspond exactly to `shared_cpu_list`; useful for parser robustness tests.
- **Risks:** Endianness/chunk-order mistakes can silently mismatch CPU membership.
- **Study notes:** Validate list↔mask round-trip in tests where possible.

### FILE: `.../index3/size`
- **Purpose:** Reported cache capacity.
- **Important value:** `30720K` (30 MiB nominal).
- **Dependencies/Integration:** Output-facing cache attribute in generated capabilities.
- **Risks:** K-suffix interpretation (KiB vs KB) ambiguity if parser is naive.
- **Study notes:** Geometry check: `64 * 32768 * 15 * 1 = 31,457,280 B = 30 MiB = 30720 KiB`, consistent.

### FILE: `.../index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Influences how libvirt labels cache properties in capability XML.
- **Risks:** Misclassification (Instruction/Data/Unified) affects guest scheduling assumptions.
- **Study notes:** Unified is expected for many L3 implementations.

### FILE: `.../index3/uevent`
- **Purpose:** Optional uevent metadata placeholder from sysfs.
- **Important value:** empty content.
- **Dependencies/Integration:** Usually non-essential for cache topology conversion.
- **Risks:** Parsers that assume non-empty files may fail on valid empties.
- **Study notes:** Good edge case for empty-file handling in fixture readers.

### FILE: `.../index3/ways_of_associativity`
- **Purpose:** Cache associativity (ways).
- **Important value:** `15`.
- **Dependencies/Integration:** Core geometry input for computed/validated cache size.
- **Risks:** Some platforms expose special values (e.g., fully associative markers); parser should not hardcode expectations.
- **Study notes:** Here it is a concrete numeric value and matches other geometry fields.

