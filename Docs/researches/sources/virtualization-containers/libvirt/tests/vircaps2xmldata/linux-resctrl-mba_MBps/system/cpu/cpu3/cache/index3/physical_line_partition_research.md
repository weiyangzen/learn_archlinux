# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/physical_line_partition

Source group: `group-030693-b3df09e6c790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/coherency_line_size`

- **Purpose**: Captures cache line size for CPU3 L3 cache fixture data.
- **Important value**: `64` (bytes), typical coherence granularity used by cache/topology logic.
- **Dependencies**: Parsed as a sysfs-like scalar by libvirt test input readers.
- **Integration role**: Helps `vircaps2xml` derive cache geometry details in generated capabilities XML.
- **Risks / study notes**: Unit assumption (bytes) must stay consistent with parser expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/id`

- **Purpose**: Provides cache instance identifier.
- **Important value**: `1` (cache ID, not CPU ID).
- **Dependencies**: Consumed with other cache attributes (`level`, `shared_cpu_map`) to model shared LLC domains.
- **Integration role**: Distinguishes this cache object from other cache indices/IDs in topology.
- **Risks / study notes**: Easy to misread as core/socket index; interpretation must follow kernel cacheinfo semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/level`

- **Purpose**: Encodes cache hierarchy level.
- **Important value**: `3` (L3 / last-level cache in this fixture).
- **Dependencies**: Must align with `type`, `size`, and sharing masks for realistic topology.
- **Integration role**: Drives capability output fields that distinguish L1/L2/L3 behavior.
- **Risks / study notes**: Incorrect level would skew generated host cache model and resctrl-related expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/number_of_sets`

- **Purpose**: Supplies cache set count for geometry.
- **Important value**: `32768`.
- **Dependencies**: Interpreted alongside line size, associativity, and partitions.
- **Integration role**: Enables derived/validated cache capacity characteristics in test parsing paths.
- **Risks / study notes**: Arithmetic consistency check is important: sets × ways × line_size × partitions should match `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/physical_line_partition`

- **Purpose**: Indicates physical line partitioning factor.
- **Important value**: `1` (no extra partition multiplier).
- **Dependencies**: Part of kernel cacheinfo geometry tuple.
- **Integration role**: Affects total capacity derivation when combined with sets/ways/line size.
- **Risks / study notes**: Non-1 values are edge cases; keeping this in fixture ensures baseline behavior is covered.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/shared_cpu_list`

- **Purpose**: Human-readable CPU list sharing this cache.
- **Important value**: `1,3,5,...,47` (odd logical CPUs).
- **Dependencies**: Should correspond to `shared_cpu_map`.
- **Integration role**: Supports topology reconstruction and validation of cache-sharing domains in tests.
- **Risks / study notes**: List/map mismatch can silently corrupt parser assumptions; good target for cross-check tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/shared_cpu_map`

- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important value**: `aaaa,aaaaaaaa` (hex mask pattern for alternating CPUs).
- **Dependencies**: Kernel-style cpumap formatting; parser must handle comma-separated mask groups.
- **Integration role**: Machine-readable sharing definition used by capability conversion logic.
- **Risks / study notes**: Endianness/bit-order interpretation bugs are common; verify map/list equivalence.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/size`

- **Purpose**: Declares cache capacity text value.
- **Important value**: `30720K` (30 MiB-class LLC).
- **Dependencies**: String parser must support `K` suffix format used by sysfs.
- **Integration role**: Exposed in generated XML cache descriptors; used in test expected outputs.
- **Risks / study notes**: Unit normalization (`K` vs KiB) must be consistent with internal numeric model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/type`

- **Purpose**: States cache type classification.
- **Important value**: `Unified`.
- **Dependencies**: Enum/string mapping in capability conversion logic.
- **Integration role**: Influences emitted cache type fields in XML (`Instruction`, `Data`, `Unified`).
- **Risks / study notes**: Case-sensitive parsing or enum drift can break fixture compatibility.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/uevent`

- **Purpose**: Placeholder for sysfs uevent content.
- **Important value**: Empty file.
- **Dependencies**: Reader must tolerate empty optional metadata files.
- **Integration role**: Tests robustness against absent/nonessential uevent payload in fixture trees.
- **Risks / study notes**: Parsers that assume non-empty text may fail unexpectedly on real systems too.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/cache/index3/ways_of_associativity`

- **Purpose**: Provides associativity (cache ways).
- **Important value**: `15`.
- **Dependencies**: Combined with sets/line size/partition for capacity math.
- **Integration role**: Contributes to structural cache representation used in vircaps conversion tests.
- **Risks / study notes**: Non-power-of-two associativity is unusual and worth preserving as a parser edge-case; also ties consistently to `30720K` with other geometry fields.

