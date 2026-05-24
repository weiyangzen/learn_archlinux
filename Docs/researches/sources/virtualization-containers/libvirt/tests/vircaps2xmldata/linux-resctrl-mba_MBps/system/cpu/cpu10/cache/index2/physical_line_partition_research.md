# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/physical_line_partition

Source group: `group-030545-975e279fa224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/coherency_line_size`

- **Purpose**: Fixture value for Linux sysfs cache metadata (`cache/index2`) used by libvirt capability-to-XML tests.
- **Important symbol/config**: `64` bytes cache line size.
- **Dependencies**: Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry.
- **Integration role**: Helps `vircaps2xmldata` tests verify libvirt reads/cache-describes host CPU correctly.
- **Risks**: If inconsistent with other geometry files, generated capabilities XML may mismatch expected output.
- **Study notes**: `64` is typical x86 line size; good anchor for sanity checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/id`

- **Purpose**: Cache instance identifier in sysfs fixture.
- **Important symbol/config**: `8` (kernel-provided cache ID, not cache level/index name).
- **Dependencies**: Interpreted alongside `shared_cpu_list/map` to model which CPUs share this cache.
- **Integration role**: Stabilizes deterministic XML output for cache topology.
- **Risks**: Treating this as a global unique hardware ID across systems can be unsafe; it is fixture-specific.
- **Study notes**: Distinguish `id` from directory name `index2`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/level`

- **Purpose**: Cache hierarchy level for this entry.
- **Important symbol/config**: `2` => L2 cache.
- **Dependencies**: Works with `type` and `size` to classify cache node in capabilities XML.
- **Integration role**: Ensures libvirt emits correct level in CPU/cache topology representation.
- **Risks**: Mislabeling level changes semantic meaning of topology and may break guest tuning logic/tests.
- **Study notes**: `index2` is not guaranteed to equal “L2” generally; rely on `level` file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/number_of_sets`

- **Purpose**: Set count for cache geometry.
- **Important symbol/config**: `2048` sets.
- **Dependencies**: Combined with line size, associativity, and partitions for total size validation.
- **Integration role**: Supports correctness checks for cache capacity reporting.
- **Risks**: Numeric parsing/units errors can cascade into wrong computed size.
- **Study notes**: With provided fields, computed size matches `2048K` (`2048*16*1*64` bytes).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/physical_line_partition`

- **Purpose**: Physical line partition factor in cache geometry.
- **Important symbol/config**: `1` (no extra partition multiplier effect).
- **Dependencies**: Multiplier in capacity formula with sets/ways/line size.
- **Integration role**: Part of full geometry fidelity in fixture-driven capability extraction.
- **Risks**: Often overlooked field; ignoring it can break size computations on platforms where value != 1.
- **Study notes**: Here it is neutral, but parser should still honor it.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/shared_cpu_list`

- **Purpose**: Human-readable CPU list sharing this cache.
- **Important symbol/config**: `10,34`.
- **Dependencies**: Should align with `shared_cpu_map`.
- **Integration role**: Encodes cache sharing topology (likely SMT siblings or paired cores) for XML topology output.
- **Risks**: Parser bugs in list/range handling can misrepresent sharing groups.
- **Study notes**: Cross-check with map confirms two CPUs in sharing set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/shared_cpu_map`

- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Important symbol/config**: `0004,00000400` (kernel cpumap segment format).
- **Dependencies**: Must correspond to `shared_cpu_list`.
- **Integration role**: Tests robustness of libvirt parsing both list and mask styles from sysfs snapshots.
- **Risks**: Endianness/segment-order interpretation mistakes can map wrong CPUs.
- **Study notes**: Represents CPUs 10 and 34 when decoded across 32-bit chunks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/size`

- **Purpose**: Kernel-exposed cache capacity string.
- **Important symbol/config**: `2048K` (2 MiB).
- **Dependencies**: Should be consistent with geometric fields.
- **Integration role**: Direct input to capability XML cache-size reporting.
- **Risks**: Unit parsing (`K` vs KiB assumptions) can cause subtle mismatches in expected XML.
- **Study notes**: Matches computed geometry, indicating internally consistent fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/type`

- **Purpose**: Cache content type classification.
- **Important symbol/config**: `Unified` (instructions + data).
- **Dependencies**: Paired with `level` and `size` in capability model.
- **Integration role**: Ensures XML reflects unified vs instruction/data cache distinctions.
- **Risks**: Misclassification impacts topology semantics and optimization decisions.
- **Study notes**: Typical for many L2 caches on x86.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/uevent`

- **Purpose**: Sysfs uevent payload placeholder in fixture.
- **Important symbol/config**: Empty content.
- **Dependencies**: Usually optional for capability extraction in this context.
- **Integration role**: Confirms parser/test path tolerates absent uevent details.
- **Risks**: Code that assumes non-empty uevent may fail on sparse snapshots.
- **Study notes**: Empty file is a useful negative/edge-case fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index2/ways_of_associativity`

- **Purpose**: Associativity value for cache geometry.
- **Important symbol/config**: `16` ways.
- **Dependencies**: Used with sets/line size/partition to derive total size.
- **Integration role**: Supports accurate cache topology and size validation in generated capabilities XML.
- **Risks**: Wrong integer parsing (or treating as string without validation) can skew derived cache metrics.
- **Study notes**: Together with other fields yields exact 2 MiB, reinforcing fixture consistency.

