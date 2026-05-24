# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/shared_cpu_list

Source group: `group-029872-3fb13e7fc2d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/id`
- **Purpose**: Fixture value for cache identifier in a mocked Linux sysfs cache tree used by `vircaps2xml` tests.
- **Important symbol/config**: `1` (cache ID for `cpu2/cache/index0`).
- **Dependencies**: Parsed under Linux cache sysfs conventions; consumed by libvirt test parser logic.
- **Integration role**: Helps libvirt build stable cache objects and distinguish caches that may share level/type but differ by ID.
- **Risks**: ID meaning can vary by kernel/platform; tests may overfit to specific numbering.
- **Study notes**: Check whether libvirt treats `id` as globally unique, per-core, or optional.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/level`
- **Purpose**: Encodes cache hierarchy level in the test fixture.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Linux sysfs `level` semantics; libvirt cache-level mapping in capability XML generation.
- **Integration role**: Drives classification (L1 vs L2/L3) in generated host CPU/cache topology.
- **Risks**: If parser assumes contiguous levels or level/type coupling, nonstandard hardware layouts could break expectations.
- **Study notes**: Validate downstream XML uses this as numeric level, not string label.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/shared_cpu_list`
- **Purpose**: Declares CPUs sharing this cache in human-readable range form.
- **Important symbol/config**: `2-3` (cache shared by logical CPUs 2 and 3).
- **Dependencies**: Must align with kernel cpulist formatting and libvirt cpulist parser.
- **Integration role**: Establishes cache-sharing topology for sibling/thread/core relationships in capabilities output.
- **Risks**: Inconsistency with `shared_cpu_map` can cause ambiguous topology interpretation.
- **Study notes**: Cross-check parser precedence if list/map disagree.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Important symbol/config**: `0c` (binary `1100`, i.e., CPUs 2 and 3).
- **Dependencies**: Kernel bitmap encoding conventions; libvirt bitmap parsing utilities.
- **Integration role**: Redundant/alternative source to `shared_cpu_list` for cache-sharing validation in tests.
- **Risks**: Endianness/bit-order assumptions or width handling bugs in parser logic.
- **Study notes**: Confirm test coverage for both list and map paths and mismatch handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/size`
- **Purpose**: Provides cache capacity for this cache index in fixture data.
- **Important symbol/config**: `32K` (32 KiB-class L1 data cache).
- **Dependencies**: Parser support for unit-suffixed size strings (`K`, `M`, etc.).
- **Integration role**: Feeds cache size fields in generated capabilities XML.
- **Risks**: Unit parsing/normalization bugs (decimal vs binary interpretation, case sensitivity).
- **Study notes**: Verify whether libvirt normalizes to bytes internally and preserves expected XML formatting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index0/type`
- **Purpose**: Specifies functional cache type in fixture.
- **Important symbol/config**: `Data` (data-only cache, not instruction/unified).
- **Dependencies**: Linux sysfs cache type vocabulary; libvirt enum/string mapping.
- **Integration role**: Affects emitted cache type metadata in capabilities and topology understanding.
- **Risks**: Case/variant handling (`Data`, `Instruction`, `Unified`) can cause parser fragility.
- **Study notes**: Ensure type mapping is strict enough for correctness but tolerant to kernel string variants where applicable.

