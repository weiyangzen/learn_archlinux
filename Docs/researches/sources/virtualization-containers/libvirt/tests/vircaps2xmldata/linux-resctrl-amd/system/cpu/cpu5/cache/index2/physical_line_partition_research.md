# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/physical_line_partition

Source group: `group-030371-e2096dfc4d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/coherency_line_size`
- **Purpose**: Fixture value for Linux sysfs cache attribute `coherency_line_size` for CPU5 cache `index2`.
- **Important symbol/config**: `64` (bytes), typical cache line size.
- **Dependencies**: Consumed by libvirt capability-parsing test logic that reads sysfs-like trees.
- **Integration role**: Helps validate cache geometry serialization in `vircaps2xml` test output.
- **Risks**: Unit mismatch bugs (bytes vs bits) or parser assumptions about numeric format.
- **Study notes**: Use with `number_of_sets` and `ways_of_associativity` to cross-check total cache size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/id`
- **Purpose**: Fixture cache identifier for this cache index.
- **Important symbol/config**: `17`.
- **Dependencies**: Kernel sysfs cache schema (`id` may be used to correlate shared caches).
- **Integration role**: Supports stable cache object identity in parsing/output comparisons.
- **Risks**: Treating `id` as sequential/index-derived can be wrong; it is an explicit attribute.
- **Study notes**: Compare with other CPUs’ same-level cache `id` values to detect sharing topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/level`
- **Purpose**: Declares cache hierarchy level.
- **Important symbol/config**: `2` (L2).
- **Dependencies**: Parser logic that maps cache level/type into capabilities XML.
- **Integration role**: Drives classification (L1/L2/L3) in generated topology.
- **Risks**: Hardcoded assumptions that `index2` always means L2 could fail on other systems.
- **Study notes**: Always trust `level` file over directory index naming.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/number_of_sets`
- **Purpose**: Cache geometry parameter in fixture.
- **Important symbol/config**: `2048` sets.
- **Dependencies**: Combined with line size and associativity for derived size checks.
- **Integration role**: Supports correctness of cache-capacity/topology representation.
- **Risks**: Integer parsing/overflow edge cases in generic parsers.
- **Study notes**: `2048 * 64 * 8 = 1,048,576 bytes` matches `size=1024K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/physical_line_partition`
- **Purpose**: Fixture for cache line partitioning attribute.
- **Important symbol/config**: `1` (no extra partitioning factor).
- **Dependencies**: Linux cacheinfo sysfs semantics.
- **Integration role**: Part of full cache geometry tuple used by capability code.
- **Risks**: Ignoring this field can break size derivation on platforms where value != 1.
- **Study notes**: Keep in formula when validating generalized cache calculations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU-sharing scope for this cache.
- **Important symbol/config**: `5,37` (cache shared by logical CPUs 5 and 37).
- **Dependencies**: Kernel CPU topology exposure.
- **Integration role**: Validates libvirt handling of cache sharing relationships.
- **Risks**: Parser bugs with list/range formats (other fixtures may use ranges like `0-3`).
- **Study notes**: Cross-check with `shared_cpu_map` bitmask for consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of cache-sharing CPUs.
- **Important symbol/config**: `00000020,00000020`.
- **Dependencies**: CPU mask parsing utilities (comma-separated 32-bit chunks).
- **Integration role**: Machine-oriented topology encoding; should represent same set as `shared_cpu_list`.
- **Risks**: Endianness/chunk-order misinterpretation can map wrong CPUs.
- **Study notes**: Here mask aligns with CPUs 5 and 37 (bit 5 in each 32-CPU segment).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/size`
- **Purpose**: Declared cache capacity.
- **Important symbol/config**: `1024K` (1 MiB).
- **Dependencies**: Size-string parser handling `K` suffix.
- **Integration role**: Directly compared/serialized in capability outputs.
- **Risks**: Decimal-vs-binary KB interpretation inconsistencies.
- **Study notes**: Geometrically consistent with sets/line/ways data in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/type`
- **Purpose**: Cache functional type marker.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Enum/string mapping in capability code.
- **Integration role**: Distinguishes data/instruction/unified caches in generated XML.
- **Risks**: Case-sensitive comparisons (`Unified` vs `unified`) can cause regressions.
- **Study notes**: L2 unified is common on AMD; verify parser preserves canonical wording.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/uevent`
- **Purpose**: Placeholder sysfs `uevent` file in fixture.
- **Important symbol/config**: Empty content.
- **Dependencies**: File-walk logic that may enumerate all entries.
- **Integration role**: Ensures parser tolerates optional/empty auxiliary files.
- **Risks**: Code that assumes non-empty file content may fail or log noise.
- **Study notes**: Safe to ignore semantically for cache topology extraction.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/cache/index2/ways_of_associativity`
- **Purpose**: Associativity parameter for cache geometry.
- **Important symbol/config**: `8` ways.
- **Dependencies**: Numeric parser; geometry consistency logic.
- **Integration role**: Used with sets/line/partition to validate capacity/topology export.
- **Risks**: Assumptions that associativity is always power-of-two may not hold universally.
- **Study notes**: Together with other fields confirms this is a 1 MiB 8-way L2 shared by SMT siblings.

