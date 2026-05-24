# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu12/topology/thread_siblings_list

Source group: `group-029844-740b1de8fb4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu12/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs `core_id` for logical CPU 12 in a captured host-topology snapshot.
- **Important symbol/config**: Value is `12` (core identifier within package scope, as exposed by kernel topology).
- **Dependencies**: Consumed by libvirt test logic that parses `system/cpu/*/topology/*` files to build capabilities XML.
- **Integration role**: Contributes to mapping logical CPUs to cores during `vircaps2xml` conversion tests.
- **Risks**: `core_id` numbering is platform/kernel dependent; assumptions about global uniqueness can break across sockets.
- **Study notes**: Interpret together with `physical_package_id` and sibling lists; alone it does not define SMT relationships.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu12/topology/core_siblings_list`

- **Purpose**: Fixture for sysfs `core_siblings_list` of CPU 12.
- **Important symbol/config**: Value `12-15`, indicating CPUs sharing the same physical package (socket) mask.
- **Dependencies**: Parser logic must correctly handle range syntax (`a-b`) from Linux cpulist format.
- **Integration role**: Used to validate socket/package affinity reconstruction in generated capabilities XML.
- **Risks**: Misparsing range lists or treating this as core-local rather than package-local can distort topology.
- **Study notes**: Compare with `thread_siblings_list` to distinguish package peers vs SMT peers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu12/topology/physical_package_id`

- **Purpose**: Fixture for CPU 12’s socket/package ID.
- **Important symbol/config**: Value `3` (CPU belongs to physical package/socket 3).
- **Dependencies**: Combined with sibling masks and core IDs by test conversion code.
- **Integration role**: Anchors CPU 12 into package-level grouping in capability/topology output.
- **Risks**: Hardcoded expectations can be brittle if reused outside this fixed fixture set.
- **Study notes**: Helps explain why `core_siblings_list` is `12-15` (likely all CPUs in package 3 in this minimal fixture).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu12/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of CPU 12.
- **Important symbol/config**: Value `12`, implying no sibling hyperthread (single-threaded core or SMT disabled in fixture).
- **Dependencies**: Requires cpulist parser support for singleton lists as well as ranges.
- **Integration role**: Validates that conversion logic can represent non-SMT CPUs correctly in topology output.
- **Risks**: If code assumes at least two siblings per core, this case can expose bugs.
- **Study notes**: Contrasts with `core_siblings_list` to show package membership can be multi-CPU even when per-core threading is single.

