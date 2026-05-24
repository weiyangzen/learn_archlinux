# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu9/topology/physical_package_id

Source group: `group-031909-094031d9d90a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu9/topology/core_id`

- **Purpose**: Test fixture data point representing Linux sysfs CPU topology for logical CPU `cpu9`; `core_id` identifies which core this logical CPU belongs to within a package.
- **Important symbol/config**: Value is `2` (core index as exposed by kernel/sysfs for this fixture).
- **Dependencies**: Consumed by libvirt host-CPU parsing test logic that reads `tests/virhostcpudata/.../cpu/*/topology/*` files in a sysfs-like layout.
- **Integration role**: Helps validate that libvirt reconstructs CPU topology (thread/core/socket relationships) correctly from per-CPU topology files.
- **Risks**: `core_id` semantics are local to kernel topology reporting and can repeat across packages; using it without `physical_package_id` can mis-group CPUs.
- **Study notes**: Interpret jointly with sibling topology files (especially `physical_package_id`, `thread_siblings*`, and `core_siblings*`) to understand full placement.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu9/topology/physical_package_id`

- **Purpose**: Test fixture data point for socket/package membership of logical CPU `cpu9`.
- **Important symbol/config**: Value is `3` (physical CPU package/socket ID in this fixture).
- **Dependencies**: Used by the same libvirt test ingestion path that emulates Linux sysfs CPU topology.
- **Integration role**: Combined with `core_id=2`, this places `cpu9` on core 2 of package/socket 3 for topology validation.
- **Risks**: Package IDs are environment-specific labels, not guaranteed contiguous or stable across systems; tests rely on fixture consistency, not universal numbering.
- **Study notes**: Cross-check with other `cpu*/topology/physical_package_id` files in `linux-test3` to verify expected socket distribution and parser behavior.

