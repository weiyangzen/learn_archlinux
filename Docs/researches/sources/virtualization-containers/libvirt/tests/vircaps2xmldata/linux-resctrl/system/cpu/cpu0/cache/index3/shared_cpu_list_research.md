# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/shared_cpu_list

Source group: `group-030899-e4fba2b5dabc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/id`
- **Purpose**: Fixture value for sysfs cache identifier at `cpu0/cache/index3/id` in a libvirt `vircaps2xml` linux-resctrl test dataset.
- **Important symbol/config**: `0` (cache ID).
- **Dependencies**: Consumed by libvirt test logic that parses synthetic sysfs trees; interpreted alongside `level/type/size/shared_*`.
- **Integration role**: Helps validate cache topology serialization into capabilities XML.
- **Risks**: If ID formatting/expectations change (numeric vs string handling), test behavior may drift.
- **Study notes**: In Linux cacheinfo, `id` distinguishes cache instances; multiple CPUs may reference the same cache ID when shared.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/level`
- **Purpose**: Defines cache hierarchy level for the same cache entry.
- **Important symbol/config**: `3` (L3 cache).
- **Dependencies**: Parsed with `type=Unified` and sharing fields to infer LLC characteristics.
- **Integration role**: Drives capability generation for last-level cache reporting in test output.
- **Risks**: Incorrect level would misclassify cache (e.g., L2 vs LLC), impacting resctrl-related capability assumptions.
- **Study notes**: `index3` name is not the level; the `level` file is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this cache.
- **Important symbol/config**: `0-5` (cache shared across CPUs 0 through 5).
- **Dependencies**: Should align with `shared_cpu_map` bitmask.
- **Integration role**: Enables parser/test verification of cache sharing scope across CPUs.
- **Risks**: Range parsing edge cases (`0-5`, comma/range combos) can break if parser is brittle.
- **Study notes**: This implies a shared LLC domain likely matching one socket/cluster in fixture topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of the same sharing domain.
- **Important symbol/config**: `03f` (hex mask).
- **Dependencies**: Must be semantically consistent with `shared_cpu_list=0-5`.
- **Integration role**: Tests bitmask parsing path (not only list parsing) in capabilities extraction.
- **Risks**: Endianness/bit-order interpretation bugs; leading-zero handling issues.
- **Study notes**: `0x3f` corresponds to bits 0..5 set, matching CPUs 0-5.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/size`
- **Purpose**: Declares cache capacity for this cache object.
- **Important symbol/config**: `15360K` (15 MiB class, KiB-formatted sysfs string).
- **Dependencies**: Parser must handle unit suffix `K`.
- **Integration role**: Validates cache size normalization/serialization into capabilities XML.
- **Risks**: Unit conversion mistakes (`K` interpretation, decimal vs binary) can produce incorrect reported cache sizes.
- **Study notes**: This size is plausible for shared L3 across 6 CPUs in a synthetic/realistic fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index3/type`
- **Purpose**: Indicates cache data/instruction policy.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Interpreted with `level=3` to classify as unified L3.
- **Integration role**: Ensures capability output includes correct cache type semantics.
- **Risks**: Enum/string mapping bugs (e.g., `Unified` vs `Data`/`Instruction`) can alter generated XML and downstream scheduling logic assumptions.
- **Study notes**: Unified LLC is typical; fixture likely models realistic modern CPU cache behavior for resctrl capability tests.

