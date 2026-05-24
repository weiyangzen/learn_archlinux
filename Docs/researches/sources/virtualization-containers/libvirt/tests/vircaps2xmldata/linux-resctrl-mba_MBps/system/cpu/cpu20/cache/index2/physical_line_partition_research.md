# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/physical_line_partition

Source group: `group-030622-875df90f5390`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/coherency_line_size`
- **Purpose**: Fixture value for Linux sysfs cache metadata used by `vircaps2xml` tests.
- **Key config/symbol**: `64` bytes cache line size.
- **Dependencies/Integration**: Consumed with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry in capability XML generation.
- **Risks/Study notes**: Unit handling must stay in bytes; mismatch vs computed size would indicate parser or fixture drift.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/id`
- **Purpose**: Cache instance identifier in sysfs fixture.
- **Key config/symbol**: `5` (kernel-provided cache ID, not cache level).
- **Dependencies/Integration**: Interpreted alongside `level` and CPU-sharing fields when building topology.
- **Risks/Study notes**: Treat as opaque ID; code must not assume ordering/contiguity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/level`
- **Purpose**: Declares cache hierarchy level for this cache index.
- **Key config/symbol**: `2` => L2 cache.
- **Dependencies/Integration**: Used with `type` and `size` for per-level cache reporting in host capabilities.
- **Risks/Study notes**: Confusing `index2` path with level can cause logic bugs; level must come from file content.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/number_of_sets`
- **Purpose**: Provides cache set count for geometry reconstruction.
- **Key config/symbol**: `2048` sets.
- **Dependencies/Integration**: Combined with line size, associativity, partition to derive total size.
- **Risks/Study notes**: Numeric parsing must handle large integers reliably; useful consistency check against `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/physical_line_partition`
- **Purpose**: Captures partition factor in size formula.
- **Key config/symbol**: `1` (no extra partition multiplier).
- **Dependencies/Integration**: Participates in computed cache capacity and validation.
- **Risks/Study notes**: Often constant but should not be hardcoded in parser logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Key config/symbol**: `20,44` indicates two logical CPUs share this L2.
- **Dependencies/Integration**: Cross-checks with `shared_cpu_map`; drives shared-cache topology in capabilities output.
- **Risks/Study notes**: Parser must support list/range syntax generally, even though this fixture is simple.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of shared CPUs.
- **Key config/symbol**: `1000,00100000` (cpumask chunks representing CPUs 20 and 44).
- **Dependencies/Integration**: Alternative representation of `shared_cpu_list`; useful for robust topology parsing tests.
- **Risks/Study notes**: Endianness/chunk-order handling is error-prone; map/list disagreement should be treated as suspicious.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/size`
- **Purpose**: Declares cache capacity string from sysfs.
- **Key config/symbol**: `2048K` (2 MiB).
- **Dependencies/Integration**: Used directly in XML and indirectly validated against geometric fields.
- **Risks/Study notes**: Parser must handle `K` suffix semantics consistently (binary-vs-decimal assumptions can break comparisons).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/type`
- **Purpose**: Cache type classification.
- **Key config/symbol**: `Unified` (instruction+data).
- **Dependencies/Integration**: Affects capability reporting and potential scheduling/resctrl interpretation.
- **Risks/Study notes**: String matching should be case/format robust if other fixtures vary (`Data`, `Instruction`, etc.).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/uevent`
- **Purpose**: Placeholder for kernel uevent metadata in sysfs mirror.
- **Key config/symbol**: empty content.
- **Dependencies/Integration**: Usually not needed for cache capability extraction; included for filesystem fidelity.
- **Risks/Study notes**: Test code must tolerate empty files without treating them as missing/corrupt data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/cache/index2/ways_of_associativity`
- **Purpose**: Records cache associativity.
- **Key config/symbol**: `16` ways.
- **Dependencies/Integration**: Core input for computed cache size and topology detail.
- **Risks/Study notes**: Geometry consistency check: `2048 sets * 16 ways * 64 line * 1 partition = 2,097,152 bytes`, matching `2048K`; strong indicator fixture is internally coherent.

