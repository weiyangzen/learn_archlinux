# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/shared_cpu_list

Source group: `group-029888-83be269b8f9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/id`
- **Purpose**: Mock sysfs cache identifier for a specific cache instance in libvirt `vircaps2xml` test data.
- **Important symbol/value**: `2` (cache ID as exposed by kernel sysfs).
- **Dependencies**: Interpreted together with sibling files in `index1` (`level`, `type`, `size`, sharing metadata).
- **Integration role**: Helps libvirt tests verify cache topology parsing and XML emission stability.
- **Risks**: Cache IDs are platform/kernel-dependent; hardcoded fixtures can drift from real hosts.
- **Study notes**: Treat as fixture data, not a universal semantic ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/value**: `1` (L1 cache).
- **Dependencies**: Meaningful only when combined with `type` (here instruction cache) and `size`.
- **Integration role**: Drives expected `<cache level='1' ...>` style output in capability conversion tests.
- **Risks**: Wrong level would misrepresent topology and invalidate parser/output expectations.
- **Study notes**: Cross-check with `type=Instruction` to recognize this as L1I data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing set for this cache.
- **Important symbol/value**: `4-5` (cache shared by logical CPUs 4 and 5).
- **Dependencies**: Should align with `shared_cpu_map` and CPU directory context (`cpu5`).
- **Integration role**: Used by tests validating cache-sharing topology extraction.
- **Risks**: Inconsistency with bitmap form can cause ambiguous or flaky expectations.
- **Study notes**: Indicates sibling-thread/shared-cache relationship for this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/shared_cpu_map`
- **Purpose**: Bitmap-form CPU sharing set for the cache.
- **Important symbol/value**: `30` (sysfs-style CPU map string; corresponds to same sharing set as list form in this fixture).
- **Dependencies**: Must stay consistent with `shared_cpu_list=4-5`.
- **Integration role**: Exercises parser handling of kernel-style CPU masks.
- **Risks**: Map encoding interpretation bugs (endianness/chunking/hex parsing) can break topology mapping.
- **Study notes**: Validate parser logic against both list and map representations, not just one.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/size`
- **Purpose**: Cache capacity field for this cache entry.
- **Important symbol/value**: `32K`.
- **Dependencies**: Interpreted with `level=1` and `type=Instruction`.
- **Integration role**: Expected to flow into generated capabilities XML cache size attributes/elements.
- **Risks**: Unit parsing (`K`) must be consistent; normalization bugs can alter numeric output.
- **Study notes**: Good fixture for testing size string parsing and canonicalization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index1/type`
- **Purpose**: Cache functional type indicator.
- **Important symbol/value**: `Instruction`.
- **Dependencies**: Complements `level` and `size` to fully define cache class.
- **Integration role**: Ensures libvirt emits/handles instruction-vs-data cache distinctions in capabilities.
- **Risks**: Case/enum mapping mismatches (`Instruction` vs internal enum names) can cause conversion defects.
- **Study notes**: Confirms this fixture models an L1 instruction cache shared across CPUs 4 and 5.

