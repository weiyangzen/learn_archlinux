# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index3/physical_line_partition

Source group: `group-030623-65b1f5f8bf19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu20/cache/index3/coherency_line_size`)
- **Purpose**: Fixture value for sysfs cache line size of CPU20 L3 cache.
- **Important config**: `64` (bytes), consistent with typical x86 LLC line size.
- **Dependencies / integration**: Read via `virCapabilitiesInitCaches()` through file-wrapper-mapped `/sys/devices/system`; contributes to cache geometry validation in `vircaps2xmltest`.
- **Risks**: If changed without coordinated `size/sets/ways` updates, fixture may represent impossible cache geometry.
- **Study notes**: Pairs with `number_of_sets=32768`, `ways_of_associativity=15`, `physical_line_partition=1`.

### `id` (`.../cpu20/cache/index3/id`)
- **Purpose**: Cache bank identifier for this L3 instance.
- **Important config**: `0`, matching the even-CPU shared LLC group.
- **Dependencies / integration**: Drives `<bank id='0' level='3' ...>` in expected `vircaps-x86_64-resctrl-mba_MBps.xml`.
- **Risks**: Mismatch against `shared_cpu_list` would break bank grouping semantics.
- **Study notes**: Neighbor `cpu21/index3/id=1` confirms two LLC domains (even vs odd CPUs).

### `level` (`.../cpu20/cache/index3/level`)
- **Purpose**: Declares cache hierarchy level.
- **Important config**: `3` (LLC).
- **Dependencies / integration**: Parser maps to `<bank ... level='3'>` and ties to resctrl/monitor features associated with LLC.
- **Risks**: Wrong level would misclassify bank (e.g., L2 vs L3) and alter capability XML structure.
- **Study notes**: This fixture also contains many L2 banks; level is key for correct separation.

### `number_of_sets` (`.../cpu20/cache/index3/number_of_sets`)
- **Purpose**: Cache geometry component.
- **Important config**: `32768` sets.
- **Dependencies / integration**: Combined with line size, partitioning, and ways to derive total cache size.
- **Risks**: Inconsistent value causes geometry/size contradictions.
- **Study notes**: `32768 * 15 * 64 * 1 = 31,457,280 B = 30 MiB`, matching `size=30720K`.

### `physical_line_partition` (`.../cpu20/cache/index3/physical_line_partition`)
- **Purpose**: Cache partition multiplier in Linux sysfs geometry model.
- **Important config**: `1`.
- **Dependencies / integration**: Participates in cache-size derivation logic from sysfs attributes.
- **Risks**: Non-`1` here would require aligned recomputation of `size`.
- **Study notes**: Value keeps geometry straightforward in this test fixture.

### `shared_cpu_list` (`.../cpu20/cache/index3/shared_cpu_list`)
- **Purpose**: Canonical CPU list sharing this LLC bank.
- **Important config**: `0,2,4,...,46` (all even logical CPUs).
- **Dependencies / integration**: Becomes `<bank ... cpus='0,2,4,...,46'>` and aligns with NUMA/cache control grouping.
- **Risks**: Drift from `shared_cpu_map` or from topology CPU set causes inconsistent capability output.
- **Study notes**: Sister bank (id=1) uses odd CPUs, modeling dual-socket/dual-LLC split.

### `shared_cpu_map` (`.../cpu20/cache/index3/shared_cpu_map`)
- **Purpose**: Bitmask form of shared CPUs for the cache.
- **Important config**: `5555,55555555` (hex mask pattern for even CPUs).
- **Dependencies / integration**: Alternative representation of `shared_cpu_list`; parser/tooling may consume either depending on codepath.
- **Risks**: Mask/list inconsistency is easy to miss and can create subtle parser test failures.
- **Study notes**: Complementary odd-CPU mask in `cpu21` is `aaaa,aaaaaaaa`.

### `size` (`.../cpu20/cache/index3/size`)
- **Purpose**: Total LLC size string as exposed by sysfs.
- **Important config**: `30720K` (30 MiB).
- **Dependencies / integration**: Converted into `<bank ... size='30' unit='MiB'>` in expected capabilities XML.
- **Risks**: Unit parsing sensitivity (`K` vs `KiB` semantics in code) can cause off-by-factor issues if fixture format changes.
- **Study notes**: Matches derived geometry from sets/ways/line/partition.

### `type` (`.../cpu20/cache/index3/type`)
- **Purpose**: Cache functional type marker.
- **Important config**: `Unified`.
- **Dependencies / integration**: Maps to libvirt cache type `both` in output XML for host cache bank/control.
- **Risks**: Unexpected strings (`Instruction`, `Data`) would alter emitted cache type and potentially control applicability.
- **Study notes**: Consistent with LLC used for code+data occupancy/partitioning.

### `uevent` (`.../cpu20/cache/index3/uevent`)
- **Purpose**: Placeholder sysfs uevent file in fixture tree.
- **Important config**: Empty content.
- **Dependencies / integration**: Presence mirrors real sysfs layout; cache parsing in this test path does not depend on payload.
- **Risks**: If future parser starts requiring uevent keys, empty fixture could become insufficient.
- **Study notes**: Treat as structural completeness, not semantic input (currently).

### `ways_of_associativity` (`.../cpu20/cache/index3/ways_of_associativity`)
- **Purpose**: Associativity count for LLC geometry and allocation math.
- **Important config**: `15`.
- **Dependencies / integration**: Correlates with resctrl/CDP control capacity; expected XML shows `maxAllocs='15'` for L3 cache and MBA nodes in this scenario.
- **Risks**: Changing ways impacts both cache size derivation and allocation limits; must stay synchronized with expected XML and schemata fixtures.
- **Study notes**: Deliberately non-power-of-two-like value here exercises parser/formatter assumptions.

