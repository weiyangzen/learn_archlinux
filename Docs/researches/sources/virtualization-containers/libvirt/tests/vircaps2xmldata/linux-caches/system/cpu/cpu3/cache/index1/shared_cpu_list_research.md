# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/shared_cpu_list

Source group: `group-029878-ef4acab08832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/id`
- **Purpose**: Fixture value for Linux sysfs cache ID used by `vircaps2xml` test data.
- **Important symbol/config**: `1` (cache instance identifier for `cpu3/cache/index1`).
- **Dependencies**: Parsed together with sibling cache attributes (`level`, `type`, `size`, sharing files) by libvirt test logic.
- **Integration role**: Helps reconstruct a stable cache topology model during capability XML generation tests.
- **Risks**: ID semantics can vary by kernel/platform; tests may become host-assumption-sensitive if parser expects stronger guarantees.
- **Study notes**: Treat `id` as one field in a composite cache record, not meaningful alone.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/level`
- **Purpose**: Encodes cache hierarchy level for this cache index fixture.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Interpreted with `type=Instruction` and `size=32K` to classify this as L1I.
- **Integration role**: Validates that libvirt maps sysfs cache level into capabilities XML correctly.
- **Risks**: Incorrect level parsing would mislabel cache hierarchy in generated XML.
- **Study notes**: In Linux cache sysfs fixtures, `level` + `type` is key for cache-kind classification.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing set for this cache fixture.
- **Important symbol/config**: `2-3` (cache shared by logical CPUs 2 and 3).
- **Dependencies**: Should align with `shared_cpu_map` bitmask representation.
- **Integration role**: Tests parser handling of list/range-form CPU affinity for shared caches.
- **Risks**: Range parsing bugs or mismatch with map value can produce inconsistent topology.
- **Study notes**: Good cross-check target against `shared_cpu_map` for fixture consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/shared_cpu_map`
- **Purpose**: Hex CPU mask form of cache-sharing topology.
- **Important symbol/config**: `0c` (`1100b`, matching CPUs 2 and 3).
- **Dependencies**: Must be consistent with `shared_cpu_list=2-3`.
- **Integration role**: Exercises libvirt parsing of kernel-style CPU bitmaps.
- **Risks**: Endianness/bit-order assumptions can cause subtle parser regressions.
- **Study notes**: This fixture pair (`list` + `map`) is useful for validating dual-format parsing correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/size`
- **Purpose**: Declares cache capacity for this sysfs cache entry.
- **Important symbol/config**: `32K`.
- **Dependencies**: Combined with `level/type` for final cache description in capabilities output.
- **Integration role**: Verifies size normalization/parsing in test conversion pipeline.
- **Risks**: Unit parsing (`K`, `M`) inconsistencies can lead to wrong numeric cache sizes.
- **Study notes**: Confirm whether parser stores raw string or normalized bytes in XML layer.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index1/type`
- **Purpose**: Identifies cache function category.
- **Important symbol/config**: `Instruction`.
- **Dependencies**: With `level=1`, indicates an L1 instruction cache entry.
- **Integration role**: Ensures capability generation differentiates instruction/data/unified cache types.
- **Risks**: Case/enum mapping issues could collapse distinct cache classes.
- **Study notes**: Check parser enum table for accepted Linux sysfs type strings and fallback behavior.

