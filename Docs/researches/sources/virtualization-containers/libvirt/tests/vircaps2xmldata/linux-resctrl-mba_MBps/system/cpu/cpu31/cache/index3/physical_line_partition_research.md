# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/cache/index3/physical_line_partition

Source group: `group-030707-0f01816bdf64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu31/cache/index3/coherency_line_size`)
- **Purpose:** Encodes cache line granularity for this cache index in the sysfs test fixture.
- **Important value:** `64` bytes.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` when deriving cache capacity/geometry.
- **Integration role:** Helps libvirt test logic verify cache topology parsing for `vircaps2xmldata` input synthesis.
- **Risks:** If line size disagrees with other geometry fields, derived size checks can fail.
- **Study notes:** Here, `64 * 32768 * 15 * 1 = 30720 KiB`, matching the `size` file.

### `id` (`.../cpu31/cache/index3/id`)
- **Purpose:** Cache instance identifier for this CPU’s `index3` entry.
- **Important value:** `1`.
- **Dependencies:** Interpreted alongside `shared_cpu_list/map` to correlate which CPUs share this cache object.
- **Integration role:** Supports stable grouping of shared caches across logical CPUs in capabilities XML generation.
- **Risks:** Non-unique/unstable IDs across CPUs could cause incorrect cache dedup/grouping in tests.
- **Study notes:** This fixture appears to model at least multiple LLC instances (ID not `0`).

### `level` (`.../cpu31/cache/index3/level`)
- **Purpose:** Specifies cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies:** Used with `type` and `size` to label/cache-classify entries.
- **Integration role:** Critical for emitting correct `<cache level='3'>`-style topology in converted output.
- **Risks:** Wrong level would misrepresent topology and can break scheduling/resource assumptions.
- **Study notes:** `index3` is not guaranteed to mean L3 in all systems; this explicit field is authoritative.

### `number_of_sets` (`.../cpu31/cache/index3/number_of_sets`)
- **Purpose:** Set count component of cache geometry.
- **Important value:** `32768`.
- **Dependencies:** Multiplies with line size, partition, and associativity to validate total size.
- **Integration role:** Provides low-level geometry fidelity for parser tests beyond simple “size string” checks.
- **Risks:** Inconsistent set count vs reported `size` can expose parser/math edge cases.
- **Study notes:** With other fields, it exactly reconstructs 30 MiB LLC.

### `physical_line_partition` (`.../cpu31/cache/index3/physical_line_partition`)
- **Purpose:** Physical partitions per cache line.
- **Important value:** `1`.
- **Dependencies:** Geometry equation input with sets/ways/line-size.
- **Integration role:** Keeps fixture realistic for Linux cacheinfo semantics even when value is commonly `1`.
- **Risks:** Parsers that ignore this field may still pass common cases but fail uncommon hardware.
- **Study notes:** Neutral here (no partition scaling effect).

### `shared_cpu_list` (`.../cpu31/cache/index3/shared_cpu_list`)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `1,3,5,...,47` (odd CPUs up to 47).
- **Dependencies:** Should align with `shared_cpu_map` bitmask encoding.
- **Integration role:** Used to validate CPU-to-cache sharing relationships in generated capabilities.
- **Risks:** List/map mismatch can cause ambiguous expected behavior in tests.
- **Study notes:** Pattern suggests one thread class (likely SMT sibling class) shares this LLC slice/group.

### `shared_cpu_map` (`.../cpu31/cache/index3/shared_cpu_map`)
- **Purpose:** Bitmask form of shared CPUs for this cache.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies:** Alternate representation of `shared_cpu_list`; both should describe same CPU set.
- **Integration role:** Exercises parser support for map-form affinity data, not just CSV lists.
- **Risks:** Endianness/bit-order parsing bugs are common; this field is sensitive to implementation details.
- **Study notes:** Hex `a` repeating implies alternating bits set, consistent with odd-CPU list.

### `size` (`.../cpu31/cache/index3/size`)
- **Purpose:** Kernel-reported cache capacity string.
- **Important value:** `30720K` (30 MiB).
- **Dependencies:** Should be coherent with geometric fields (line size/sets/ways/partition).
- **Integration role:** Primary user-visible capacity value likely surfaced in capabilities output.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause subtle off-by-1024 issues.
- **Study notes:** Geometry-derived value matches exactly, strengthening fixture consistency.

### `type` (`.../cpu31/cache/index3/type`)
- **Purpose:** Cache function classification.
- **Important value:** `Unified`.
- **Dependencies:** Combined with `level` to classify as unified L3 cache.
- **Integration role:** Influences XML attributes or capability semantics for instruction/data split vs unified caches.
- **Risks:** Misclassification can distort workload/cache modeling in higher layers.
- **Study notes:** Unified LLC is typical; good baseline fixture value.

### `uevent` (`.../cpu31/cache/index3/uevent`)
- **Purpose:** Placeholder for kernel uevent metadata for this sysfs node.
- **Important value:** empty content.
- **Dependencies:** Generally optional for cache topology parsing.
- **Integration role:** Confirms tests tolerate absent/empty ancillary sysfs files.
- **Risks:** Code that assumes non-empty `uevent` may fail on realistic minimal nodes.
- **Study notes:** Empty fixture value is useful for robustness coverage.

### `ways_of_associativity` (`.../cpu31/cache/index3/ways_of_associativity`)
- **Purpose:** Associativity (ways) component of cache geometry.
- **Important value:** `15`.
- **Dependencies:** Used directly in capacity reconstruction with line size/sets/partition.
- **Integration role:** Helps validate that parser handles non-power-of-two-looking values represented in sysfs.
- **Risks:** Implementations that assume typical powers of two may mishandle such values.
- **Study notes:** Although unusual at first glance, it is internally consistent with reported `30720K` size in this fixture.

