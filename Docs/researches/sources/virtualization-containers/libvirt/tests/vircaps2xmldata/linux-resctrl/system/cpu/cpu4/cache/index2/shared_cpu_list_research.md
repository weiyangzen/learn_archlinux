# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/shared_cpu_list

Source group: `group-030934-06ca5d94c35f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/id`

- **Purpose**: Provides the cache ID (`4`) for `cpu4` cache `index2` in a sysfs-style test fixture.
- **Important symbol/config**: `id=4` (numeric cache identifier used to group/identify cache instances).
- **Dependencies**: Interpreted together with sibling fields (`level`, `type`, `size`, `shared_cpu_*`) by libvirt test parsing logic.
- **Integration role**: Helps `vircaps2xml` test input emulate Linux `/sys/devices/system/cpu/.../cache/...` metadata.
- **Risks**: If inconsistent with shared topology files, tests may validate a topology that does not reflect intended hardware modeling.
- **Study notes**: Compare with other CPUs/indexes in this fixture to confirm whether `id` is per-core, per-cluster, or per-cache-slice in this synthetic dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/level`

- **Purpose**: Declares cache hierarchy level as `2`.
- **Important symbol/config**: `level=2` (typically L2).
- **Dependencies**: Semantically tied to `type=Unified` and `size=256K`; parser behavior may branch by level.
- **Integration role**: Contributes to capability XML generation for cache hierarchy representation.
- **Risks**: Wrong level can misclassify cache in generated capabilities, affecting scheduler/resource assumptions in tests.
- **Study notes**: Validate that `index2` consistently maps to level 2 across neighboring CPU fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/shared_cpu_list`

- **Purpose**: Encodes CPUs sharing this cache as list format.
- **Important symbol/config**: `shared_cpu_list=4` (only CPU 4 shares this cache in fixture).
- **Dependencies**: Must align with `shared_cpu_map=010` and cache `id` semantics.
- **Integration role**: Used by topology parsing to derive cache-sharing domains.
- **Risks**: Mismatch with bitmap/list representation can produce ambiguous or conflicting sharing topology.
- **Study notes**: Check how the parser normalizes singleton lists and whether it trusts list or map when both exist.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/shared_cpu_map`

- **Purpose**: Bitmap-style representation of CPUs sharing this cache.
- **Important symbol/config**: `shared_cpu_map=010` (hex-style mask text from sysfs conventions).
- **Dependencies**: Cross-validated with `shared_cpu_list`; interpretation depends on parser bit-order expectations.
- **Integration role**: Alternative/parallel source for cache-sharing topology in capability extraction tests.
- **Risks**: Bit ordering or width assumptions can cause off-by-one CPU mapping errors in test logic.
- **Study notes**: Inspect parser unit expectations for map format (`hex string`, endianness, chunking) to avoid misread topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/size`

- **Purpose**: Supplies cache capacity for this cache entry.
- **Important symbol/config**: `size=256K`.
- **Dependencies**: Parsed with unit handling (`K`) and associated with level/type.
- **Integration role**: Feeds generated capabilities with cache size attributes for L2 unified cache modeling.
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) may skew computed values.
- **Study notes**: Confirm whether libvirt parser stores raw string or normalized bytes in intermediate representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/cache/index2/type`

- **Purpose**: Identifies cache kind.
- **Important symbol/config**: `type=Unified` (instruction+data unified cache).
- **Dependencies**: Interacts with `level` and `size` to produce correct cache descriptor in capabilities XML.
- **Integration role**: Determines cache classification in test-generated host capability data.
- **Risks**: Incorrect type would alter downstream feature visibility or topology interpretation in tests.
- **Study notes**: Compare with other indexes (e.g., likely instruction/data split levels) to understand intended hierarchy pattern in this fixture.

