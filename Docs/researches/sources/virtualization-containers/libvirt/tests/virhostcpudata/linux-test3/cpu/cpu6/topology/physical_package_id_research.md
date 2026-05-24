# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu6/topology/physical_package_id

Source group: `group-031903-89e38fef0e69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu6/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology, representing `cpu6`’s core identifier.
- **Important symbol/config**: Literal value `1` (single-line file), matching Linux sysfs-style topology data.
- **Dependencies**: Consumed by libvirt test logic that parses host CPU topology fixtures under `virhostcpudata/linux-test3`.
- **Integration role**: Helps validate mapping from per-CPU topology files into libvirt’s internal host CPU model (core/thread/socket grouping logic).
- **Risks**:
  - Easy to misread without sibling files (`thread_siblings*`, other `cpu*/topology/*`) for context.
  - If fixture expectations change (e.g., parser assumptions about numbering), this hardcoded value can cause subtle test mismatches.
- **Study notes**: Verify consistency against adjacent CPUs in the same fixture set to confirm whether `core_id=1` is shared across SMT siblings or reused across sockets.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Fixture value indicating which physical package/socket `cpu6` belongs to.
- **Important symbol/config**: Literal value `2`, representing socket/package index in this test dataset.
- **Dependencies**: Same topology parsing test path; interpreted alongside `core_id`, sibling masks, and other CPU directories.
- **Integration role**: Drives validation of socket/package detection in libvirt host CPU discovery tests, especially multi-socket topology handling.
- **Risks**:
  - Socket numbering conventions can differ by environment; fixture correctness is tightly coupled to expected parser behavior.
  - Isolated file review can hide inconsistencies if other CPUs don’t align with package `2`.
- **Study notes**: Cross-check all `physical_package_id` files in `linux-test3` to confirm intended socket distribution and ensure `cpu6` placement is coherent with test assertions.

