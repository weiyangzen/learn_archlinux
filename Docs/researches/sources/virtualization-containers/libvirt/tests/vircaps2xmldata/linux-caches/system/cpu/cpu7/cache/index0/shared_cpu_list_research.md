# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/shared_cpu_list

Source group: `group-029897-51ce28654efb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/id`
- **Purpose**: Fixture value for cache identity in a libvirt `vircaps2xml` test dataset that mimics Linux sysfs cache metadata.
- **Important symbol/config**: `3` (cache ID used to correlate this cache with sibling CPU entries).
- **Dependencies**: Interpreted together with `level`, `type`, `size`, and sharing fields in the same `index0` directory.
- **Integration role**: Helps test cache dedup/grouping logic when building capabilities XML from sysfs-like input.
- **Risks**: If parser assumes cache IDs are globally unique or strictly ordered, cross-CPU cache grouping may be wrong.
- **Study notes**: Compare this ID with other CPUs’ `index0/id` values to confirm shared-cache normalization behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/level`
- **Purpose**: Declares cache hierarchy level for this cache fixture entry.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Must be interpreted with `type=Data` to represent L1D specifically.
- **Integration role**: Drives XML cache-level emission and hierarchy correctness in test expectations.
- **Risks**: Off-by-one or string/int parsing mistakes can misclassify cache hierarchy.
- **Study notes**: Validate whether test logic distinguishes L1I vs L1D via `type` rather than directory index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing scope for this cache.
- **Important symbol/config**: `6-7` (cache shared between logical CPUs 6 and 7).
- **Dependencies**: Should align with `shared_cpu_map` and peer CPU fixture directories.
- **Integration role**: Used to test parser handling of CPU range notation and shared-cache topology.
- **Risks**: Range parsing bugs (e.g., `a-b` tokenization) can break topology mapping.
- **Study notes**: Cross-check that CPU6 has matching cache-sharing metadata.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask form of cache-sharing scope, complementary to list form.
- **Important symbol/config**: `c0` (hex mask consistent with CPUs 6 and 7 set).
- **Dependencies**: Must remain semantically consistent with `shared_cpu_list=6-7`.
- **Integration role**: Exercises parser path for CPU masks and potential list-vs-mask reconciliation.
- **Risks**: Endianness/bit-order assumptions may invert CPU mapping in some implementations.
- **Study notes**: Useful checkpoint for validating mask decoding logic against explicit list parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/size`
- **Purpose**: Cache capacity attribute for this fixture cache.
- **Important symbol/config**: `32K`.
- **Dependencies**: Interacts with unit parsing logic (`K`, `M`, etc.) in capabilities generation.
- **Integration role**: Validates formatting/normalization of cache size in output XML.
- **Risks**: Unit parsing or integer conversion errors can produce wrong byte values.
- **Study notes**: Check whether libvirt stores/report sizes as raw bytes or normalized strings in expected output.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index0/type`
- **Purpose**: Declares functional cache type in this sysfs fixture.
- **Important symbol/config**: `Data`.
- **Dependencies**: Combined with `level=1` to identify an L1 data cache entry.
- **Integration role**: Ensures `vircaps2xml` emits correct cache type classification.
- **Risks**: Case-sensitivity or enum-mapping issues (`Data` vs `data`) may cause misclassification.
- **Study notes**: Confirm how non-Data values (Instruction/Unified) are represented elsewhere in the fixture set for contrast.

