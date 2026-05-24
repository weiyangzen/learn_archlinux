# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/physical_line_partition

Source group: `group-030553-130faf005164`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache coherency line size for CPU11 cache `index3`.
- **Important config:** `64` (bytes), a standard cache line size used in cache geometry calculations.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` when libvirt test code reconstructs cache topology.
- **Integration role:** Helps `vircaps2xmldata` tests validate capability XML generation from host-like cache metadata.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch against derived size could indicate inconsistent fixture.
- **Study notes:** Verify whether libvirt parser treats this as integer bytes and whether it cross-checks against total cache size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs-style layout.
- **Important config:** `1` (cache ID).
- **Dependencies:** Interpreted alongside `shared_cpu_list/map` to group CPUs sharing the same cache.
- **Integration role:** Supports deterministic cache object identity in XML conversion tests.
- **Risks:** ID semantics can vary by kernel/topology; tests must avoid overfitting to this exact numeric value.
- **Study notes:** Confirm whether libvirt uses `id` only for grouping or also for ordering/output stability.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for `index3`.
- **Important config:** `3` (L3 cache).
- **Dependencies:** Combined with `type` and sharing fields to classify last-level shared cache.
- **Integration role:** Drives expected XML attributes for cache level in host capabilities output.
- **Risks:** If parser maps `index3` implicitly to level, this file may be redundant but still authoritative; inconsistencies should fail tests.
- **Study notes:** Check if `index` name or `level` file is source of truth in libvirt code.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/number_of_sets`
- **Purpose:** Cache geometry field (set count) for modeled L3 cache.
- **Important config:** `32768` sets.
- **Dependencies:** Works with line size and associativity to approximate total capacity.
- **Integration role:** Validates that parser can ingest numeric geometry from sysfs fixture.
- **Risks:** Potential mismatch with other geometry fields (derived size may not exactly equal reported `size` due to representation/vendor quirks).
- **Study notes:** Useful to test parser tolerance: whether libvirt trusts explicit `size` vs deriving size from geometry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache parameter for physical line partitioning.
- **Important config:** `1`.
- **Dependencies:** Typically part of cache geometry metadata set; may be optional in higher-level consumers.
- **Integration role:** Ensures parser handles complete sysfs cache directory, including less-used files.
- **Risks:** Field may be ignored by libvirt; stale/unparsed data could hide regressions if tests never assert on it.
- **Study notes:** Check if this value is emitted into XML or only read-and-discarded.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important config:** `1,3,5,...,47` (odd logical CPUs in range shown).
- **Dependencies:** Should correspond to `shared_cpu_map`; both represent the same cpuset in different formats.
- **Integration role:** Key for validating cache-sharing topology in generated capabilities.
- **Risks:** Parser bugs around list parsing (ranges, commas) or CPU indexing assumptions; odd-only set may surface SMT/topology assumptions.
- **Study notes:** Good edge pattern for verifying cpuset normalization and ordering behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config:** `aaaa,aaaaaaaa` (hex cpumask chunks).
- **Dependencies:** Must align semantically with `shared_cpu_list`.
- **Integration role:** Exercises mask parser path where libvirt may prefer cpumap over list (or cross-validate both).
- **Risks:** Endianness/chunk-order interpretation mistakes can silently mis-map CPU sharing.
- **Study notes:** Confirm exact cpumask parsing logic and whether commas split 32-bit groups or architecture-specific widths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/size`
- **Purpose:** Reported total cache capacity string for this cache index.
- **Important config:** `30720K` (30 MiB nominal L3).
- **Dependencies:** Compared conceptually with geometry fields; parser must handle `K` suffix.
- **Integration role:** Likely directly mapped to capability XML cache size attribute.
- **Risks:** Unit parsing bugs (`K` vs KiB), integer overflow in smaller types, or mismatch with geometry-derived values.
- **Study notes:** Verify whether libvirt stores raw string, normalized bytes, or KiB integer internally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/type`
- **Purpose:** Cache content type classification.
- **Important config:** `Unified`.
- **Dependencies:** Interacts with `level` to characterize cache as unified L3 (not instruction/data split).
- **Integration role:** Affects XML cache type field and possibly scheduling/resource partition logic downstream.
- **Risks:** Case-sensitive parsing or unexpected enum values across kernels.
- **Study notes:** Confirm accepted type vocabulary in libvirt (`Data`, `Instruction`, `Unified`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent payload for this cache object.
- **Important config:** Empty content.
- **Dependencies:** None functionally expected for cache topology parsing.
- **Integration role:** Ensures fixture mirrors real directory structure even when file has no meaningful data.
- **Risks:** Parser should ignore empty file safely; brittle code might assume non-empty metadata.
- **Study notes:** Good negative-case coverage for optional/blank sysfs files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index3/ways_of_associativity`
- **Purpose:** Associativity value for cache geometry.
- **Important config:** `15` ways.
- **Dependencies:** Combined with sets and line size for geometry consistency checks.
- **Integration role:** Feeds cache description fidelity in capabilities transformation tests.
- **Risks:** Non-power-of-two-looking value can expose assumptions in parser/math logic.
- **Study notes:** Validate whether libvirt treats this strictly numeric and whether it handles atypical associativity values robustly.

