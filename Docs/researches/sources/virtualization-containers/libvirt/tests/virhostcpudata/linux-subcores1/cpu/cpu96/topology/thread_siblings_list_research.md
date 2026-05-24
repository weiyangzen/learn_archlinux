# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu96/topology/thread_siblings_list

Source group: `group-031423-eea767741006`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu96/topology/core_id`
- **Purpose**: Fixture value for Linux CPU topology test data (`cpu96`), mirroring `/sys/devices/system/cpu/cpu96/topology/core_id`.
- **Important symbol/config**: `2144` (logical core identifier as exposed by kernel/sysfs on this captured host layout).
- **Dependencies**: Consumed by libvirt test logic that parses host CPU topology snapshots (`virhostcpudata` test corpus).
- **Integration role**: Helps validate that libvirt correctly reads/stores per-CPU core identity in a subcore-oriented topology scenario (`linux-subcores1`).
- **Risks**: `core_id` semantics can differ across architectures/kernel behavior; tests are fixture-sensitive and may fail if parser assumptions normalize/renumber unexpectedly.
- **Study notes**: Interpret as host-reported ID, not guaranteed contiguous or globally portable across machines.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu96/topology/core_siblings_list`
- **Purpose**: Records CPUs sharing the same core-level sibling domain for `cpu96`.
- **Important symbol/config**: `80,88,96,104,112` (five-way sibling set for this core domain).
- **Dependencies**: Parsed by test code validating sibling-mask/list handling from sysfs topology.
- **Integration role**: Critical for checking libvirt’s mapping of core groupings, especially when sibling counts are non-trivial (more than classic SMT=2 patterns).
- **Risks**: Kernel formatting differences (list vs mask interpretation, ordering assumptions) can cause fragile assertions if code expects fixed patterns.
- **Study notes**: This set implies broader “core sibling” grouping than `thread_siblings_list`; useful for distinguishing package/core/thread scopes.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu96/topology/physical_package_id`
- **Purpose**: Fixture for socket/package association of `cpu96`.
- **Important symbol/config**: `16` (physical package/socket ID).
- **Dependencies**: Used by topology parsing tests that build socket/core/thread hierarchy.
- **Integration role**: Anchors `cpu96` within a specific package, enabling validation of cross-CPU grouping by socket in libvirt host CPU discovery.
- **Risks**: Package IDs are platform-specific and may be sparse/non-zero-based; incorrect assumptions in code can break multi-socket logic.
- **Study notes**: Treat as opaque identifier; correctness depends on consistent grouping, not numeric magnitude.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu96/topology/thread_siblings_list`
- **Purpose**: Captures thread-level siblings for `cpu96`.
- **Important symbol/config**: `96` (only itself listed).
- **Dependencies**: Consumed by tests for SMT/thread sibling parsing.
- **Integration role**: Indicates no additional hardware thread sibling for this logical CPU in this dataset; validates libvirt behavior for single-thread-per-core cases within larger sibling domains.
- **Risks**: Easy to misread against `core_siblings_list`; parser bugs may conflate thread siblings with core siblings.
- **Study notes**: Key contrast point: core sibling set has 5 CPUs, but thread sibling set is singleton, suggesting topology mode where SMT pairing is absent or represented differently.

