# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/cache/index3/physical_line_partition

Source group: `group-030721-adcf24fa670d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu33/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache metadata (`/sys/devices/system/cpu/.../cache/index3`) used by libvirt `vircaps2xml` tests.
- **Important symbol/config:** `64` bytes cache line size.
- **Dependencies/role:** Combined with sets/associativity to model L3 geometry in generated capabilities XML.
- **Risks:** Unit assumptions (bytes) must stay consistent; parser bugs here can skew computed cache size.
- **Study notes:** Cross-check with other fields: `64 * 32768 * 15 * 1 = 30720K` (matches `size`).

### FILE: `.../cpu33/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important symbol/config:** `1`.
- **Dependencies/role:** Helps distinguish cache objects when multiple last-level caches exist.
- **Risks:** Treating `id` as globally unique vs socket-local can cause incorrect topology grouping.
- **Study notes:** Interpret alongside `shared_cpu_*`, not in isolation.

### FILE: `.../cpu33/cache/index3/level`
- **Purpose:** Declares cache hierarchy level in test input.
- **Important symbol/config:** `3` (L3).
- **Dependencies/role:** Drives XML classification of this cache as last-level/shared cache.
- **Risks:** Misread level as index; level/index are different concepts.
- **Study notes:** `index3` path name is kernel cache index, not necessarily “level 3” by itself.

### FILE: `.../cpu33/cache/index3/number_of_sets`
- **Purpose:** Set count for cache geometry fixture.
- **Important symbol/config:** `32768`.
- **Dependencies/role:** Used with line size, associativity, partition to validate total cache capacity.
- **Risks:** Integer parsing/overflow or string-trimming issues could corrupt derived size.
- **Study notes:** This is a strong consistency anchor for geometry checks.

### FILE: `.../cpu33/cache/index3/physical_line_partition`
- **Purpose:** Partition factor in cache size formula.
- **Important symbol/config:** `1`.
- **Dependencies/role:** Multiplier in effective cache capacity computation.
- **Risks:** Some code paths ignore this field; that would be wrong for non-`1` systems.
- **Study notes:** Here it is neutral, but parser support still matters for portability.

### FILE: `.../cpu33/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `1,3,5,...,47` (odd CPUs only, 24 logical CPUs).
- **Dependencies/role:** Critical for topology grouping in capabilities output.
- **Risks:** List parser must handle long comma-separated ranges/items correctly.
- **Study notes:** Pattern suggests one LLC shared by a specific SMT/NUMA subset.

### FILE: `.../cpu33/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPU set.
- **Important symbol/config:** `aaaa,aaaaaaaa`.
- **Dependencies/role:** Alternate representation of `shared_cpu_list`; parser may prefer one or cross-validate both.
- **Risks:** Endianness/segment parsing mistakes are common with cpumasks.
- **Study notes:** Hex `a` pattern (`1010`) aligns with odd-CPU sharing pattern.

### FILE: `.../cpu33/cache/index3/size`
- **Purpose:** Reported cache capacity string in fixture.
- **Important symbol/config:** `30720K`.
- **Dependencies/role:** Directly emitted/validated in capabilities conversion tests.
- **Risks:** Suffix parsing (`K`) and base (KiB-style vs decimal) handling can diverge.
- **Study notes:** Matches computed geometry from other files, indicating internally consistent test data.

### FILE: `.../cpu33/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies/role:** Affects XML cache type field (vs Instruction/Data split caches).
- **Risks:** Case-sensitive parsing or enum mismatches can misclassify.
- **Study notes:** Expected for many L3 caches.

### FILE: `.../cpu33/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file.
- **Important symbol/config:** Empty content.
- **Dependencies/role:** Ensures test coverage for empty optional sysfs files.
- **Risks:** Code assuming non-empty file may fail or mis-handle EOF.
- **Study notes:** Useful negative-path fixture; should be safely ignorable.

### FILE: `.../cpu33/cache/index3/ways_of_associativity`
- **Purpose:** Associativity value for cache geometry.
- **Important symbol/config:** `15` ways.
- **Dependencies/role:** Multiplier in computed capacity and cache characterization.
- **Risks:** Non-power-of-two values can expose parser assumptions/validation bugs.
- **Study notes:** Together with sets/line size yields the reported `30720K`, so this value is intentional and important.

