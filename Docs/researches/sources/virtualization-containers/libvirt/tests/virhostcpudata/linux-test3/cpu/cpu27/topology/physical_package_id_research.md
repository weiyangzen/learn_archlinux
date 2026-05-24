# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu27/topology/physical_package_id

Source group: `group-031855-46d51d5598b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu27/topology/core_id`

- **Purpose**: Provides the Linux sysfs-style core identifier for logical CPU `27` in this libvirt host CPU data fixture.
- **Important symbol/configuration**: Value is `0` (core ID within a package).
- **Dependencies**: Interpreted together with sibling topology files for the same CPU (notably `physical_package_id`, and typically thread/core topology fields in the same fixture tree).
- **Integration role**: Used by libvirt test logic that reconstructs CPU topology from fixture data and validates parsing/mapping behavior against expected Linux layout semantics.
- **Risks**:
  - As a single scalar, it is context-dependent; misreading it without package/thread context can produce wrong topology assumptions.
  - If fixture consistency is broken across related topology files, tests may fail in non-obvious ways.
- **Study notes**: Treat `core_id=0` as “core index inside socket/package,” not as a globally unique CPU identifier.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu27/topology/physical_package_id`

- **Purpose**: Provides the Linux sysfs-style physical package (socket) identifier for logical CPU `27` in the same fixture.
- **Important symbol/configuration**: Value is `1` (CPU belongs to package/socket 1).
- **Dependencies**: Must be correlated with `core_id` and other per-CPU topology attributes in `linux-test3` to derive full socket/core/thread placement.
- **Integration role**: Supports libvirt tests that verify host CPU topology detection across multiple packages/sockets.
- **Risks**:
  - Package numbering is platform/fixture-defined; assuming contiguous/global semantics beyond this fixture can mislead analysis.
  - Inconsistent package IDs across fixture files can invalidate expected NUMA/socket topology outcomes.
- **Study notes**: Combined with `core_id=0`, this indicates logical CPU 27 maps to core 0 on package 1 within this test dataset.

