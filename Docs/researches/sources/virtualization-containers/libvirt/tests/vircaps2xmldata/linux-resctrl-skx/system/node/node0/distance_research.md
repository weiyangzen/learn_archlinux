# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/system/node/node0/distance

Source group: `group-030888-7c472990440d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/system/node/node0/cpulist`

- **Purpose**: Test fixture for Linux sysfs NUMA topology, representing CPUs assigned to `node0`.
- **Important symbols/configuration**: Value is `0`, i.e. only logical CPU 0 belongs to this NUMA node in this mocked environment.
- **Dependencies**: Consumed alongside sibling node files (`cpumap`, `distance`) by libvirt test code that parses sysfs-like topology data.
- **Integration role**: Helps `vircaps2xml` tests produce deterministic host capabilities XML for the `linux-resctrl-skx` scenario.
- **Risks**: Single-CPU mapping is highly simplified; code paths assuming multi-CPU lists/ranges (`0-3`, `0,2`) are not exercised by this file alone.
- **Study notes**: Compare with other fixtures that include ranges to validate parser behavior beyond trivial input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/system/node/node0/cpumap`

- **Purpose**: Bitmask-style CPU membership file for `node0` in the same sysfs fixture set.
- **Important symbols/configuration**: Value `001` indicates only the first CPU bit is set (CPU 0 active for this node), matching `cpulist`.
- **Dependencies**: Interpreted together with `cpulist`; consistency between both files is important for topology parsing tests.
- **Integration role**: Validates libvirt handling of cpumap format when generating capability data from mocked host state.
- **Risks**: Narrow format sample (short, no separators, one bit set) may miss edge cases like byte ordering, longer masks, or malformed input handling.
- **Study notes**: Confirm parser expectations for cpumap width/padding in other fixtures to understand normalization rules.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx/system/node/node0/distance`

- **Purpose**: NUMA distance metric fixture for `node0`.
- **Important symbols/configuration**: Value `10`, typically the local-node access distance baseline in Linux NUMA distance tables.
- **Dependencies**: Used with node topology files and capability generation logic that may incorporate NUMA locality characteristics.
- **Integration role**: Provides deterministic NUMA distance input so test output remains stable and comparable.
- **Risks**: Single scalar value does not cover multi-node distance matrices or asymmetric distances.
- **Study notes**: Useful as a sanity baseline; look for multi-node fixtures to study how libvirt maps full distance tables into capabilities XML.

