# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/shared_cpu_list

Source group: `group-029869-cc385247f643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/id`

- **Purpose**: Fixture value mirroring Linux sysfs cache identifier for `cpu1/cache/index2`.
- **Important symbol/config**: `0` (cache ID).
- **Dependencies**: Consumed with sibling cache attributes (`level`, `type`, `size`, sharing fields) by libvirt cache-capability parsing tests.
- **Integration role**: Helps verify vircaps-to-XML logic preserves cache identity fields from sysfs-like input.
- **Risks**: Cache ID semantics can vary by kernel/architecture; tests relying on exact ID formatting may be brittle across fixture updates.
- **Study notes**: Treat as scalar metadata, meaningful mainly in combination with shared CPU fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/level`

- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: `2` (L2 cache).
- **Dependencies**: Interpreted jointly with `type=Unified` and `size=256K`.
- **Integration role**: Drives expected XML cache-level output in `vircaps2xml` tests.
- **Risks**: If parser assumes per-core private L2 by default, it may conflict with sharing data (`0-1`).
- **Study notes**: This value anchors hierarchy placement; cross-check with `shared_cpu_list/map` for topology correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/shared_cpu_list`

- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: `0-1`.
- **Dependencies**: Must be consistent with `shared_cpu_map=03`.
- **Integration role**: Validates parser handling of CPU range syntax and shared-cache topology emission.
- **Risks**: Range parsing bugs (off-by-one, delimiter handling) can misreport sharing scope.
- **Study notes**: Indicates this L2 is shared between CPU0 and CPU1, not private to CPU1.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/shared_cpu_map`

- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `03` (hex-like mask; bits for CPU0 and CPU1 set).
- **Dependencies**: Should match `shared_cpu_list=0-1`.
- **Integration role**: Exercises parser support for bitmap-based topology data.
- **Risks**: Endianness/bit-order or base-interpretation mistakes can cause incorrect CPU association.
- **Study notes**: Useful for validating list↔map consistency checks in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/size`

- **Purpose**: Declares cache capacity for the cache index entry.
- **Important symbol/config**: `256K`.
- **Dependencies**: Parsed with unit handling (`K`) and combined with `level/type` for full cache descriptor.
- **Integration role**: Confirms capacity normalization/serialization in generated capabilities XML.
- **Risks**: Unit parsing assumptions (`K` vs `KB`) may break if fixture formats change.
- **Study notes**: Keep parser expectations explicit for suffix handling and numeric extraction.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index2/type`

- **Purpose**: Encodes cache function class.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Interacts with `level=2` and `size=256K` to represent an L2 unified cache entry.
- **Integration role**: Validates enum/string mapping from sysfs text to libvirt internal cache type and XML output.
- **Risks**: Case-sensitive string matching could make tests fragile if fixtures use variant capitalization.
- **Study notes**: Distinguishes from `Data`/`Instruction` cache types; critical for accurate topology modeling.

