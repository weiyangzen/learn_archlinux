# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu32/topology/physical_package_id

Source group: `group-031867-752602f201b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu32/topology/core_id`

- **Purpose**: Declares the Linux sysfs `core_id` for logical CPU `cpu32` in a libvirt host CPU data fixture.
- **Important symbol/config**: Value is `2`, meaning this logical CPU belongs to core index `2` (within its package).
- **Dependencies**: Paired with other topology fixture files under the same CPU path (for example `physical_package_id`, sibling thread/core descriptors) and consumed by libvirt test code that parses synthetic/recorded sysfs trees.
- **Integration role**: Helps libvirt validate CPU topology reconstruction (socket/core/thread mapping) against expected Linux-style topology metadata.
- **Risks**:  
  - If inconsistent with sibling topology files, tests may fail or silently validate wrong mapping assumptions.  
  - `core_id` semantics are kernel/sysfs-derived and not globally unique across packages, so interpretation must be combined with package/socket data.
- **Study notes**: Treat `core_id` as a local identifier scoped by package; compare with `physical_package_id` and any thread-sibling masks when reasoning about full topology.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu32/topology/physical_package_id`

- **Purpose**: Declares the Linux sysfs package/socket identifier for logical CPU `cpu32` in the same libvirt fixture.
- **Important symbol/config**: Value is `0`, placing `cpu32` in physical package (socket) `0`.
- **Dependencies**: Interpreted together with `core_id` and other per-CPU topology files in `linux-test3`; consumed by libvirt host CPU topology parsing tests.
- **Integration role**: Provides socket-level grouping needed for libvirt to model NUMA/socket/core/thread relationships correctly in test scenarios.
- **Risks**:  
  - Mismatch versus other CPUs’ package IDs in the fixture can produce invalid synthetic topology and misleading test outcomes.  
  - Assumes Linux sysfs numbering conventions; portability depends on parser logic, not on these raw values alone.
- **Study notes**: In this fixture fragment, `cpu32` maps to `(package=0, core=2)`; verify coherence with neighboring CPU entries when analyzing expected topology shape.

