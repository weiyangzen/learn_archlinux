# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/physical_line_partition

Source group: `group-030358-2d7bd7bce96d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/coherency_line_size`
- **Purpose**: Captures sysfs cache coherency granularity for CPU48 L3 (`index3`).
- **Key value**: `64` bytes cache line.
- **Dependencies/role**: Used with sets/ways/size to model cache geometry in `vircaps2xml` test fixtures.
- **Risks**: Unit assumptions (bytes) must match parser expectations; wrong unit breaks derived size checks.
- **Study note**: Cross-check `size = sets * ways * line_size * partitions` with related files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/id`
- **Purpose**: Cache ID for this L3 instance.
- **Key value**: `8`.
- **Dependencies/role**: Helps identify/cache-group mapping across CPUs sharing this cache.
- **Risks**: Treating ID as globally stable across machines is unsafe; it is platform/topology-specific.
- **Study note**: Compare with sibling CPUs’ `index3/id` to confirm shared domain consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/level`
- **Purpose**: Declares cache hierarchy level.
- **Key value**: `3` (L3).
- **Dependencies/role**: Parser logic often branches on level (L1/L2/L3) for capability output.
- **Risks**: Misread as string vs int can affect sorting/normalization in tests.
- **Study note**: Validate index naming (`index3`) is not assumed to equal level in code.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/number_of_sets`
- **Purpose**: Number of cache sets.
- **Key value**: `16384`.
- **Dependencies/role**: Part of geometric reconstruction of cache capacity and associativity.
- **Risks**: Overflow/typing issues if code uses small integer types.
- **Study note**: With ways/line size gives computed capacity alignment against `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/physical_line_partition`
- **Purpose**: Physical line partition count in sysfs cache metadata.
- **Key value**: `1`.
- **Dependencies/role**: Multiplier in cache size geometry formula.
- **Risks**: Some parsers ignore this field; that can cause mismatches on hardware where value > 1.
- **Study note**: Here value is neutral (`1`), so bugs may stay hidden in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Key value**: `16-19,48-51`.
- **Dependencies/role**: Topology grouping for LLC sharing, relevant to resctrl/CAT/CDP capability modeling.
- **Risks**: Parser must correctly handle ranges and comma-separated groups.
- **Study note**: Indicates shared LLC across two CPU number bands (likely SMT/NUMA-related topology).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Key value**: `000f0000,000f0000`.
- **Dependencies/role**: Machine-friendly equivalent of `shared_cpu_list`; useful for consistency checks.
- **Risks**: Endianness/word-order parsing mistakes are common with comma-separated hex masks.
- **Study note**: Should correspond exactly to `shared_cpu_list`; useful for parser validation tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/size`
- **Purpose**: Reported cache capacity string.
- **Key value**: `16384K` (16 MiB nominal).
- **Dependencies/role**: Compared against derived geometry and emitted into capabilities output.
- **Risks**: Unit parsing (`K` vs KiB) ambiguity can cause off-by-1024 interpretation bugs.
- **Study note**: Matches `16384 sets * 16 ways * 64B = 16,777,216B` (16 MiB), confirming consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/type`
- **Purpose**: Cache type classification.
- **Key value**: `Unified`.
- **Dependencies/role**: Affects capability semantics (instruction/data split vs unified caches).
- **Risks**: Case-sensitive matching can break if code expects lowercase/enum normalization.
- **Study note**: Expected for L3 on many x86 systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent metadata for this cache object.
- **Key value**: empty content.
- **Dependencies/role**: Tests parser behavior when optional metadata is absent.
- **Risks**: Code that assumes non-empty uevent text may fail or mis-handle EOF.
- **Study note**: Good fixture signal for robustness against blank sysfs files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index3/ways_of_associativity`
- **Purpose**: Cache associativity (ways).
- **Key value**: `16`.
- **Dependencies/role**: Core geometry input; important for LLC partitioning logic in resctrl contexts.
- **Risks**: Must be parsed as integer, not string token; bad parse impacts size/math and test outputs.
- **Study note**: Aligns with other fields to represent a 16 MiB, 16-way L3 shared cache.

