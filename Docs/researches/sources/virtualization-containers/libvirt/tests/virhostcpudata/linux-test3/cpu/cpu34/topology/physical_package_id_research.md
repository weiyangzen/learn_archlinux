# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu34/topology/physical_package_id

Source group: `group-031871-91aff3101d73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu34/topology/core_id`
- **Purpose**: Fixture value for Linux CPU topology in a libvirt host-CPU-data test snapshot.
- **Content / symbol**: Scalar `2` (the `core_id` for logical CPU `cpu34`).
- **Configuration meaning**: Indicates this logical CPU belongs to core index `2` within its package topology view.
- **Dependencies**: Interpreted together with neighboring sysfs-like fixture files (for the same CPU), especially `physical_package_id`, thread siblings, and other per-CPU topology fields.
- **Integration role**: Contributes to libvirt topology parsing/validation tests (mapping logical CPUs to cores/packages).
- **Risks**: If inconsistent with sibling topology fixture files, tests may fail or validate an unrealistic topology.
- **Study notes**: Cross-check this `core_id` against all CPUs sharing package `2` to verify expected SMT/core grouping patterns.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu34/topology/physical_package_id`
- **Purpose**: Fixture value representing socket/package membership for logical CPU `cpu34`.
- **Content / symbol**: Scalar `2` (the `physical_package_id`).
- **Configuration meaning**: Places `cpu34` in physical CPU package/socket `2`.
- **Dependencies**: Must align with other topology fixture entries for `cpu34` and peer CPUs (core IDs, sibling masks, and package-level consistency across dataset).
- **Integration role**: Used by libvirt tests that reconstruct host socket/core/thread topology from captured Linux-style data.
- **Risks**: A mismatched package ID can skew expected NUMA/socket topology and produce misleading parser test coverage.
- **Study notes**: Validate package distribution across all `cpu*` fixture directories in `linux-test3` to ensure this value fits the intended multi-socket layout.

