# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu152/topology/thread_siblings_list

Source group: `group-031315-503fd86a003c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu152/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`-style) used by libvirt host CPU data tests for logical CPU `152`.
- **Important symbol/config**: `core_id = 2288` (core identifier within package namespace, not globally unique across all machines).
- **Dependencies**: Interpreted alongside sibling/package files in the same `cpu152/topology/` directory.
- **Integration role**: Helps test libvirt parsing/grouping of CPUs into cores when reading host topology snapshots.
- **Risks**: If edited inconsistently with sibling lists, tests may silently model impossible topology.
- **Study notes**: Large `core_id` suggests synthetic or high-index fixture data intended to stress parser assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu152/topology/core_siblings_list`

- **Purpose**: Declares CPUs sharing the same core-level sibling domain as CPU `152`.
- **Important symbol/config**: `core_siblings_list = 120,128,136,144,152`.
- **Dependencies**: Must align with `physical_package_id` and expected CPU map used by this test dataset.
- **Integration role**: Validates how libvirt handles subcore/core-group relationships and sibling expansion logic.
- **Risks**: Cardinality or membership drift can break expected NUMA/socket/core derivation in tests.
- **Study notes**: Stride pattern (`+8`) indicates structured synthetic topology rather than ad-hoc capture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu152/topology/physical_package_id`

- **Purpose**: Assigns socket/package membership for CPU `152`.
- **Important symbol/config**: `physical_package_id = 17`.
- **Dependencies**: Must be consistent with sibling/core fixtures for other CPUs in package `17`.
- **Integration role**: Used by libvirt test logic to reconstruct package/socket boundaries from host data.
- **Risks**: Mismatch with related fixture files causes contradictory topology graph and misleading failures.
- **Study notes**: High package index is useful for checking parser behavior beyond small socket IDs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu152/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread siblings for CPU `152`.
- **Important symbol/config**: `thread_siblings_list = 152` (singleton).
- **Dependencies**: Interacts with `core_id` and `core_siblings_list`; implies no paired hyperthread sibling for this logical CPU in fixture semantics.
- **Integration role**: Exercises libvirt behavior for CPUs that appear single-threaded at thread-sibling level.
- **Risks**: If test expectations assume SMT pairs, singleton lists can cause false regression signals.
- **Study notes**: Useful edge-case fixture for distinguishing core-group siblings from thread-level siblings.

