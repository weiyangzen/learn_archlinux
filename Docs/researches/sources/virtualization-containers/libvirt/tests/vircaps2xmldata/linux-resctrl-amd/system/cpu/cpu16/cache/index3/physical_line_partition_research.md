# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/physical_line_partition

Source group: `group-030113-34ce87459923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for cache line size in the fake Linux sysfs cache topology.
- **Key config/symbol:** `64` bytes.
- **Dependencies/integration:** Consumed by libvirt capability parsing tests (`vircaps2xml`) that model host cache properties.
- **Risks:** If mismatched with other cache fields, tests may encode impossible hardware.
- **Study note:** Used in cache capacity consistency checks with sets/ways/partition.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Key config/symbol:** `8`.
- **Dependencies/integration:** Parsed alongside `level`, `type`, `shared_cpu_*` to identify/cache-group topology.
- **Risks:** ID semantics vary by kernel/arch; tests should avoid over-assuming global uniqueness beyond fixture scope.
- **Study note:** Treat as metadata key, not size/perf property.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config/symbol:** `3` (L3).
- **Dependencies/integration:** Drives how libvirt reports last-level cache in capabilities XML.
- **Risks:** Wrong level can misclassify cache (e.g., L2 vs L3) and break topology expectations.
- **Study note:** Correlates with large shared CPU set and unified type, typical for LLC.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/number_of_sets`
- **Purpose:** Cache geometry field for fixture.
- **Key config/symbol:** `16384` sets.
- **Dependencies/integration:** Combined with line size, associativity, partition to derive capacity.
- **Risks:** Inconsistent geometry causes parser/test mismatch.
- **Study note:** With current fields, capacity computes to 16 MiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache geometry parameter.
- **Key config/symbol:** `1`.
- **Dependencies/integration:** Participates in capacity derivation formula.
- **Risks:** Rarely changed in modern x86 fixtures; bad value can silently skew size math.
- **Study note:** Here it acts as neutral multiplier.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing scope for this cache.
- **Key config/symbol:** `16-19,48-51`.
- **Dependencies/integration:** Should align with `shared_cpu_map`; used for topology grouping in tests.
- **Risks:** Divergence from map representation can hide fixture errors.
- **Study note:** Indicates this L3 is shared across 8 logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Key config/symbol:** `000f0000,000f0000`.
- **Dependencies/integration:** Machine-parsable topology input; expected to correspond to `shared_cpu_list`.
- **Risks:** Endianness/chunk interpretation mistakes are common in parsers.
- **Study note:** Appears consistent with CPUs 16–19 and 48–51 across two 32-bit chunks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/size`
- **Purpose:** Declared cache capacity.
- **Key config/symbol:** `16384K` (16 MiB).
- **Dependencies/integration:** Should match derived geometry (`sets * ways * line_size * partition`).
- **Risks:** Human-readable unit parsing (`K`) can differ if code assumes KiB vs kB.
- **Study note:** Current geometry matches exactly: `16384*16*64 = 16,777,216` bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/type`
- **Purpose:** Cache content type classification.
- **Key config/symbol:** `Unified`.
- **Dependencies/integration:** Affects capability reporting and how consumers interpret instruction/data sharing.
- **Risks:** Mislabeling can cause wrong scheduler/NUMA/cache assumptions in upper layers.
- **Study note:** Unified is expected for many L3 caches.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Key config/symbol:** Empty file.
- **Dependencies/integration:** Usually ignored by capability parsers; included for filesystem fidelity.
- **Risks:** If parser unexpectedly requires content, empty fixture may miss behavior.
- **Study note:** Empty uevent files are common in synthetic test trees.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Key config/symbol:** `16` ways.
- **Dependencies/integration:** Used with sets/line size/partition to validate cache size and geometry.
- **Risks:** Non-matching associativity breaks internal consistency checks.
- **Study note:** 16-way associativity is consistent with a 16 MiB shared LLC profile in this fixture.

