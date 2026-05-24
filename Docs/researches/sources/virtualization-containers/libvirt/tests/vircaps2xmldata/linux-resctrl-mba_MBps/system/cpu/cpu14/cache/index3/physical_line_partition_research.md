# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/cache/index3/physical_line_partition

Source group: `group-030574-177f3b3d0235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu14/cache/index3/coherency_line_size`
- **Purpose:** Captures sysfs L3 cache coherency line size for `cpu14` in this libvirt test fixture.
- **Important value:** `64` bytes (common cache-line width).
- **Dependencies:** Linux sysfs cache topology format; libvirt test readers expecting numeric text.
- **Integration role:** Feeds capability synthesis (`vircaps2xml`) so generated host cache XML reflects line-size granularity.
- **Risks:** Unit assumptions (bytes) and string-to-int parsing errors could misreport cache traits.
- **Study notes:** Cross-check with `size/sets/associativity` for internal consistency of the mocked topology.

### FILE: `.../cpu14/cache/index3/id`
- **Purpose:** Provides cache instance identifier within sysfs cache index data.
- **Important value:** `0`.
- **Dependencies:** Kernel-exported `id` semantics (not always globally unique across all levels/vendors).
- **Integration role:** Helps grouping/deduplicating shared caches across CPUs in capability extraction.
- **Risks:** Treating `id` as globally unique can create false merges/splits.
- **Study notes:** Interpret together with `shared_cpu_list/map`, not in isolation.

### FILE: `.../cpu14/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies:** Sysfs numeric level convention.
- **Integration role:** Determines XML placement/category for this cache object.
- **Risks:** Wrong level would skew host topology (e.g., LLC vs private cache behavior).
- **Study notes:** Validate against `type=Unified` and broad `shared_cpu_list`, which both align with LLC traits.

### FILE: `.../cpu14/cache/index3/number_of_sets`
- **Purpose:** Exposes cache set count for the indexed cache.
- **Important value:** `32768`.
- **Dependencies:** Numeric parsing and kernel-reported cache geometry.
- **Integration role:** Part of structural cache metadata potentially used in reporting/validation.
- **Risks:** Overflow or incorrect arithmetic if consumers recompute size from geometry.
- **Study notes:** Geometry check: `32768 sets * 15 ways * 64B ≈ 30 MiB`, matching `size=30720K`.

### FILE: `.../cpu14/cache/index3/physical_line_partition`
- **Purpose:** Reports physical line partitioning factor.
- **Important value:** `1`.
- **Dependencies:** Sysfs cacheinfo field presence/format.
- **Integration role:** Completes cache geometry tuple used by low-level capability modeling.
- **Risks:** Often overlooked field; missing handling can break exact size derivations.
- **Study notes:** `1` indicates no extra partition multiplier in size geometry.

### FILE: `.../cpu14/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** `0,2,4,...,46` (24 logical CPUs, even-numbered set).
- **Dependencies:** Kernel cpulist formatting; parser support for ranges/lists.
- **Integration role:** Defines cache-sharing domain, critical for NUMA/scheduling/capability interpretation.
- **Risks:** Parser bugs around list syntax can corrupt sharing topology.
- **Study notes:** Even-only membership suggests pairing with sibling thread set elsewhere (common SMT topology pattern).

### FILE: `.../cpu14/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `5555,55555555`.
- **Dependencies:** Kernel cpumap representation (hex groups, comma-separated).
- **Integration role:** Alternate machine-readable equivalent to `shared_cpu_list`; useful for consistency checks.
- **Risks:** Endianness/bit-order misunderstandings can invert CPU membership.
- **Study notes:** Should correspond exactly to `shared_cpu_list`; good candidate for parser unit tests.

### FILE: `.../cpu14/cache/index3/size`
- **Purpose:** Declares total cache capacity.
- **Important value:** `30720K` (30 MiB).
- **Dependencies:** Sysfs size suffix parsing (`K` units).
- **Integration role:** Surfaces LLC capacity in generated capabilities XML.
- **Risks:** KB vs KiB interpretation ambiguity if parser is sloppy.
- **Study notes:** Consistent with sets/ways/line-size tuple in this fixture.

### FILE: `.../cpu14/cache/index3/type`
- **Purpose:** Indicates cache data type classification.
- **Important value:** `Unified`.
- **Dependencies:** Kernel enum strings (`Data`, `Instruction`, `Unified`).
- **Integration role:** Influences XML cache type tagging and downstream interpretation.
- **Risks:** Case-sensitive string handling or unsupported enum values can break parsing.
- **Study notes:** Expected for many L3/LLC designs.

### FILE: `.../cpu14/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs node.
- **Important value:** empty content.
- **Dependencies:** Reader tolerance for empty files.
- **Integration role:** Usually non-essential for cache capability logic; presence mirrors real sysfs layout.
- **Risks:** Consumers assuming non-empty text may fail on realistic empty fixtures.
- **Study notes:** Keep as empty to test robustness against optional metadata absence.

### FILE: `.../cpu14/cache/index3/ways_of_associativity`
- **Purpose:** Reports cache associativity (ways).
- **Important value:** `15`.
- **Dependencies:** Sysfs numeric field parsing.
- **Integration role:** Completes geometry for cache characterization in host capabilities.
- **Risks:** Non-power-of-two value may expose assumptions in simplistic parsers.
- **Study notes:** Matches computed 30 MiB when combined with sets and line size; good integrity anchor for this fixture.

