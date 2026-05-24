# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/physical_line_partition

Source group: `group-030735-303a9766b7da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/coherency_line_size`
- **Purpose**: Captures cache line size for `cpu35` cache `index3` in a libvirt sysfs test fixture.
- **Key value**: `64` (bytes), typical x86 cache line size.
- **Dependencies/links**: Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry.
- **Integration role**: Input to `vircaps2xml` capability parsing for cache topology.
- **Risks**: Unit assumptions (bytes) must match parser expectations.
- **Study note**: Helps confirm alignment-sensitive behavior and cache size derivation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/id`
- **Purpose**: Cache ID within this CPU’s cache index entry.
- **Key value**: `1`.
- **Dependencies/links**: Interpreted alongside `level=3` and sharing fields to identify which LLC instance this logical CPU belongs to.
- **Integration role**: Supports grouping logic in capability XML output.
- **Risks**: ID semantics can vary by kernel/platform; tests depend on fixed fixture meaning.
- **Study note**: Useful when validating per-socket/per-cluster cache grouping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/level`
- **Purpose**: Cache hierarchy level marker.
- **Key value**: `3` (L3 / last-level cache in this context).
- **Dependencies/links**: Interacts with `type=Unified` and sharing data to represent LLC characteristics.
- **Integration role**: Drives capability classification of cache level.
- **Risks**: Cross-architecture interpretation differs; fixture is Linux sysfs-specific.
- **Study note**: Critical for resctrl-related tests, since LLC is relevant for CAT/MBA contexts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/number_of_sets`
- **Purpose**: Encodes cache set count.
- **Key value**: `32768`.
- **Dependencies/links**: Combined with line size, associativity, and partitioning to compute cache capacity.
- **Integration role**: Verifies parser reads detailed cache geometry, not only precomputed `size`.
- **Risks**: Wrong numeric parsing (string/integer) can silently distort derived capacity.
- **Study note**: With other geometry fields, yields `30720K`, matching `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/physical_line_partition`
- **Purpose**: Physical line partition factor in cache size formula.
- **Key value**: `1`.
- **Dependencies/links**: Multiplier in size derivation with sets/ways/line size.
- **Integration role**: Ensures parser supports full sysfs cache geometry schema.
- **Risks**: Often constant, so regressions may go unnoticed unless non-1 fixtures exist.
- **Study note**: Here it acts as neutral multiplier.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Key value**: `1,3,5,...,47` (odd CPUs through 47).
- **Dependencies/links**: Should align with `shared_cpu_map`.
- **Integration role**: Used by capability generation to express cache sharing topology.
- **Risks**: List/map mismatch can indicate fixture or parser inconsistency.
- **Study note**: Pattern suggests one LLC slice shared by the odd-numbered logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Key value**: `aaaa,aaaaaaaa` (hex bitmap).
- **Dependencies/links**: Must correspond to `shared_cpu_list`.
- **Integration role**: Tests parser handling of kernel CPU mask formatting.
- **Risks**: Endianness/bit-order parsing bugs are common with cpumasks.
- **Study note**: Alternating `a` pattern is consistent with odd-CPU membership.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/size`
- **Purpose**: Kernel-reported cache capacity string.
- **Key value**: `30720K`.
- **Dependencies/links**: Should match derived geometry (`64 * 32768 * 15 * 1 = 31,457,280 bytes`).
- **Integration role**: Primary value likely emitted to capability XML; cross-check target for geometry fields.
- **Risks**: String unit parsing (`K`) can differ if parser assumes KiB vs kB semantics.
- **Study note**: Value matches geometry-derived size exactly in KiB terms.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/type`
- **Purpose**: Cache functional type.
- **Key value**: `Unified`.
- **Dependencies/links**: Interpreted with `level=3` to describe LLC behavior.
- **Integration role**: Affects XML cache type classification (`data`/`instruction`/`unified`).
- **Risks**: Incorrect enum mapping can alter guest capability exposure.
- **Study note**: Unified L3 is typical for many server CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent metadata.
- **Key value**: empty.
- **Dependencies/links**: Generally optional for capability parsing.
- **Integration role**: Confirms parser/test behavior when optional sysfs files are blank.
- **Risks**: Code that assumes non-empty content may fail unexpectedly.
- **Study note**: Good negative/edge-case fixture element.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index3/ways_of_associativity`
- **Purpose**: Cache associativity width.
- **Key value**: `15` (15-way).
- **Dependencies/links**: Participates in capacity derivation with sets/line size/partition.
- **Integration role**: Validates parser support for non-power-of-two associativity values.
- **Risks**: Some code paths may incorrectly assume powers of two.
- **Study note**: Non-16 associativity is notable and useful for catching hardcoded assumptions.

