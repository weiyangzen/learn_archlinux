# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/cache/index3/physical_line_partition

Source group: `group-030798-394d413295ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu43/cache/index3/coherency_line_size`
- **Purpose:** Captures sysfs cache line size for `cpu43` L3 (`index3`) in the libvirt `vircaps2xml` test fixture.
- **Key value:** `64` bytes, standard x86 cache-line granularity.
- **Dependencies / integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry parsing.
- **Risks / study notes:** If this diverges from other geometry fields, derived cache-size checks can fail or produce inconsistent capabilities XML.

### FILE: `.../cpu43/cache/index3/id`
- **Purpose:** Cache instance identifier for this CPU/cache index entry.
- **Key value:** `1` (logical cache ID, not cache level).
- **Dependencies / integration:** Helps grouping same physical cache across CPUs alongside `shared_cpu_list` / `shared_cpu_map`.
- **Risks / study notes:** Misreading `id` as unique-per-CPU would break shared-cache topology modeling.

### FILE: `.../cpu43/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Key value:** `3` (L3 / LLC).
- **Dependencies / integration:** Drives libvirt host capability cache-level classification.
- **Risks / study notes:** Wrong level would misrepresent topology and may affect scheduling/resource-assignment logic in higher layers.

### FILE: `.../cpu43/cache/index3/number_of_sets`
- **Purpose:** Number of cache sets for this cache.
- **Key value:** `32768`.
- **Dependencies / integration:** Combined with line size and associativity for capacity/shape validation.
- **Risks / study notes:** Geometry mismatch vs `size` can indicate malformed fixture or parser bugs.

### FILE: `.../cpu43/cache/index3/physical_line_partition`
- **Purpose:** Partition count of physical cache line allocation unit.
- **Key value:** `1`.
- **Dependencies / integration:** Part of Linux cacheinfo geometry consumed by capability parsers.
- **Risks / study notes:** Rarely non-1 on common x86; parser assumptions hardcoding `1` could fail on other architectures.

### FILE: `.../cpu43/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Key value:** Odd CPUs `1..47`.
- **Dependencies / integration:** Cross-CPU cache-sharing topology input; should align with `shared_cpu_map`.
- **Risks / study notes:** Non-contiguous patterned mask suggests specific socket/cluster/thread arrangement; code must not assume contiguous ranges.

### FILE: `.../cpu43/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key value:** `aaaa,aaaaaaaa` (alternating-bit pattern matching odd CPUs).
- **Dependencies / integration:** Machine-oriented equivalent of `shared_cpu_list`; useful for parser normalization tests.
- **Risks / study notes:** Endianness/chunk-order handling is error-prone; conversion bugs between map and list are common.

### FILE: `.../cpu43/cache/index3/size`
- **Purpose:** Reported cache capacity string from sysfs.
- **Key value:** `30720K` (30 MiB class LLC).
- **Dependencies / integration:** Should be consistent with geometry fields (`64 * 32768 * 15 * 1 = 30720K`).
- **Risks / study notes:** Unit parsing (`K` vs KiB assumptions) can introduce off-by-factor errors in generated XML.

### FILE: `.../cpu43/cache/index3/type`
- **Purpose:** Cache type classification.
- **Key value:** `Unified` (instructions + data).
- **Dependencies / integration:** Affects emitted cache-type metadata in capabilities output.
- **Risks / study notes:** Treating all L3 as unified may hold on x86 but should remain data-driven for portability.

### FILE: `.../cpu43/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Key value:** Empty content.
- **Dependencies / integration:** Usually ignored for cache topology; included for fixture completeness.
- **Risks / study notes:** Parsers must tolerate empty files without treating as missing/invalid.

### FILE: `.../cpu43/cache/index3/ways_of_associativity`
- **Purpose:** Associativity (number of ways) for this cache.
- **Key value:** `15`.
- **Dependencies / integration:** Core cache-geometry input used with sets and line size.
- **Risks / study notes:** Non-power-of-two associativity is valid; implementations assuming powers of two may mis-handle this fixture.

