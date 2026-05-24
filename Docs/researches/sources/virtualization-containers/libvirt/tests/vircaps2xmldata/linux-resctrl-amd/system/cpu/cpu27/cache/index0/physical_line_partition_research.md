# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/physical_line_partition

Source group: `group-030194-558d76fe601b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/coherency_line_size`
- **Purpose**: Test fixture for sysfs cache metadata consumed by libvirt `vircaps2xml` capability parsing.
- **Key value**: `64` (bytes), cache coherency line size for CPU27 `index0`.
- **Dependencies**: Interpreted together with `size`, `number_of_sets`, `ways_of_associativity`, and `type`.
- **Integration role**: Helps validate that generated capabilities XML reflects cache line granularity.
- **Risks**: If inconsistent with other cache fields, parser or test expectations may mask topology errors.
- **Study notes**: Typical L1D line size; good anchor for verifying AMD fixture realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/id`
- **Purpose**: Fixture for cache instance identity from sysfs.
- **Key value**: `59`.
- **Dependencies**: Correlates with `shared_cpu_list/shared_cpu_map` to represent shared cache domain.
- **Integration role**: Lets tests confirm stable cache object identification/mapping in XML output.
- **Risks**: ID semantics can vary by kernel/platform; tests relying on exact IDs can be brittle.
- **Study notes**: Treat as topology label, not necessarily globally meaningful across hosts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/level`
- **Purpose**: Encodes cache hierarchy level for this cache index.
- **Key value**: `1` (L1).
- **Dependencies**: Must align with `type=Data` and `size=32K` for L1D characterization.
- **Integration role**: Drives hierarchy placement in capability reporting.
- **Risks**: Level/type mismatches would produce misleading CPU cache topology in XML.
- **Study notes**: Confirms `index0` here is L1 data cache, not unified/LLC.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/number_of_sets`
- **Purpose**: Fixture for cache geometry.
- **Key value**: `64` sets.
- **Dependencies**: Combines with line size, associativity, and partition to imply total cache size.
- **Integration role**: Supports parser correctness for low-level cache attributes.
- **Risks**: Internal inconsistency can indicate bad fixture capture or parser assumptions.
- **Study notes**: With other fields, matches 32K (`64 * 64 * 8 * 1`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/physical_line_partition`
- **Purpose**: Captures physical line partition count from sysfs.
- **Key value**: `1`.
- **Dependencies**: Part of cache geometry formula with sets/line size/ways.
- **Integration role**: Ensures parser handles full kernel cache attribute set, even when trivial.
- **Risks**: Often ignored by higher layers; omission bugs may go unnoticed without fixtures like this.
- **Study notes**: Value `1` is common; still important for completeness in test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/shared_cpu_list`
- **Purpose**: Defines CPUs sharing this cache.
- **Key value**: `27,59`.
- **Dependencies**: Should correspond to `shared_cpu_map` bitmask representation.
- **Integration role**: Verifies topology sharing (likely SMT sibling pair) is preserved in capabilities.
- **Risks**: Wrong sharing set distorts scheduler/resource partitioning logic derived from topology.
- **Study notes**: Useful cross-check target when auditing cpulist vs cpumap parsing paths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Key value**: `08000000,08000000`.
- **Dependencies**: Must be logically equivalent to `shared_cpu_list=27,59`.
- **Integration role**: Exercises parser support for kernel cpumap format serialization.
- **Risks**: Endianness/chunk-order parsing mistakes are common in cpumap handling.
- **Study notes**: Good fixture to test consistency between human-readable and bitmask CPU-set inputs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/size`
- **Purpose**: Cache capacity fixture entry.
- **Key value**: `32K`.
- **Dependencies**: Should match computed geometry from sets/ways/line size/partition.
- **Integration role**: Validates XML reports expected L1D size text/value handling.
- **Risks**: Unit parsing (`K` suffix) can cause conversion bugs if code assumes numeric-only fields.
- **Study notes**: Consistent with other geometry fields in this fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/type`
- **Purpose**: Cache type classification fixture.
- **Key value**: `Data`.
- **Dependencies**: Interacts with `level=1`; distinguishes L1D from instruction/unified caches.
- **Integration role**: Ensures capability output preserves cache-type semantics.
- **Risks**: Misclassification changes guest/host tuning decisions based on cache topology.
- **Study notes**: Expect sibling index entry elsewhere for L1 instruction cache on same CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/uevent`
- **Purpose**: Placeholder for sysfs uevent content in fixture tree.
- **Key value**: empty file.
- **Dependencies**: None functionally for cache geometry; may still be traversed by generic collectors.
- **Integration role**: Tests that empty optional sysfs nodes do not break parsing.
- **Risks**: Code that assumes non-empty file content could fail on real systems too.
- **Study notes**: Keep as explicit empty artifact to model kernel-exported but blank nodes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index0/ways_of_associativity`
- **Purpose**: Fixture for cache associativity.
- **Key value**: `8` ways.
- **Dependencies**: Works with sets and line size to define total capacity and shape.
- **Integration role**: Confirms parser captures associativity in capability model.
- **Risks**: Associativity misread can produce incorrect cache descriptors and tuning assumptions.
- **Study notes**: Together with other fields, forms a coherent 32K 8-way L1D profile.

