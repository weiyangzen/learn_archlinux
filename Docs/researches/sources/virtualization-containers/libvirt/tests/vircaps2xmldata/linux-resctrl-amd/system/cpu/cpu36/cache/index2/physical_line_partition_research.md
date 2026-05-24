# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/physical_line_partition

Source group: `group-030266-c31471938503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/coherency_line_size`
- **Purpose**: Captures sysfs cache line size for `cpu36` cache `index2`.
- **Key value**: `64` (bytes), a standard coherency granularity.
- **Dependencies/Integration**: Consumed with sets/ways/size files when libvirt test code reconstructs cache topology.
- **Risks**: Unit assumptions (bytes vs KiB elsewhere) can cause miscalculated cache geometry.
- **Study note**: Cross-check with `number_of_sets`, `ways_of_associativity`, and `size` for internal consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/id`
- **Purpose**: Cache identifier from sysfs.
- **Key value**: `16`.
- **Dependencies/Integration**: May be used to correlate same physical cache across CPUs in topology parsing.
- **Risks**: Treating `id` as globally stable across hosts is unsafe; it is fixture-specific.
- **Study note**: Use with `shared_cpu_list/map` to understand grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/level`
- **Purpose**: Declares cache hierarchy level.
- **Key value**: `2` (L2).
- **Dependencies/Integration**: Drives `<cache level='2'>`-style output in capability/XML conversion tests.
- **Risks**: Mislabeling level would shift expected topology semantics.
- **Study note**: Confirm aligns with size/associativity typical for L2 in this AMD fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/number_of_sets`
- **Purpose**: Number of cache sets.
- **Key value**: `2048`.
- **Dependencies/Integration**: Part of computed capacity formula.
- **Risks**: Parser integer handling/overflow is low risk here but critical in generic code.
- **Study note**: `2048 * 64 * 8 * 1 = 1,048,576` bytes, matching `1024K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/physical_line_partition`
- **Purpose**: Physical line partitions per way.
- **Key value**: `1`.
- **Dependencies/Integration**: Multiplier in cache size derivation.
- **Risks**: Some code ignores this field; safe here because value is 1, but still part of correctness.
- **Study note**: Keep in formula even when neutral.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPUs sharing this cache.
- **Key value**: `4,36`.
- **Dependencies/Integration**: Used for cache sharing topology and thread/core relationship modeling.
- **Risks**: CSV parsing edge cases (ranges vs discrete IDs) in broader fixtures.
- **Study note**: Indicates this cache is shared by two logical CPUs (likely SMT siblings).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of shared CPU set.
- **Key value**: `00000010,00000010`.
- **Dependencies/Integration**: Alternate representation of `shared_cpu_list`; parser consistency check target.
- **Risks**: Endianness/chunk-order interpretation bugs can desync map vs list.
- **Study note**: Should decode to same membership as `4,36`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/size`
- **Purpose**: Reported cache size string.
- **Key value**: `1024K`.
- **Dependencies/Integration**: Compared against computed geometry; emitted in capability data.
- **Risks**: String unit parsing (`K` vs KiB assumptions) can cause off-by-1024 errors.
- **Study note**: Consistent with sets/line/ways values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/type`
- **Purpose**: Cache type classification.
- **Key value**: `Unified`.
- **Dependencies/Integration**: Affects capability model (instruction/data split vs unified cache).
- **Risks**: Wrong enum mapping would alter generated XML semantics.
- **Study note**: Unified L2 is typical in many modern x86 topologies.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/uevent`
- **Purpose**: Sysfs uevent metadata placeholder.
- **Key value**: empty file.
- **Dependencies/Integration**: Validates parser robustness with missing/empty optional metadata.
- **Risks**: Code that assumes non-empty content may fail tests unexpectedly.
- **Study note**: This is an intentional edge case in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/cache/index2/ways_of_associativity`
- **Purpose**: Cache associativity (ways).
- **Key value**: `8`.
- **Dependencies/Integration**: Capacity/geometry derivation and cache characterization.
- **Risks**: Treating as string-only and skipping numeric validation could hide malformed inputs.
- **Study note**: Together with sets and line size confirms a 1 MiB L2 geometry.

