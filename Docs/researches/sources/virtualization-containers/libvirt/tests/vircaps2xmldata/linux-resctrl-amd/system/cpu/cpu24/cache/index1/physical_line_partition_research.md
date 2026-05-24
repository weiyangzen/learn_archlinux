# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index1/physical_line_partition

Source group: `group-030174-bb6075a8ab34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Sysfs snapshot value for cache line granularity of `cpu24` `cache/index1` in a libvirt capability test fixture.
- **Important value:** `64` bytes.
- **Dependencies/Integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry in `vircaps2xml` test expectations.
- **Risks/Study notes:** Unit is implicit bytes; parsers must not treat it as KiB. Cross-check math with `size` (`64 * 64 * 8 * 1 = 32768 B = 32K`).

### `id`
- **Purpose:** Kernel cache ID for this cache instance.
- **Important value:** `56`.
- **Dependencies/Integration:** Used to distinguish cache objects; may correlate sibling CPUs sharing the same cache instance.
- **Risks/Study notes:** ID stability is platform/kernel dependent; avoid hard-coding semantics beyond identity in this fixture.

### `level`
- **Purpose:** Cache hierarchy level indicator.
- **Important value:** `1` (L1 cache).
- **Dependencies/Integration:** Combined with `type=Instruction` to identify this as L1I.
- **Risks/Study notes:** Misclassification (L1D vs L1I) would alter capability XML interpretation.

### `number_of_sets`
- **Purpose:** Cache geometry parameter from sysfs.
- **Important value:** `64` sets.
- **Dependencies/Integration:** Multiplied with line size and associativity to derive capacity.
- **Risks/Study notes:** Numeric parsing must remain integer-safe and whitespace-tolerant.

### `physical_line_partition`
- **Purpose:** Partition factor in cache size equation.
- **Important value:** `1`.
- **Dependencies/Integration:** Included in geometry calculation even when neutral.
- **Risks/Study notes:** Easy to ignore because often `1`; tests should still preserve field coverage.

### `shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important value:** `24,56`.
- **Dependencies/Integration:** Indicates L1I shared between SMT siblings; used when mapping cache/topology relationships in capability generation.
- **Risks/Study notes:** Parser must handle CSV/range formats used by sysfs generally, not just two explicit IDs.

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `01000000,01000000`.
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; useful for low-level mask-based topology checks.
- **Risks/Study notes:** Endianness/word-order interpretation is subtle; tests should verify parser behavior against kernel mask formatting rules.

### `size`
- **Purpose:** Reported total cache capacity string.
- **Important value:** `32K`.
- **Dependencies/Integration:** Should match derived geometry from other files; used directly in capability serialization.
- **Risks/Study notes:** String includes unit suffix; parser must normalize `K` consistently (KiB vs KB expectations in code paths).

### `type`
- **Purpose:** Cache type classification.
- **Important value:** `Instruction`.
- **Dependencies/Integration:** Together with `level=1` defines this fixture as L1 instruction cache data.
- **Risks/Study notes:** Case-sensitive comparisons can break portability if code assumes shorthand (`I`) instead of full token.

### `uevent`
- **Purpose:** Optional sysfs uevent metadata placeholder.
- **Important value:** empty.
- **Dependencies/Integration:** Confirms fixture includes files that may legitimately be blank.
- **Risks/Study notes:** Reader logic must tolerate empty file content without treating it as missing/corrupt input.

### `ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important value:** `8` ways.
- **Dependencies/Integration:** Used with sets/line size/partition to validate `size`.
- **Risks/Study notes:** Critical for detecting topology regressions; a wrong value would silently skew derived capacity and resctrl-related capability modeling.

