# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/physical_line_partition

Source group: `group-030099-96ded69a2b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache line size of `cpu14/index3`.
- **Important config**: `64` bytes line size.
- **Dependencies**: Parsed with sibling cache attributes (`level`, `type`, `ways_of_associativity`, `number_of_sets`) by libvirt test logic.
- **Integration role**: Helps reconstruct cache geometry in `vircaps2xml` capability conversion tests.
- **Risks**: Unit assumptions (bytes vs other) can break derived size checks.
- **Study note**: Combined with sets/ways, this matches a 16 MiB L3 geometry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/id`
- **Purpose**: Cache instance identifier in the fixture.
- **Important config**: `2`.
- **Dependencies**: Interpreted alongside `shared_cpu_list/map` to correlate which CPUs share this cache.
- **Integration role**: Supports stable cache object identity during topology serialization.
- **Risks**: ID meaning can be platform-specific; tests must treat it as data, not global ordering truth.
- **Study note**: Useful mainly for consistency checks across CPUs in the same shared domain.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/level`
- **Purpose**: Declares cache hierarchy level.
- **Important config**: `3` (L3).
- **Dependencies**: Works with `type=Unified` and `size` for capability reporting.
- **Integration role**: Ensures parser emits this as last-level cache for this index.
- **Risks**: Misreading level changes scheduling/topology interpretation.
- **Study note**: `index3` is fixture naming; authoritative level is this file value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/number_of_sets`
- **Purpose**: Cache set count for geometry.
- **Important config**: `16384`.
- **Dependencies**: Multiplies with `coherency_line_size`, `ways_of_associativity`, `physical_line_partition`.
- **Integration role**: Enables derived cache capacity verification in tests.
- **Risks**: Integer parsing/overflow bugs in geometry computation paths.
- **Study note**: `16384 * 64 * 16 * 1 = 16,777,216` bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/physical_line_partition`
- **Purpose**: Partition factor in cache size math.
- **Important config**: `1`.
- **Dependencies**: Used with sets/ways/line size.
- **Integration role**: Keeps calculated size aligned to reported `16384K`.
- **Risks**: Some codepaths may ignore this field; safe here since value is neutral (`1`).
- **Study note**: Neutral multiplier indicates no extra partition scaling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing domain for this cache.
- **Important config**: `12-15,44-47`.
- **Dependencies**: Should match `shared_cpu_map`.
- **Integration role**: Drives cache-sharing topology emitted by capability conversion.
- **Risks**: Parser bugs around ranges and comma-separated segments can mis-group CPUs.
- **Study note**: Indicates an 8-logical-CPU L3-sharing cluster.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important config**: `0000f000,0000f000`.
- **Dependencies**: Must remain consistent with `shared_cpu_list`.
- **Integration role**: Validates mask parsing path (often distinct from list parsing).
- **Risks**: Endianness/word-order interpretation errors can silently corrupt topology.
- **Study note**: Encodes CPU bits for `12-15` and `44-47` across two 32-bit words.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/size`
- **Purpose**: Reported cache capacity string.
- **Important config**: `16384K` (16 MiB).
- **Dependencies**: Compared against derived geometry and level/type context.
- **Integration role**: Exercises unit-suffixed size parsing in fixture-based tests.
- **Risks**: `K` suffix handling differences (`KiB` vs decimal KB assumptions).
- **Study note**: Matches computed geometry exactly for internal consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/type`
- **Purpose**: Cache data/instruction policy classification.
- **Important config**: `Unified`.
- **Dependencies**: Interpreted with `level=3` in capability output schema.
- **Integration role**: Confirms this index is modeled as combined I+D LLC.
- **Risks**: Enum mapping issues if parser expects lowercase or alternate tokens.
- **Study note**: Typical for L3 on many x86 systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent payload in fixture tree.
- **Important config**: Empty content.
- **Dependencies**: Reader should tolerate empty file.
- **Integration role**: Tests robustness against optional/unused sysfs attributes.
- **Risks**: Code assuming non-empty uevent may fail fixture replay.
- **Study note**: Empty here appears intentional, not missing capture noise.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/cache/index3/ways_of_associativity`
- **Purpose**: Cache associativity metadata.
- **Important config**: `16` ways.
- **Dependencies**: Used in size derivation with sets/line/partition.
- **Integration role**: Helps validate cache geometry conversion accuracy.
- **Risks**: Wrong associativity parsing distorts inferred cache characteristics.
- **Study note**: Together with other geometry fields, confirms a coherent 16 MiB L3 profile.

