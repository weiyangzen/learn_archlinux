# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu3/topology/physical_package_id

Source group: `group-031861-d6c83bbcfe85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu3/topology/core_id`
- **Purpose**: Test-fixture value for Linux CPU topology, representing `cpu3`’s core index within its package.
- **Important symbol/config**: File content is `0`, i.e., `core_id=0`.
- **Dependencies**: Interpreted together with sibling topology files (especially `physical_package_id`, and typically thread/sibling topology files in the same fixture tree).
- **Integration role**: Part of libvirt’s host CPU data test corpus (`virhostcpudata`), used to validate topology parsing/normalization logic against expected sysfs-style inputs.
- **Risks**: As a scalar fixture, correctness depends on cross-file consistency; `core_id=0` can be valid for many CPUs, so mismatch bugs may hide unless package/thread mapping is also checked.
- **Study notes**: Treat this as a per-logical-CPU attribute, not globally unique across sockets/packages.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu3/topology/physical_package_id`
- **Purpose**: Test-fixture value identifying which physical CPU package/socket `cpu3` belongs to.
- **Important symbol/config**: File content is `1`, i.e., `physical_package_id=1`.
- **Dependencies**: Must align with `core_id` and any sibling CPU entries (`cpu0..cpuN`) to form a coherent multi-socket topology model.
- **Integration role**: Enables libvirt tests to assert that host topology discovery correctly groups logical CPUs by socket/package.
- **Risks**: Off-by-one or inconsistent package IDs across fixture CPUs can cause false failures or, worse, false confidence if expected outputs were derived from flawed fixtures.
- **Study notes**: Combined with `core_id=0`, this implies `cpu3` is on socket/package 1, core 0 (relative to that package), which is a common pattern in dual-socket synthetic test layouts.

