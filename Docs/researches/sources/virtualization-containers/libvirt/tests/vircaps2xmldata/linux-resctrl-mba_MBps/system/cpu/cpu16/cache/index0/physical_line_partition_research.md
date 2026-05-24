# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/cache/index0/physical_line_partition

Source group: `group-030585-f6c81a518289`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute used by libvirt capability-parsing tests.
- **Important value:** `64` (bytes per cache line, as exposed by kernel).
- **Dependencies / integration role:** Combines with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to define effective cache capacity modeling in test data.
- **Risks:** Unit assumptions (bytes) are implicit; parser bugs can appear if code treats this as KiB or string-only.
- **Study notes:** Cross-check arithmetic: `64 * 64 * 12 * 1 = 49152` bytes, matching `size=48K`.

### `id`
- **Purpose:** Cache identifier within this CPU’s `index0` entry.
- **Important value:** `1`.
- **Dependencies / integration role:** Helps distinguish cache objects when libvirt walks sysfs cache topology.
- **Risks:** `id` is not globally unique across all CPUs; relying on it alone can mis-associate caches.
- **Study notes:** Interpret together with CPU path (`cpu16`) and cache index (`index0`).

### `level`
- **Purpose:** Cache hierarchy level metadata in the fixture.
- **Important value:** `1` (L1 cache level).
- **Dependencies / integration role:** Used with `type=Data` to characterize this as L1D for capabilities output.
- **Risks:** Mis-parsing level as string label (`L1`) vs numeric can break normalization logic.
- **Study notes:** Validate that downstream XML generation maps numeric level correctly.

### `number_of_sets`
- **Purpose:** Set count for this cache instance in sysfs test input.
- **Important value:** `64`.
- **Dependencies / integration role:** Participates in cache-size consistency checks with line size/ways/partitions.
- **Risks:** Numeric parsing edge cases if code expects power-of-two checks only.
- **Study notes:** Here it aligns with `48K` total cache size.

### `physical_line_partition`
- **Purpose:** Describes physical cache line partition factor in fixture topology.
- **Important value:** `1`.
- **Dependencies / integration role:** Multiplier in cache-size derivation path.
- **Risks:** Often constant on many systems, so parser paths for non-`1` values may be under-tested.
- **Study notes:** Keep as explicit field in tests to avoid hardcoded assumptions.

### `shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing topology for this cache.
- **Important value:** `16,40`.
- **Dependencies / integration role:** Indicates this cache is shared by logical CPUs 16 and 40 (likely SMT siblings), informing topology/capability output.
- **Risks:** List-format parsing (ranges vs comma-separated IDs) can be brittle across kernels.
- **Study notes:** Compare with `shared_cpu_map` for consistency.

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value:** `0100,00010000`.
- **Dependencies / integration role:** Kernel-style mask counterpart to `shared_cpu_list`; used by low-level parsers or consistency checks.
- **Risks:** Endianness/chunk-order interpretation errors are common in cpumask parsing.
- **Study notes:** Ensure parser keeps both representations logically aligned with CPUs `16,40`.

### `size`
- **Purpose:** Reported cache capacity in fixture data.
- **Important value:** `48K`.
- **Dependencies / integration role:** High-level size value that should match derived size from low-level geometry fields.
- **Risks:** Suffix parsing (`K`) and base-10 vs base-2 interpretation can cause subtle mismatches.
- **Study notes:** Derived value from other fields is 49152 bytes, consistent with 48 KiB.

### `type`
- **Purpose:** Cache type classification for capability modeling.
- **Important value:** `Data`.
- **Dependencies / integration role:** Combined with `level=1` to identify L1 data cache behavior in generated capabilities/XML.
- **Risks:** Case-sensitive matching (`Data` vs `data`) may affect parser robustness.
- **Study notes:** Confirm separate instruction/unified cache entries exist in adjacent indices in full fixture.

### `uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs-like fixture.
- **Important value:** empty content.
- **Dependencies / integration role:** Presence of empty file tests parser tolerance for optional/unused attributes.
- **Risks:** Code that assumes non-empty read may fail or produce noisy warnings.
- **Study notes:** Treat as intentionally empty test signal, not missing file.

### `ways_of_associativity`
- **Purpose:** Associativity metadata for this cache entry.
- **Important value:** `12`.
- **Dependencies / integration role:** Critical geometry input for cache-size derivation and topology realism in tests.
- **Risks:** Non-power-of-two associativity can expose assumptions in validation logic.
- **Study notes:** Together with sets/line size/partition, confirms `48K` capacity consistency.

