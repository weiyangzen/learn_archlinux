# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/physical_line_partition

Source group: `group-030818-923920643d63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/coherency_line_size`
- **Purpose**: Captures sysfs cache line size for `cpu46` cache `index2` in a libvirt test fixture.
- **Important config/symbol**: `64` (bytes per coherency line).
- **Dependencies**: Linux CPU cache sysfs schema (`.../cache/index*/coherency_line_size`).
- **Integration role**: Used by capability parsing logic/tests to model cache geometry consistently.
- **Risks**: Parser assumptions about units (bytes) must remain correct.
- **Study notes**: This value combines with sets/ways to validate cache-size consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/id`
- **Purpose**: Stores cache ID for this cache instance.
- **Important config/symbol**: `3`.
- **Dependencies**: Kernel-provided cache ID semantics.
- **Integration role**: Helps identify/group caches across CPUs in topology derivation.
- **Risks**: ID meaning is platform/kernel dependent; should not be over-interpreted as globally stable.
- **Study notes**: Treat as opaque identifier unless code explicitly documents stronger guarantees.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/level`
- **Purpose**: Captures cache hierarchy level.
- **Important config/symbol**: `2` (L2 cache).
- **Dependencies**: Linux cache index metadata.
- **Integration role**: Critical for emitting correct cache-level XML/capability info.
- **Risks**: Hardcoded expectations about index-to-level mapping can break on unusual CPUs.
- **Study notes**: Prefer `level` field over `indexN` naming for logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/number_of_sets`
- **Purpose**: Provides cache set count in the fixture.
- **Important config/symbol**: `2048`.
- **Dependencies**: Sysfs cache geometry export.
- **Integration role**: Together with line size and associativity, defines capacity/shape.
- **Risks**: Numeric parsing and overflow handling in test/production code.
- **Study notes**: Capacity check: `2048 sets * 16 ways * 64 B = 2 MiB`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/physical_line_partition`
- **Purpose**: Records physical line partition value.
- **Important config/symbol**: `1`.
- **Dependencies**: Linux cache sysfs attribute availability.
- **Integration role**: Minor geometry detail; may be emitted or ignored depending on parser scope.
- **Risks**: Some platforms may omit/alter behavior; code should tolerate variance.
- **Study notes**: Value `1` indicates no further partitioning factor in size math.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this cache.
- **Important config/symbol**: `22,46`.
- **Dependencies**: Kernel CPU topology and SMT/core mapping.
- **Integration role**: Used to derive which logical CPUs share this L2.
- **Risks**: Parsing list/range syntax differences across systems.
- **Study notes**: Indicates this cache is shared by exactly two logical CPUs in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of shared CPUs.
- **Important config/symbol**: `4000,00400000`.
- **Dependencies**: Kernel cpumap string format (comma-separated 32-bit chunks, hex).
- **Integration role**: Machine-friendly alternative to `shared_cpu_list`; useful for robust topology checks.
- **Risks**: Endianness/chunk-order interpretation bugs in custom parsers.
- **Study notes**: Should correspond to CPUs `22` and `46`; good cross-check against `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/size`
- **Purpose**: Stores cache size string.
- **Important config/symbol**: `2048K` (2 MiB).
- **Dependencies**: Sysfs size formatting conventions (`K` suffix).
- **Integration role**: Directly consumed for capability output and consistency validation.
- **Risks**: Unit parsing (`K` vs KiB interpretation) and string-to-number conversion errors.
- **Study notes**: Matches derived size from sets/ways/line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/type`
- **Purpose**: Describes cache function type.
- **Important config/symbol**: `Unified`.
- **Dependencies**: Kernel cache type enumeration.
- **Integration role**: Affects how cache is represented in capabilities (vs Data/Instruction split).
- **Risks**: Case-sensitive matching or incomplete enum handling in parser code.
- **Study notes**: Unified L2 is typical for many x86 server/client CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/uevent`
- **Purpose**: Placeholder for uevent metadata in sysfs snapshot.
- **Important config/symbol**: Empty content.
- **Dependencies**: Sysfs file presence, not necessarily populated in captured fixtures.
- **Integration role**: Usually irrelevant for cache-capability extraction; included for filesystem fidelity.
- **Risks**: Code that assumes non-empty content may fail on valid empty files.
- **Study notes**: Empty file should be treated as normal in offline fixture parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/cache/index2/ways_of_associativity`
- **Purpose**: Captures cache associativity (ways).
- **Important config/symbol**: `16`.
- **Dependencies**: Sysfs cache geometry field.
- **Integration role**: Core input for cache topology/capacity modeling.
- **Risks**: Incorrect numeric parsing leads to wrong derived cache characteristics.
- **Study notes**: With `2048` sets and `64`-byte lines, this confirms the `2048K` size.

