# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/physical_line_partition

Source group: `group-030462-fe0363329db6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/coherency_line_size`
- **Purpose**: Captures cache line size (`64` bytes) for CPU61 cache `index2`.
- **Integration role**: Used by libvirt test fixtures that emulate Linux sysfs cache topology/capabilities input.
- **Dependencies**: Consumed with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry validation.
- **Risks / study notes**: Unit is implicit (bytes); parsers must avoid treating it as KiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/id`
- **Purpose**: Kernel cache identifier (`41`) for this cache instance.
- **Integration role**: Distinguishes cache objects in topology mapping.
- **Dependencies**: Interpreted alongside `level`/`type`/sharing fields.
- **Risks / study notes**: IDs are platform/kernel-instance specific; tests should not over-assume global stability beyond fixture expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/level`
- **Purpose**: Declares cache hierarchy level (`2`).
- **Integration role**: Lets capability conversion classify this as L2.
- **Dependencies**: Must align with `size`, `type`, and sharing data for realistic topology.
- **Risks / study notes**: Mislabeling level can cascade into incorrect NUMA/cache reporting in generated XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/number_of_sets`
- **Purpose**: Number of cache sets (`2048`).
- **Integration role**: Part of raw cache geometry.
- **Dependencies**: Combined with line size and associativity to derive capacity.
- **Risks / study notes**: Cross-check formula: `2048 * 64 * 8 * 1 = 1,048,576` bytes (`1024K`), consistent with `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/physical_line_partition`
- **Purpose**: Physical line partitions per way (`1`).
- **Integration role**: Geometry multiplier in Linux cache sysfs model.
- **Dependencies**: Used with sets/line size/ways.
- **Risks / study notes**: Often `1`; parser should still treat it as meaningful numeric input, not constant.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list (`29,61`) for this cache.
- **Integration role**: Defines which logical CPUs share this L2 object.
- **Dependencies**: Should correspond to `shared_cpu_map`.
- **Risks / study notes**: Parsing must support comma lists/ranges generally; here it is a two-CPU sibling pair.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of shared CPUs (`20000000,20000000`).
- **Integration role**: Machine-oriented equivalent of `shared_cpu_list`.
- **Dependencies**: Must be coherent with list (`29,61` likely bit 29 in each 32-bit segment).
- **Risks / study notes**: Endianness/segment ordering bugs are common in bitmask parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/size`
- **Purpose**: Total cache capacity (`1024K`).
- **Integration role**: Exposed in generated capabilities/topology XML.
- **Dependencies**: Should match computed geometry fields.
- **Risks / study notes**: String includes unit suffix (`K`); parser must normalize consistently (KiB vs KB expectations).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/type`
- **Purpose**: Cache type classification (`Unified`).
- **Integration role**: Indicates combined instruction/data cache at this level.
- **Dependencies**: Interpreted with `level` to classify L2 unified behavior.
- **Risks / study notes**: Enum parsing should be case/variant robust where possible.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/uevent`
- **Purpose**: Placeholder for sysfs uevent metadata; empty in this fixture.
- **Integration role**: Confirms parser tolerance for empty optional files.
- **Dependencies**: None required for cache geometry/topology.
- **Risks / study notes**: Empty-file handling must not be treated as error in fixture-driven tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index2/ways_of_associativity`
- **Purpose**: Cache associativity (`8` ways).
- **Integration role**: Core geometry parameter for capability modeling.
- **Dependencies**: Used with sets/line size/partition; validates against `size`.
- **Risks / study notes**: Must parse as integer; non-power-of-two values exist on some systems, so logic should not hardcode assumptions.

