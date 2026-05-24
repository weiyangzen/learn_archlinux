# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/physical_line_partition

Source group: `group-030449-c15509a29d1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/coherency_line_size`
- **Purpose**: Fixture value emulating Linux sysfs cache metadata for CPU6 cache `index3`.
- **Important config/symbol**: `64` bytes cache line size.
- **Dependencies**: Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role**: Helps libvirt test parser build cache topology/capability XML for AMD resctrl scenarios.
- **Risks**: If line size disagrees with derived total size, tests may mask parser bugs or fail unexpectedly.
- **Study note**: 64B is standard x86 cache line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/id`
- **Purpose**: Provides cache instance identifier in sysfs fixture.
- **Important config/symbol**: `4` (cache ID).
- **Dependencies**: Related to shared cache grouping (`shared_cpu_list`/`shared_cpu_map`).
- **Integration role**: Lets tests validate stable cache identity mapping in capability extraction.
- **Risks**: ID semantics are kernel-defined; hardcoding assumptions beyond grouping can be fragile.
- **Study note**: Cache ID is not the same as cache level/index.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this entry.
- **Important config/symbol**: `3` (L3/LLC).
- **Dependencies**: Must align with `type=Unified` and large shared CPU set.
- **Integration role**: Critical for libvirt logic that distinguishes private (L1/L2) vs shared LLC behavior.
- **Risks**: Wrong level would misclassify topology and affect resctrl capability modeling.
- **Study note**: In this fixture, `index3` maps to level 3.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/number_of_sets`
- **Purpose**: Encodes cache set count for geometry.
- **Important config/symbol**: `16384` sets.
- **Dependencies**: Combined with line size and associativity to validate total cache size.
- **Integration role**: Supports parser correctness checks for cache capacity fields.
- **Risks**: Inconsistent geometry values can produce contradictory outputs.
- **Study note**: `16384 * 64 * 16 = 16 MiB`, matching `size=16384K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/physical_line_partition`
- **Purpose**: Captures sysfs partitioning multiplier for line allocation.
- **Important config/symbol**: `1` (no extra partition multiplier).
- **Dependencies**: Part of full capacity equation with sets/line/ways.
- **Integration role**: Ensures fixture mirrors kernel cacheinfo fields expected by readers.
- **Risks**: Often ignored; parsers that assume always `1` may break on uncommon hardware.
- **Study note**: Here it keeps effective capacity unchanged.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Important config/symbol**: `4-7,36-39`.
- **Dependencies**: Must match bitmask in `shared_cpu_map`.
- **Integration role**: Drives topology grouping in libvirt capability generation.
- **Risks**: List/map mismatch can hide parser validation gaps.
- **Study note**: Indicates LLC shared across two core groups (likely SMT siblings across NUMA/CCD layout).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of shared CPUs for this cache.
- **Important config/symbol**: `000000f0,000000f0`.
- **Dependencies**: Equivalent to `shared_cpu_list=4-7,36-39`.
- **Integration role**: Tests parser handling of kernel cpumask formatting.
- **Risks**: Endianness/word-order parsing bugs are common in cpumask consumers.
- **Study note**: `0xF0` sets bits 4-7 in each 32-bit segment.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/size`
- **Purpose**: Declares total cache size as kernel-style string.
- **Important config/symbol**: `16384K` (16 MiB).
- **Dependencies**: Must be coherent with sets, line size, ways, and partition.
- **Integration role**: Used in XML output comparisons for cache capacity reporting.
- **Risks**: Unit parsing (`K`) errors can cause off-by-1024 discrepancies.
- **Study note**: Matches computed geometry exactly in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/type`
- **Purpose**: Specifies cache data/instruction type.
- **Important config/symbol**: `Unified`.
- **Dependencies**: Consistent with L3 behavior in x86 server CPUs.
- **Integration role**: Affects how libvirt labels cache entries in generated capabilities.
- **Risks**: Mis-typed value would alter semantic interpretation (Data/Instruction vs Unified).
- **Study note**: Unified LLC is expected for this class of AMD topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent content in fixture tree.
- **Important config/symbol**: Empty file.
- **Dependencies**: Usually none for cache topology parsing.
- **Integration role**: Preserves realistic sysfs layout completeness for tests.
- **Risks**: If code starts requiring non-empty uevent content, fixture may become stale.
- **Study note**: Empty is normal in many read-only fixture datasets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index3/ways_of_associativity`
- **Purpose**: Provides cache associativity degree.
- **Important config/symbol**: `16` ways.
- **Dependencies**: Works with sets and line size to derive capacity.
- **Integration role**: Important for validating cache geometry parsing, relevant to resctrl/CAT context.
- **Risks**: Associativity misread can propagate into wrong capability descriptions.
- **Study note**: Together with sets and line size, confirms 16 MiB LLC fixture.

