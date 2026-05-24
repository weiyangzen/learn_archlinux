# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu2/topology/thread_siblings_list

Source group: `group-031161-fd86052ed927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu2/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`) indicating the core index for logical CPU2.
- **Important symbols/config**: `0` (CPU2 is mapped to core ID 0 within its package).
- **Dependencies**: Consumed with sibling/package files in the same topology fixture set.
- **Integration role**: Helps libvirt tests validate host CPU parsing and internal topology modeling.
- **Risks**: As a single scalar, it is only meaningful if consistent with `thread_siblings_list` and `core_siblings_list`.
- **Study notes**: Core IDs are not globally unique across sockets; package context matters.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu2/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package (socket) as CPU2.
- **Important symbols/config**: `2-3` (socket-local CPU set contains logical CPUs 2 and 3).
- **Dependencies**: Must align with `physical_package_id` and other CPUs’ sibling lists in this fixture tree.
- **Integration role**: Used by tests that reconstruct NUMA/socket relationships from sysfs-like data.
- **Risks**: Range syntax parsing (`2-3`) must be handled correctly; mismatch with package IDs can break topology assertions.
- **Study notes**: In Linux topology, “core siblings” usually means package siblings, not SMT thread siblings.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of logical CPU2.
- **Important symbols/config**: `1` (CPU2 belongs to package/socket 1).
- **Dependencies**: Should be consistent with `core_siblings_list` (`2-3`) and peer CPU fixture files.
- **Integration role**: Critical input for libvirt host CPU discovery tests that split CPUs by socket.
- **Risks**: If package IDs and sibling masks drift apart in fixtures, tests may pass/fail for wrong reasons.
- **Study notes**: Package IDs are platform/kernel-reported identifiers and may be sparse/non-zero-based in real systems.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of logical CPU2.
- **Important symbols/config**: `2` (CPU2 has no listed sibling thread; appears single-threaded for this core in fixture).
- **Dependencies**: Interpreted together with `core_id=0` and other CPUs’ thread sibling files.
- **Integration role**: Verifies libvirt handling of SMT presence/absence in topology parsing.
- **Risks**: Easy to misread as missing data; here it likely encodes “no hyperthread pair” for this logical CPU.
- **Study notes**: Compare with other CPU entries in the same dataset to confirm whether fixture models mixed/no-SMT behavior.

