# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu8/topology/thread_siblings_list

Source group: `group-032153-32d553e79b52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu8/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for logical CPU `cpu8` in a libvirt host-CPU-data test dataset.
- **Important symbol/config**: Value is `2`, meaning this logical CPU is assigned to core index 2 (within its package/socket namespace).
- **Dependencies**: Interpreted together with sibling/topology files under the same CPU directory, especially `thread_siblings_list` and `physical_package_id`.
- **Integration role**: Used by libvirt test logic that parses synthetic `/sys/devices/system/cpu/.../topology/*` data to validate topology discovery and mapping behavior.
- **Risks**: On its own, `core_id` is ambiguous without package and sibling context; inconsistencies across fixture files can cause false test failures or hide parser bugs.
- **Study notes**: Verify cross-file consistency: CPUs listed as thread siblings should usually share the same `core_id` and `physical_package_id` in SMT setups.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu8/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of logical CPU `cpu8`.
- **Important symbol/config**: Value is `0`, indicating CPU8 belongs to physical package (socket) 0.
- **Dependencies**: Works jointly with `core_id` and sibling lists to reconstruct full CPU hierarchy (package → core → thread).
- **Integration role**: Supports libvirt tests that confirm host topology parsing yields correct socket/core/thread relationships for capability reporting and placement logic.
- **Risks**: Misaligned package IDs across sibling CPUs can break expected topology invariants and invalidate NUMA/socket-sensitive test scenarios.
- **Study notes**: Check that all CPUs in `thread_siblings_list` for CPU8 also resolve to `physical_package_id=0`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu8/topology/thread_siblings_list`

- **Purpose**: Fixture expressing SMT sibling relationship for logical CPU `cpu8`.
- **Important symbol/config**: Value is `8,12`, meaning CPU8 and CPU12 are thread siblings (same physical core’s logical threads).
- **Dependencies**: Must align with sibling CPU entries (`cpu12`), plus matching `core_id`/`physical_package_id` across both CPUs.
- **Integration role**: Drives libvirt parser tests for thread topology detection, which affects CPU model reporting and pinning/placement decisions.
- **Risks**: Asymmetric sibling declarations (e.g., CPU8 lists 12 but CPU12 does not list 8) or mismatched core/package metadata can produce subtle topology parse errors.
- **Study notes**: Validate bidirectionality and consistency: CPU12’s sibling list should mirror this pair, and both CPUs should share core/package identity.

