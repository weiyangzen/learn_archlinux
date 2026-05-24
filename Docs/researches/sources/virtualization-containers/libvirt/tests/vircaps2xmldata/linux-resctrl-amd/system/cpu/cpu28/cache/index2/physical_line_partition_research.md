# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/physical_line_partition

Source group: `group-030203-b0481136c7a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/coherency_line_size`
- **Purpose:** Captures L2 cache line size for CPU28 in this sysfs test fixture.
- **Important value/symbols:** `64` (bytes).
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Input to libvirt capability parsing tests (`vircaps2xml`) for cache topology fidelity.
- **Risks:** If parser assumes non-byte units or hardcodes 64B globally, cross-arch behavior can regress.
- **Study notes:** Sanity-check formula: line size participates in reconstructing cache capacity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/id`
- **Purpose:** Stable kernel cache identifier for this cache instance.
- **Important value/symbols:** `40`.
- **Dependencies:** Correlated with other CPUs’ `id` values to detect shared cache objects.
- **Integration role:** Helps test whether libvirt groups shared caches correctly in generated capabilities XML.
- **Risks:** ID semantics are kernel-provided and not guaranteed portable across machines/snapshots.
- **Study notes:** Treat as fixture data, not globally meaningful ordinal.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/level`
- **Purpose:** States cache hierarchy level.
- **Important value/symbols:** `2` (L2).
- **Dependencies:** Used with `type` and `size` to classify cache nodes.
- **Integration role:** Verifies level mapping in libvirt CPU/cache capability output.
- **Risks:** Parser bugs if levels are assumed contiguous or tied to fixed cache types.
- **Study notes:** Confirms this `index2` entry is L2 in this AMD snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/number_of_sets`
- **Purpose:** Records L2 set count.
- **Important value/symbols:** `2048`.
- **Dependencies:** Must align with line size and associativity for size consistency checks.
- **Integration role:** Supports structural cache validation in test data.
- **Risks:** Numeric parsing/overflow issues if code uses narrow types.
- **Study notes:** `2048 * 8 * 64 * 1 = 1,048,576` bytes, matching `1024K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor for cache size derivation.
- **Important value/symbols:** `1`.
- **Dependencies:** Multiplier in kernel cache-size formula with sets/ways/line-size.
- **Integration role:** Ensures test fixture can represent non-1 partition systems if needed.
- **Risks:** Easy to ignore in parser; would break correctness on platforms where value differs.
- **Study notes:** Here it is neutral (`1`), but still semantically important.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L2 cache.
- **Important value/symbols:** `28,60`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Tests cache-sharing topology (likely SMT siblings sharing per-core L2).
- **Risks:** Parser mismatch between list/map formats can cause wrong topology grouping.
- **Study notes:** Useful cross-check anchor when debugging cpumask parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value/symbols:** `10000000,10000000`.
- **Dependencies:** Alternate encoding of `shared_cpu_list`; parser must handle comma-separated cpumask chunks.
- **Integration role:** Validates low-level cpumask decoding path in capability discovery.
- **Risks:** Endianness/chunk-order interpretation bugs are common in mask parsing.
- **Study notes:** Expected to represent CPUs 28 and 60 consistently with `shared_cpu_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/size`
- **Purpose:** Kernel-reported L2 cache capacity string.
- **Important value/symbols:** `1024K`.
- **Dependencies:** Should match derived size from sets/ways/line-size/partition.
- **Integration role:** Tests unit parsing (`K`) and cache-size propagation to XML.
- **Risks:** Unit normalization bugs (`K` vs KiB assumptions) can create subtle mismatches.
- **Study notes:** Consistent with computed 1 MiB for this entry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/type`
- **Purpose:** Declares cache type classification.
- **Important value/symbols:** `Unified`.
- **Dependencies:** Combined with `level` to represent “Unified L2”.
- **Integration role:** Drives XML attributes describing instruction/data sharing behavior.
- **Risks:** Hardcoded expectations (e.g., L2 always unified) reduce portability to unusual CPUs.
- **Study notes:** Typical for modern x86 L2.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata for this cache object.
- **Important value/symbols:** Empty content.
- **Dependencies:** None in this fixture slice.
- **Integration role:** Ensures parser/test paths tolerate empty optional files.
- **Risks:** Code that assumes non-empty key/value lines may fail or mis-handle EOF.
- **Study notes:** Empty here appears intentional in captured test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index2/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important value/symbols:** `8` (8-way).
- **Dependencies:** Participates in derived-size consistency with sets/line-size/partition.
- **Integration role:** Used by capability logic that reports cache geometry.
- **Risks:** Misparsing special values (e.g., “0” or “fully associative” encodings on other systems) is a portability risk.
- **Study notes:** In this fixture it is a straightforward numeric way count.

