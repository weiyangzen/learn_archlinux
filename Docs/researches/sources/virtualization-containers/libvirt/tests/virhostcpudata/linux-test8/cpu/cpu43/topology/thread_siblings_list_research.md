# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu43/topology/thread_siblings_list

Source group: `group-032105-e5f3a9b352cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu43/topology/core_id`

- **Purpose**: Fixture value representing Linux sysfs CPU topology for logical CPU `43` (`core_id`).
- **Important symbol/config**: `2` means this logical CPU is mapped to core ID 2 (within its package/NUMA topology model).
- **Dependencies**: Consumed with sibling topology files (`thread_siblings_list`) and package mapping (`physical_package_id`) in the same fixture tree.
- **Integration role**: Helps libvirt host-CPU discovery tests verify parsing and reconstruction of host topology from sysfs-like data.
- **Risks**: Misaligned core IDs across fixture CPUs can create false test failures or hide parser bugs.
- **Study notes**: In Linux topology, `core_id` is not globally unique without package/socket context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu43/topology/physical_package_id`

- **Purpose**: Fixture value for CPU `43` socket/package membership.
- **Important symbol/config**: `3` indicates logical CPU 43 belongs to physical package (socket) 3.
- **Dependencies**: Interpreted together with `core_id` and thread sibling metadata to build full CPU hierarchy.
- **Integration role**: Supports tests that validate libvirt’s multi-socket topology handling and host capability modeling.
- **Risks**: Incorrect package IDs can distort expected socket/core/thread counts in tests.
- **Study notes**: Package IDs may be sparse or non-zero-based in real systems; fixture readers must not assume compact numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu43/topology/thread_siblings_list`

- **Purpose**: Fixture encoding SMT sibling relationship for logical CPU `43`.
- **Important symbol/config**: `43,47` means CPUs 43 and 47 are hardware threads of the same physical core.
- **Dependencies**: Must be consistent with per-CPU topology entries for CPU 47 and matching `core_id`/`physical_package_id`.
- **Integration role**: Used by libvirt tests to verify thread-sibling parsing and correct thread-per-core inference.
- **Risks**: Asymmetric or inconsistent sibling lists between paired CPUs can break topology validation logic.
- **Study notes**: `thread_siblings_list` is a canonical Linux sysfs signal for SMT grouping; parser behavior should be checked for list/range formats.

