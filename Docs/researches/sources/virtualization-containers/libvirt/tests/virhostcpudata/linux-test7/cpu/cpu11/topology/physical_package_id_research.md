# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu11/topology/physical_package_id

Source group: `group-031985-0d7775fa1a68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu11/topology/core_id`

- **Purpose**: Fixture value representing the Linux CPU topology `core_id` for logical CPU `cpu11` in a libvirt host-CPU-data test dataset.
- **Important symbol/configuration**: Literal value `5` (core index within a package/socket context).
- **Dependencies**: Consumed by libvirt test code that parses sysfs-like topology trees under `tests/virhostcpudata/.../cpu/*/topology/`.
- **Integration role**: Helps validate that topology discovery maps logical CPUs to the expected core IDs when replaying captured host data (`linux-test7` profile).
- **Risks**:  
  - Inconsistent `core_id` across sibling CPU fixtures can break topology expectations.  
  - Ambiguity if test assumptions about SMT/thread pairing are changed without updating this fixture.
- **Study notes**: Compare with other `cpu*/topology/core_id` entries in `linux-test7` to confirm core-sharing/threading pattern for `cpu11`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package assignment of logical CPU `cpu11`.
- **Important symbol/configuration**: Literal value `0` (CPU belongs to physical package/socket 0).
- **Dependencies**: Used alongside `core_id`, `thread_siblings*`, and related topology files by libvirt CPU topology parsing tests.
- **Integration role**: Constrains NUMA/socket interpretation in the `linux-test7` synthetic sysfs snapshot; supports validation of package grouping logic.
- **Risks**:  
  - Package ID drift relative to other CPUs in the same dataset can invalidate expected socket layout.  
  - If multi-socket scenarios are introduced, hardcoded `0` may mask missing coverage for nonzero package IDs.
- **Study notes**: Cross-check all `physical_package_id` files in `linux-test7` to verify whether this profile is single-socket by design or partially modeled.

