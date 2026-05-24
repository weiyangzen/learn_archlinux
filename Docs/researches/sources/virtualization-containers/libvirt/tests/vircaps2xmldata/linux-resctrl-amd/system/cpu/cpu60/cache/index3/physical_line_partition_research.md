# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index3/physical_line_partition

Source group: `group-030456-e75f57ed0e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Sysfs cache attribute fixture for libvirt capability parsing tests (`vircaps2xmldata`).
- **Key config/symbol:** `64` (bytes per cache line), standard unit used in cache geometry calculations.
- **Dependencies/integration:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache-size consistency in parser output.
- **Risks/study notes:** Unit is implicit (bytes); parser/test code must not treat as KB.

### `id`
- **Purpose:** Captures Linux cache instance identifier for CPU60 `index3`.
- **Key config/symbol:** `10` (cache ID).
- **Dependencies/integration:** Correlates cache objects shared across CPUs when building topology/capability XML.
- **Risks/study notes:** ID stability is platform/kernel dependent; tests should avoid assuming global semantic meaning beyond identity grouping.

### `level`
- **Purpose:** Encodes cache hierarchy level for this cache entry.
- **Key config/symbol:** `3` (L3 cache).
- **Dependencies/integration:** Drives XML classification of cache level in libvirt capability generation.
- **Risks/study notes:** Misclassification (e.g., treating as L2) would break topology and resctrl-related expectations.

### `number_of_sets`
- **Purpose:** Part of cache geometry description.
- **Key config/symbol:** `16384` sets.
- **Dependencies/integration:** Combined with line size/associativity/partition to derive total cache size.
- **Risks/study notes:** Large integer parsing and exact arithmetic matter for deterministic fixture validation.

### `physical_line_partition`
- **Purpose:** Reports number of physical partitions per cache line.
- **Key config/symbol:** `1` (no extra partitioning factor).
- **Dependencies/integration:** Multiplier in cache size computation.
- **Risks/study notes:** Easy to ignore in implementations; doing so is safe here only because value is 1.

### `shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this cache.
- **Key config/symbol:** `28-31,60-63` (8 logical CPUs share this cache).
- **Dependencies/integration:** Used to construct cache-sharing topology in capabilities XML and resctrl-related test expectations.
- **Risks/study notes:** Range parsing must support comma-separated spans.

### `shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs for same cache object.
- **Key config/symbol:** `f0000000,f0000000` (hex mask across multiple words).
- **Dependencies/integration:** Alternate representation of `shared_cpu_list`; useful for parser cross-checks.
- **Risks/study notes:** Endianness/word-order interpretation can cause subtle bugs if parser assumes a single word.

### `size`
- **Purpose:** Declared cache capacity string from sysfs.
- **Key config/symbol:** `16384K` (16 MiB).
- **Dependencies/integration:** Should match derived size from geometry fields: `16384 sets * 64B * 16 ways * 1 = 16,777,216B`.
- **Risks/study notes:** Suffix parsing (`K`) and KiB-vs-KB handling must be consistent in tests.

### `type`
- **Purpose:** Cache type classification.
- **Key config/symbol:** `Unified` (single cache for instruction+data).
- **Dependencies/integration:** Maps to cache-type enums/strings in generated capabilities XML.
- **Risks/study notes:** Case-sensitive comparisons may break portability if input variants appear.

### `uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Key config/symbol:** Empty content.
- **Dependencies/integration:** Ensures parser/test path tolerates empty optional files.
- **Risks/study notes:** Code that assumes non-empty lines may fail on this realistic empty fixture.

### `ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Key config/symbol:** `16` (16-way associative).
- **Dependencies/integration:** Core geometry field used with sets and line size for capacity validation.
- **Risks/study notes:** Must be parsed as integer; incorrect handling breaks derived-size consistency checks.

