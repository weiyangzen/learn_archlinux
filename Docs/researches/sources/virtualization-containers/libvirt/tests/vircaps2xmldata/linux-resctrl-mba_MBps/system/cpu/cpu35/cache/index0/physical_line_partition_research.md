# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index0/physical_line_partition

Source group: `group-030732-851abee6c65e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu35/cache/index0/coherency_line_size`
- **Purpose:** Captures cache line size (`64` bytes) for CPU35 cache `index0`.
- **Important symbols/config:** `64` is the line granularity used in cache geometry calculations.
- **Dependencies/integration role:** Works with `number_of_sets`, `ways_of_associativity`, and `size` to form a self-consistent L1D description consumed by `vircaps2xmldata` test fixtures.
- **Risks/study notes:** If line size mismatches other geometry values, capability parsing tests may model impossible hardware.

### FILE: `.../cpu35/cache/index0/id`
- **Purpose:** Kernel-exported cache identifier (`74`) for this cache instance.
- **Important symbols/config:** Numeric `id` is mainly an instance label, not a geometry attribute.
- **Dependencies/integration role:** Can help grouping/dedup logic in parsers when multiple cache entries exist.
- **Risks/study notes:** IDs may be host/kernel-specific; tests should avoid overfitting to exact numeric identity unless required.

### FILE: `.../cpu35/cache/index0/level`
- **Purpose:** Indicates cache hierarchy level (`1`).
- **Important symbols/config:** `1` marks this as L1 cache.
- **Dependencies/integration role:** Combined with `type=Data` to identify this as L1D for capability XML generation.
- **Risks/study notes:** Wrong level would misclassify cache topology and affect downstream scheduling/capability interpretation.

### FILE: `.../cpu35/cache/index0/number_of_sets`
- **Purpose:** Exposes number of cache sets (`64`).
- **Important symbols/config:** Set count contributes directly to capacity formula.
- **Dependencies/integration role:** With line size `64`, partition `1`, associativity `12` -> `64*64*1*12 = 49152` bytes (`48K`), matching `size`.
- **Risks/study notes:** Internal inconsistency against `size` is a key fixture-quality signal.

### FILE: `.../cpu35/cache/index0/physical_line_partition`
- **Purpose:** Reports physical line partitions (`1`), typically no partitioning.
- **Important symbols/config:** Multiplier in cache size computation.
- **Dependencies/integration role:** Used alongside sets/ways/line-size to validate declared cache capacity.
- **Risks/study notes:** Non-`1` values are rarer and can expose parser assumptions.

### FILE: `.../cpu35/cache/index0/shared_cpu_list`
- **Purpose:** Lists logical CPUs sharing this cache: `11,35`.
- **Important symbols/config:** Human-readable sibling list, likely SMT pair sharing L1D.
- **Dependencies/integration role:** Topology input for building cache-sharing relationships in capabilities output.
- **Risks/study notes:** Parser must correctly split comma lists and preserve ordering/semantics.

### FILE: `.../cpu35/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs: `0008,00000800`.
- **Important symbols/config:** Hex bitmap encoding of the same sharing domain as `shared_cpu_list`.
- **Dependencies/integration role:** Alternative representation for topology reconstruction/validation.
- **Risks/study notes:** Endianness/segment parsing bugs are common; cross-check with `shared_cpu_list` is important.

### FILE: `.../cpu35/cache/index0/size`
- **Purpose:** Declares cache capacity (`48K`).
- **Important symbols/config:** Human-readable size unit (`K`) must be parsed correctly.
- **Dependencies/integration role:** Should match derived geometry (`64*64*1*12 = 48KiB`); used in final capability descriptors.
- **Risks/study notes:** Unit handling (`K` vs KiB interpretation) can cause subtle off-by-factor issues.

### FILE: `.../cpu35/cache/index0/type`
- **Purpose:** Cache type is `Data`.
- **Important symbols/config:** Distinguishes this entry from `Instruction` or `Unified` caches.
- **Dependencies/integration role:** Combined with `level=1` to classify L1D in output XML.
- **Risks/study notes:** Mis-typed cache kind impacts NUMA/cache-aware policy decisions.

### FILE: `.../cpu35/cache/index0/uevent`
- **Purpose:** Sysfs uevent payload placeholder; here it is empty.
- **Important symbols/config:** Empty content is itself meaningful for fixture completeness.
- **Dependencies/integration role:** Usually non-critical for cache capability extraction; present to mirror sysfs tree shape.
- **Risks/study notes:** Parsers should tolerate empty files without treating them as missing/corrupt.

### FILE: `.../cpu35/cache/index0/ways_of_associativity`
- **Purpose:** Reports associativity (`12` ways).
- **Important symbols/config:** Key cache geometry parameter and size multiplier.
- **Dependencies/integration role:** Validates `size` with sets/line/partition, supports realistic L1D profile in tests.
- **Risks/study notes:** Non-power-of-two associativity (like 12) is valid; code must not assume powers of two only.

