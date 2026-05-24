# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/shared_cpu_list

Source group: `group-030926-9912ad460245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/id`

- **Purpose**: Fixture value for Linux sysfs cache `id` of CPU3, cache index0.
- **Important symbol/config**: `3` (cache identifier).
- **Dependencies**: Consumed by libvirt test logic that reads mocked `/system/cpu/*/cache/*` metadata.
- **Integration role**: Helps model cache identity/grouping in `vircaps2xml` capability conversion tests.
- **Risks**: If this `id` is inconsistent with sibling cache fields (shared list/map/topology), tests may validate unrealistic topology or fail unexpectedly.
- **Study notes**: In Linux cacheinfo, `id` is used to distinguish cache instances and correlate shared resources.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/level`

- **Purpose**: Fixture for cache hierarchy level.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Interpreted together with `type`, `size`, and sharing metadata.
- **Integration role**: Ensures capability parsing sees CPU3 index0 as an L1 cache.
- **Risks**: Wrong level can skew generated cache hierarchy in expected XML and invalidate resctrl/capabilities assumptions.
- **Study notes**: `index0` commonly maps to an L1 cache entry in sysfs fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/shared_cpu_list`

- **Purpose**: Fixture for human-readable CPU sharing scope.
- **Important symbol/config**: `3` (only CPU3 shares this cache).
- **Dependencies**: Should align with `shared_cpu_map` and cache `id`.
- **Integration role**: Represents a private-per-core cache in test topology.
- **Risks**: Mismatch with bitmap/map could cause parser edge-case behavior or brittle tests.
- **Study notes**: Single-CPU sharing is typical for L1 data cache in many topologies.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/shared_cpu_map`

- **Purpose**: Fixture for bitmask-form CPU sharing scope.
- **Important symbol/config**: `008` (bitmap with CPU3 set).
- **Dependencies**: Must correspond to `shared_cpu_list` (`3`).
- **Integration role**: Exercises parser handling of kernel-style CPU bitmaps.
- **Risks**: Formatting/endianness expectations in parsers can make map interpretation error-prone; fixture consistency is critical.
- **Study notes**: Hex bitmap and list dual-representation is useful for validating parser normalization.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/size`

- **Purpose**: Fixture for cache capacity.
- **Important symbol/config**: `32K`.
- **Dependencies**: Parsed with cache `level/type` to form cache descriptors.
- **Integration role**: Provides concrete size data for generated capabilities XML.
- **Risks**: Unit parsing (`K`) must match parser expectations; malformed sizes commonly cause conversion bugs.
- **Study notes**: L1D size of 32 KiB is a common realistic test value.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index0/type`

- **Purpose**: Fixture for cache type classification.
- **Important symbol/config**: `Data` (data cache, not instruction/unified).
- **Dependencies**: Interacts with `level` and `size` when building cache model.
- **Integration role**: Distinguishes L1D characteristics in capability extraction tests.
- **Risks**: Type token must match accepted kernel strings; any drift can break parsing or expected XML comparison.
- **Study notes**: `Data` at L1 plus single-CPU sharing strongly indicates a private L1D fixture profile.

