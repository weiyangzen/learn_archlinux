# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/shared_cpu_list

Source group: `group-029877-0dbae046ca32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/id`
- **Purpose**: Supplies the cache ID for `cpu3/cache/index0` in a sysfs-like test fixture.
- **Important symbol/config**: Value `1` (cache identifier).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, sharing fields).
- **Integration role**: Helps libvirt cache-topology parsing tests verify stable cache identity handling.
- **Risks**: If ID semantics differ across kernels/architectures, tests may overfit this fixture shape.
- **Study notes**: Treat as data fixture input, not executable logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: Value `1` (L1 cache).
- **Dependencies**: Meaningful with `type=Data` and `size=32K`.
- **Integration role**: Supports vircaps2xml validation of L1 cache reporting in generated capability XML.
- **Risks**: Incorrect level values can silently skew topology assertions in tests.
- **Study notes**: Cross-check consistency against other CPUs/indexes in the same fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/shared_cpu_list`
- **Purpose**: Encodes human-readable CPU sharing scope for this cache.
- **Important symbol/config**: Value `2-3` (cache shared by CPUs 2 and 3).
- **Dependencies**: Should align with `shared_cpu_map`.
- **Integration role**: Exercises parser behavior for list-format shared cache masks.
- **Risks**: Mismatch with map form (`0c`) can create ambiguous expected behavior.
- **Study notes**: Validate parser normalization between list and bitmask representations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/shared_cpu_map`
- **Purpose**: Provides bitmask-form CPU sharing scope.
- **Important symbol/config**: Value `0c` (binary `1100`, CPUs 2 and 3).
- **Dependencies**: Must be consistent with `shared_cpu_list=2-3`.
- **Integration role**: Verifies bitmask parsing path in cache-topology ingestion.
- **Risks**: Endianness/bit-order assumptions in parsers can break interpretation.
- **Study notes**: Good fixture point for detecting regressions in cpumap decoding.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/size`
- **Purpose**: Sets cache capacity metadata.
- **Important symbol/config**: Value `32K`.
- **Dependencies**: Combined with `level` and `type` to describe L1D characteristics.
- **Integration role**: Used by tests validating size extraction/format conversion into capabilities XML.
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) can cause subtle mismatches.
- **Study notes**: Check expected XML format/unit normalization in corresponding test outputs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index0/type`
- **Purpose**: Declares cache functional type.
- **Important symbol/config**: Value `Data` (data cache, not instruction/unified).
- **Dependencies**: Interacts with `level=1` and `size=32K` for full cache descriptor.
- **Integration role**: Ensures vircaps2xml distinguishes cache type correctly in exported capabilities.
- **Risks**: Case/enum mapping differences (`Data` vs parser constants) may cause false failures.
- **Study notes**: Confirm how libvirt maps Linux sysfs cache type strings to internal/XML enums.

