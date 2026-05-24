# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/shared_cpu_list

Source group: `group-029887-3772dba2f059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/id`

- **Purpose**: Fixture value for Linux sysfs cache `id` for `cpu5` `index0` in libvirt `vircaps2xml` cache-topology tests.
- **Important symbol/config**: `2` (cache instance identifier).
- **Dependencies**: Consumed with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_*`) by test parsing/conversion logic.
- **Integration role**: Helps validate that libvirt preserves/emits cache identity data from sysfs-like input into capabilities XML.
- **Risks**: Meaning of cache `id` can vary across kernels/architectures; brittle assertions if tests assume global uniqueness semantics.
- **Study notes**: Treat as opaque numeric metadata unless parser code documents stronger semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/level`

- **Purpose**: Fixture for cache hierarchy level.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Interpreted together with `type=Data` to represent L1D specifically.
- **Integration role**: Verifies level mapping in capabilities XML generation.
- **Risks**: Tests can fail if parser expects only specific level/type combos or if fixture set is internally inconsistent.
- **Study notes**: Cross-check against expected XML for L1 data cache node placement.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/shared_cpu_list`

- **Purpose**: Human-readable CPU sharing topology for this cache.
- **Important symbol/config**: `4-5` (cache shared by logical CPUs 4 and 5).
- **Dependencies**: Should align with `shared_cpu_map` bitmask representation.
- **Integration role**: Exercises libvirt handling of CPU-list parsing and cache-sharing relationships.
- **Risks**: Range parsing edge cases (`N-M`, commas) can cause subtle mismatches; fixture consistency with map is critical.
- **Study notes**: Validate parser behavior for list normalization and ordering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/shared_cpu_map`

- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `30` (hex-style sysfs mask text; corresponds to CPUs 4 and 5 in this fixture context).
- **Dependencies**: Must be semantically consistent with `shared_cpu_list`.
- **Integration role**: Tests alternative topology input path (bitmask decoding) used by cache capability extraction.
- **Risks**: Bit-order/endianness/width interpretation bugs are common in cpumap parsing.
- **Study notes**: Compare parser’s cpumap decoding logic against kernel sysfs cpumap format expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/size`

- **Purpose**: Fixture for cache capacity.
- **Important symbol/config**: `32K`.
- **Dependencies**: Parsed with unit suffix handling; combined with `level/type` for cache node attributes.
- **Integration role**: Validates size parsing and XML emission of cache capacity.
- **Risks**: Unit parsing (`K`, `M`) and integer conversion can regress; locale-independent parsing is required.
- **Study notes**: Check whether code stores bytes internally and whether output normalizes units.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index0/type`

- **Purpose**: Fixture for cache functional class.
- **Important symbol/config**: `Data`.
- **Dependencies**: Interacts with `level=1` to represent L1 data cache; may map to enum/string in parser.
- **Integration role**: Confirms type classification is preserved into capabilities XML.
- **Risks**: Case-sensitivity and vocabulary differences (`Data`, `Instruction`, `Unified`) can break strict parsers.
- **Study notes**: Review enum mapping and fallback behavior for unexpected type strings.

