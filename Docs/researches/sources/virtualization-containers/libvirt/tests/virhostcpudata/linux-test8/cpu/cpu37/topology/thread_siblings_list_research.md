# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu37/topology/thread_siblings_list

Source group: `group-032091-082b6064e600`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu37/topology/core_id`

- **Purpose**: Records the Linux sysfs `core_id` value for logical CPU `cpu37` in this libvirt host-CPU test fixture.
- **Important symbol/config**: Value is `1`, meaning this logical CPU maps to core index 1 (within its package’s numbering scheme).
- **Dependencies**: Consumed alongside sibling topology files (`physical_package_id`, `thread_siblings_list`, etc.) by libvirt test code that reconstructs host CPU topology.
- **Integration role**: Helps validate that libvirt’s topology parsing correctly groups SMT threads under the same core.
- **Risks**:  
  - Core IDs are platform-specific and not globally unique across sockets.  
  - Misinterpreting `core_id` without package context can create wrong core grouping.
- **Study notes**: Always correlate with `physical_package_id` and `thread_siblings_list` before inferring full-core identity.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu37/topology/physical_package_id`

- **Purpose**: Captures sysfs `physical_package_id` for `cpu37` in the static test dataset.
- **Important symbol/config**: Value is `1`, indicating logical CPU 37 belongs to socket/package 1.
- **Dependencies**: Used with per-CPU topology files to build socket/core/thread hierarchy in tests.
- **Integration role**: Ensures libvirt can distinguish multi-socket placement when validating host CPU discovery logic.
- **Risks**:  
  - Package numbering may be non-contiguous on some systems.  
  - Treating package IDs as stable across machines can break portability assumptions.
- **Study notes**: For unique physical core identity, combine `(physical_package_id, core_id)`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu37/topology/thread_siblings_list`

- **Purpose**: Stores SMT sibling list for `cpu37` from sysfs.
- **Important symbol/config**: Value `33,37` means CPU 37 shares a physical core with CPU 33.
- **Dependencies**: Interpreted with `core_id` and online CPU maps during topology validation.
- **Integration role**: Critical for verifying libvirt’s hyperthread/SMT awareness and vCPU pinning-related topology logic in tests.
- **Risks**:  
  - Format parsing must handle ranges/lists consistently across kernels (`0-3,8` style can appear elsewhere).  
  - If sibling data conflicts with `core_id`, tests may expose fixture inconsistency.
- **Study notes**: This file is the strongest direct indicator of thread pairing; use it to cross-check inferred core membership from IDs.

