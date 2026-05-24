# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index3/physical_line_partition

Source group: `group-030714-3957f6014529`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute used by `vircaps2xml` tests.
- **Important value:** `64` (bytes per cache line).
- **Dependencies / integration role:** Consumed together with `number_of_sets` and `ways_of_associativity` to validate cache geometry parsing in libvirt capability conversion.
- **Risks / study notes:** If line size mismatches other geometry fields, derived cache size checks will fail or produce inconsistent XML.

### `id`
- **Purpose:** Cache ID fixture for `cpu32/cache/index3`.
- **Important value:** `0`.
- **Dependencies / integration role:** Parsed as cache identifier in topology modeling.
- **Risks / study notes:** ID semantics can vary by kernel/arch; tests must avoid assuming globally unique IDs beyond fixture scope.

### `level`
- **Purpose:** Defines cache hierarchy level for this index.
- **Important value:** `3` (L3).
- **Dependencies / integration role:** Drives classification of cache node in generated capabilities XML.
- **Risks / study notes:** Wrong level would misclassify shared cache behavior and invalidate topology expectations.

### `number_of_sets`
- **Purpose:** Cache geometry fixture: number of sets.
- **Important value:** `32768`.
- **Dependencies / integration role:** Combined with line size and associativity for size consistency checks.
- **Risks / study notes:** Large numeric fields are easy to parse incorrectly (type/overflow in weak parsers).

### `physical_line_partition`
- **Purpose:** Cache physical line partitioning attribute fixture.
- **Important value:** `1`.
- **Dependencies / integration role:** Part of full cache descriptor read from sysfs; may be carried into internal structures even if not surfaced prominently.
- **Risks / study notes:** Often ignored by higher layers; ensure parser still tolerates/preserves it.

### `shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this L3 cache.
- **Important value:** `0,2,4,...,46` (even CPUs in range).
- **Dependencies / integration role:** Correlates cache sharing domain across CPUs during capability generation.
- **Risks / study notes:** List-format parsing (commas/ranges) is a common bug source; here explicit list avoids range parsing ambiguity.

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `5555,55555555`.
- **Dependencies / integration role:** Alternate representation of `shared_cpu_list`; parser should keep both representations consistent.
- **Risks / study notes:** Hex-mask chunk ordering/endianness mistakes can silently map wrong CPUs.

### `size`
- **Purpose:** Total cache size fixture.
- **Important value:** `30720K`.
- **Dependencies / integration role:** Cross-validates with geometry: `32768 sets * 15 ways * 64B = 30,720 KiB`.
- **Risks / study notes:** Unit handling (`K` vs `KiB`) can cause off-by-factor errors in output XML.

### `type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies / integration role:** Affects how libvirt labels cache capabilities (instruction/data/unified).
- **Risks / study notes:** Mis-typing changes scheduling/topology interpretation for consumers.

### `uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Important value:** empty content.
- **Dependencies / integration role:** Ensures parser/test path tolerates absent optional data.
- **Risks / study notes:** Code that assumes non-empty uevent payload may regress on realistic minimal sysfs entries.

### `ways_of_associativity`
- **Purpose:** Cache associativity fixture.
- **Important value:** `15`.
- **Dependencies / integration role:** Completes size/geometry tuple with sets and line size.
- **Risks / study notes:** Non-power-of-two associativity can expose assumptions in simplistic parsers; useful for robustness testing.

