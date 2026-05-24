# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/physical_line_partition

Source group: `group-030288-8ec2904d0c67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/coherency_line_size`
- **Purpose:** Fixture for Linux sysfs cache line size for `cpu39` cache `index3`.
- **Key config/symbol:** `64` (bytes per cache line).
- **Dependencies/Integration:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` by libvirt capability parsing tests.
- **Risks/Study notes:** Must stay consistent with total cache size math; wrong line size can distort derived cache geometry in test expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Key config/symbol:** `4`.
- **Dependencies/Integration:** Used by parsers that preserve or compare cache IDs across CPUs/caches.
- **Risks/Study notes:** ID meaning is kernel/platform-defined; tests should avoid over-assuming global uniqueness beyond fixture scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this index.
- **Key config/symbol:** `3` (L3 cache).
- **Dependencies/Integration:** Critical for mapping cache to topology/capabilities XML generation.
- **Risks/Study notes:** Mislabeling level changes semantics (e.g., per-core vs shared last-level behavior).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/number_of_sets`
- **Purpose:** Provides set count in cache geometry.
- **Key config/symbol:** `16384`.
- **Dependencies/Integration:** Combined with line size, associativity, partitioning to validate/derive total size.
- **Risks/Study notes:** Inconsistent set count can silently break geometry consistency checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache partition multiplier field.
- **Key config/symbol:** `1`.
- **Dependencies/Integration:** Included in size formula and parser normalization.
- **Risks/Study notes:** Non-`1` values are less common; this fixture covers the straightforward case only.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Key config/symbol:** `4-7,36-39`.
- **Dependencies/Integration:** Used to reconstruct cache-sharing topology in capability output.
- **Risks/Study notes:** Must align with `shared_cpu_map`; list format parsing (ranges + commas) is a common edge surface.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key config/symbol:** `000000f0,000000f0`.
- **Dependencies/Integration:** Cross-validates `shared_cpu_list`; parser must handle multi-word hex masks.
- **Risks/Study notes:** Endianness/word-order assumptions can cause subtle topology misreads.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/size`
- **Purpose:** Declared cache capacity string.
- **Key config/symbol:** `16384K` (16 MiB).
- **Dependencies/Integration:** Should match geometry fields; here `16384 sets * 16 ways * 64B * 1 = 16 MiB`.
- **Risks/Study notes:** Unit parsing (`K`) and binary/decimal interpretation can differ across codepaths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/type`
- **Purpose:** Cache type classification.
- **Key config/symbol:** `Unified`.
- **Dependencies/Integration:** Affects capability modeling (instruction/data split vs unified cache reporting).
- **Risks/Study notes:** Type mismatches can produce wrong XML structure for cache descriptors.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture.
- **Key config/symbol:** empty file.
- **Dependencies/Integration:** Typically not required for cache geometry parsing; included for filesystem completeness.
- **Risks/Study notes:** Empty value confirms parser should tolerate absent/nonessential metadata.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu39/cache/index3/ways_of_associativity`
- **Purpose:** Associativity width of cache.
- **Key config/symbol:** `16`.
- **Dependencies/Integration:** Core geometry input with sets/line size/partition; supports expected `size`.
- **Risks/Study notes:** Associativity parsing errors can skew derived cache size and LLC characterization.

