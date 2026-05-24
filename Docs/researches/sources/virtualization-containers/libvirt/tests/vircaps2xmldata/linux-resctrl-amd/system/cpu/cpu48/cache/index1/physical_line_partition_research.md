# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/physical_line_partition

Source group: `group-030356-5af2f5550e6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache metadata (`coherency_line_size`) used by libvirt capability-to-XML test data.
- **Key value**: `64` bytes cache line.
- **Dependencies/Integration**: Combines with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry consistency.
- **Risk/Study note**: If line size mismatches other cache math, downstream parsers/tests may generate inconsistent XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/id`
- **Purpose**: Stable cache identifier in sysfs fixture.
- **Key value**: `32`.
- **Dependencies/Integration**: Used with `level` and `type` to distinguish this cache object from other indexes.
- **Risk/Study note**: ID semantics are kernel/platform-provided; tests should avoid assuming global uniqueness beyond fixture scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/level`
- **Purpose**: Declares cache hierarchy level for this index entry.
- **Key value**: `1` (L1).
- **Dependencies/Integration**: Interpreted alongside `type=Instruction` to represent an L1I cache.
- **Risk/Study note**: Incorrect level would materially alter produced CPU/cache topology in expected XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/number_of_sets`
- **Purpose**: Sysfs cache geometry field.
- **Key value**: `64` sets.
- **Dependencies/Integration**: Participates in size consistency check: `64 sets * 8 ways * 64B line * 1 partition = 32768B (32K)`.
- **Risk/Study note**: Geometry mismatch is a strong signal of fixture corruption.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/physical_line_partition`
- **Purpose**: Cache partitioning multiplier in sysfs geometry model.
- **Key value**: `1`.
- **Dependencies/Integration**: Neutral factor in cache-size math for this fixture.
- **Risk/Study note**: Non-1 values are rare and easy for parsers to mishandle if untested.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing set for this cache.
- **Key value**: `16,48`.
- **Dependencies/Integration**: Indicates this L1I is shared by CPUs 16 and 48 in fixture topology; should align with `shared_cpu_map`.
- **Risk/Study note**: List format/parsing (ranges vs comma list) is a common edge case across fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of the sharing set.
- **Key value**: `00010000,00010000`.
- **Dependencies/Integration**: Machine-oriented counterpart to `shared_cpu_list`; both should represent the same CPUs.
- **Risk/Study note**: Endianness/chunk-order interpretation is error-prone; tests should treat this as kernel-format text, not ad hoc hex math.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/size`
- **Purpose**: Reported cache capacity field.
- **Key value**: `32K`.
- **Dependencies/Integration**: Must be consistent with geometry fields (`sets`, `ways`, `line size`, `partition`).
- **Risk/Study note**: Unit suffix parsing (`K`, possible `M`) is a recurrent parser compatibility concern.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/type`
- **Purpose**: Cache functional type marker.
- **Key value**: `Instruction`.
- **Dependencies/Integration**: Together with `level=1`, identifies this as L1 instruction cache, distinct from data/unified caches.
- **Risk/Study note**: String enum handling should be strict enough for known values but robust to kernel formatting differences.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/uevent`
- **Purpose**: Placeholder for sysfs `uevent` content in fixture tree.
- **Key value**: empty file.
- **Dependencies/Integration**: Confirms parser/test behavior when optional or irrelevant sysfs files are blank.
- **Risk/Study note**: Empty-file handling (vs missing file) should be explicitly covered to avoid false failures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index1/ways_of_associativity`
- **Purpose**: Associativity descriptor in cache geometry.
- **Key value**: `8` ways.
- **Dependencies/Integration**: Completes the size equation with sets/line/partition, matching `size=32K`.
- **Risk/Study note**: Some platforms expose non-power-of-two or special associativity values; parser assumptions should stay conservative.

