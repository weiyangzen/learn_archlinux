# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu3/topology/physical_package_id

Source group: `group-031938-284c47b4ec67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu3/topology/core_id`

- **Purpose**: Fixture value for CPU topology in a libvirt test dataset (`linux-test4`), representing the Linux sysfs `core_id` for logical CPU `cpu3`.
- **Important symbols/configuration**: Value is `9` (single-line scalar). Interpreted as the core identifier within package/socket scope.
- **Dependencies**: Consumed by libvirt test logic that parses `virhostcpudata`-style host CPU topology fixtures; semantically tied to sibling topology files (`physical_package_id`, thread/core maps, etc.) in the same `cpu3` subtree.
- **Integration role**: Helps validate that topology parsing preserves per-CPU core mapping and cross-file consistency for synthetic host data.
- **Risks**:  
  - Inconsistent `core_id` vs other CPUs or topology metadata can cause false test failures or mask parser bugs.  
  - Assumptions about global uniqueness of `core_id` may be wrong; usually meaningful only with package/socket context.
- **Study notes**: Verify how libvirt combines `core_id` + package/socket IDs when constructing internal topology objects, and whether this fixture participates in SMT/thread-sibling assertions.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu3/topology/physical_package_id`

- **Purpose**: Fixture value for the same logical CPU (`cpu3`), representing Linux sysfs `physical_package_id` (socket/package index).
- **Important symbols/configuration**: Value is `0`, indicating CPU3 belongs to package/socket 0.
- **Dependencies**: Parsed alongside `core_id` and other topology files under `cpu3/topology`; relies on test harness expectations for package grouping.
- **Integration role**: Anchors socket-level placement so libvirt can reconstruct CPU hierarchy (package → core → thread) during host capability tests.
- **Risks**:  
  - Mismatch with other CPUs’ package IDs can invalidate intended topology shape.  
  - If tests assume single-socket hosts, this value may hide multi-socket edge cases.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` values in `linux-test4` to confirm intended socket distribution and detect accidental fixture drift.

