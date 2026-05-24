# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu6/topology/thread_siblings_list

Source group: `group-032141-f400bcd826bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu6/topology/core_id`
- **Purpose:** Test fixture value for Linux CPU topology (`cpu6`), mirroring sysfs `core_id`.
- **Important symbol/config:** Raw value is `1`, meaning logical CPU 6 belongs to core index 1 (within its socket/package namespace).
- **Dependencies:** Interpreted together with `physical_package_id` and `thread_siblings_list` in the same fixture tree.
- **Integration role:** Helps libvirt host-CPU discovery tests validate parsing/grouping of logical CPUs into cores.
- **Risks:** `core_id` is not globally unique across sockets; using it alone can cause wrong topology assumptions.
- **Study notes:** Always pair `core_id` with package/socket ID when reconstructing topology.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu6/topology/physical_package_id`
- **Purpose:** Fixture for CPU socket/package membership of logical CPU 6.
- **Important symbol/config:** Raw value is `2`, indicating socket/package ID 2.
- **Dependencies:** Combined with `core_id=1` and siblings data to form full SMT/core/socket mapping.
- **Integration role:** Verifies libvirt test logic can separate same `core_id` values across different packages.
- **Risks:** Package numbering is platform/kernel-enumeration dependent; tests should avoid overfitting to absolute IDs.
- **Study notes:** Treat as a grouping key for socket-level topology and NUMA-adjacent reasoning in higher layers.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu6/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT sibling relationship list of logical CPU 6.
- **Important symbol/config:** Raw value is `2,6`, indicating CPUs 2 and 6 are thread siblings on the same physical core.
- **Dependencies:** Must be consistent with `core_id`/`physical_package_id` across both `cpu2` and `cpu6` fixture directories.
- **Integration role:** Exercises libvirt parsing of Linux list syntax and sibling grouping for thread topology.
- **Risks:** Inconsistent sibling reciprocity (if `cpu2` does not list `2,6`) would make fixture internally invalid.
- **Study notes:** This is list-format data (not a bitmask); parser behavior for ranges/commas is an important test surface.

