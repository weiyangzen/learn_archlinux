# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/physical_line_partition

Source group: `group-030329-1de120012f40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu44` cache `index2` in sysfs fixture data.
- **Important value:** `64` bytes (coherency granularity used for cache operations and accounting).
- **Dependencies/integration:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size` by libvirt capability parsing tests.
- **Risks/study notes:** Wrong line size would distort derived cache capacity and topology checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/id`
- **Purpose:** Stores cache identifier from Linux cacheinfo.
- **Important value:** `8` (cache instance ID, not cache level).
- **Dependencies/integration:** Used with `shared_cpu_list`/`shared_cpu_map` to associate which CPUs share this cache object.
- **Risks/study notes:** Treating `id` as globally stable across systems is risky; fixture is host-specific test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2 cache).
- **Dependencies/integration:** Combined with `type=Unified` and capacity fields to build `<cache level='2' ...>` style capability output.
- **Risks/study notes:** Mislabeling level would break guest capability modeling and NUMA/cache topology expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/number_of_sets`
- **Purpose:** Records set count for this cache.
- **Important value:** `2048`.
- **Dependencies/integration:** Participates in capacity consistency: `sets * ways * line_size * partitions`.
- **Risks/study notes:** Parser should treat it as integer and validate against `size` where tests expect coherent topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/physical_line_partition`
- **Purpose:** Provides partition count per physical line.
- **Important value:** `1`.
- **Dependencies/integration:** Multiplier in cache-size derivation from structural parameters.
- **Risks/study notes:** Non-1 values exist on some platforms; test assumptions should avoid hardcoding this as always `1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `12,44`.
- **Dependencies/integration:** Must align with `shared_cpu_map`; drives cache-sharing topology in generated capabilities.
- **Risks/study notes:** CPU numbering is fixture-specific; list parsing must handle ranges/commas in general, even though this sample is simple.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value:** `00001000,00001000`.
- **Dependencies/integration:** Cross-checks with `shared_cpu_list` (`12,44`) for parser correctness.
- **Risks/study notes:** Endianness/chunk ordering in CPU maps is easy to misinterpret; tests should verify map/list consistency, not just one field.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/size`
- **Purpose:** Declares cache capacity string as exposed by sysfs.
- **Important value:** `1024K` (1 MiB).
- **Dependencies/integration:** Should match structural fields (`2048 * 8 * 64 * 1 = 1,048,576` bytes).
- **Risks/study notes:** Unit parsing (`K`) must be handled exactly as kernel sysfs semantics expected by libvirt tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/type`
- **Purpose:** States cache type classification.
- **Important value:** `Unified` (instruction+data unified cache).
- **Dependencies/integration:** Affects emitted cache type in capabilities and interpretation of hierarchy.
- **Risks/study notes:** Parsers should normalize known tokens (`Data`, `Instruction`, `Unified`) without overfitting case/spacing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata for this cache entry.
- **Important value:** empty content.
- **Dependencies/integration:** Usually not required for cache topology derivation in these tests.
- **Risks/study notes:** Code should tolerate empty files in sysfs fixtures and avoid treating missing payload as parse failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index2/ways_of_associativity`
- **Purpose:** Stores cache associativity.
- **Important value:** `8` (8-way set associative).
- **Dependencies/integration:** Used with sets/line/partition to confirm `size`.
- **Risks/study notes:** Some systems expose special/non-numeric associativity values; this fixture is numeric and should be parsed as integer here.

