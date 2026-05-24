# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/shared_cpu_list

Source group: `group-029894-f058533b615e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/id`

- **Purpose**: Captures the cache instance identifier for `cpu6` cache `index2` in a Linux sysfs-style fixture.
- **Important symbol/config**: Value `3` (cache ID).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, sharing metadata, size) under the same `index2` directory.
- **Integration role**: Feeds libvirt test input for CPU cache topology parsing/serialization (`vircaps2xml` test data path).
- **Risks**: ID meaning is only useful in full topology context; isolated reading can mislead if other CPUs/indexes differ.
- **Study notes**: Treat as a stable fixture datum, not runtime logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/level`

- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/config**: Value `2` (L2 cache).
- **Dependencies**: Must align with `size`, `type`, and sharing files to model realistic L2 behavior.
- **Integration role**: Lets test code verify correct cache-level mapping in generated capabilities XML.
- **Risks**: If level and size/type are inconsistent across fixture files, tests may validate the wrong behavior.
- **Study notes**: In sysfs cache layouts, `indexN` is not guaranteed to equal level; `level` is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/shared_cpu_list`

- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: Value `6-7` (CPUs 6 and 7 share this cache).
- **Dependencies**: Should correspond with `shared_cpu_map` bitmask and topology assumptions in the fixture.
- **Integration role**: Supports parser validation for cache sharing groups in libvirt capability detection tests.
- **Risks**: Divergence from `shared_cpu_map` would create ambiguous expected behavior.
- **Study notes**: Useful for quick manual inspection versus bitmask decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/shared_cpu_map`

- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: Value `c0` (hex mask, consistent with CPUs 6-7 set).
- **Dependencies**: Paired with `shared_cpu_list`; both represent the same sharing relation.
- **Integration role**: Exercises code paths that consume low-level CPU masks from sysfs-like data.
- **Risks**: Mask format/endianness assumptions can cause subtle parser errors if not handled consistently.
- **Study notes**: Keep both list and mask in sync when editing fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/size`

- **Purpose**: Declares cache capacity for this entry.
- **Important symbol/config**: Value `256K`.
- **Dependencies**: Interpreted with `level=2` and `type=Unified` to characterize this cache node.
- **Integration role**: Validates size parsing and normalization into libvirt internal/XML representations.
- **Risks**: Unit parsing (`K`) is a common edge area; fixture must match parser expectations.
- **Study notes**: Preserve exact formatting if tests compare raw fixture text before normalization.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index2/type`

- **Purpose**: Specifies cache functional type.
- **Important symbol/config**: Value `Unified`.
- **Dependencies**: Works with `level` and `size` to define cache semantics.
- **Integration role**: Enables test coverage for type mapping (e.g., unified vs instruction/data) in capabilities generation.
- **Risks**: Type string matching can be case/keyword sensitive in parsers.
- **Study notes**: This fixture models a shared L2 unified cache for CPUs 6-7.

