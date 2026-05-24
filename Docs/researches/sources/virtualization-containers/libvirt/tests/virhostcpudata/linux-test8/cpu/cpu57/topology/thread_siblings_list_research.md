# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu57/topology/thread_siblings_list

Source group: `group-032135-86563da03783`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu57/topology/core_id`

- **Purpose**: Test fixture value representing `cpu57`’s core identifier from Linux sysfs topology data.
- **Important symbol/config**: Value is `6` (core index within its package/NUMA/socket context).
- **Dependencies**: Consumed with sibling topology files for the same CPU (e.g., `thread_siblings_list`, `physical_package_id`) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt correctly maps logical CPU 57 to the expected core grouping.
- **Risks**: If fixture values drift from expected dataset semantics, parser/regression tests may fail or mask real topology bugs.
- **Study notes**: Interpret `core_id` only alongside package and sibling metadata; alone it is not globally unique.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu57/topology/physical_package_id`

- **Purpose**: Fixture for CPU socket/package membership of `cpu57`.
- **Important symbol/config**: Value is `1` (CPU 57 belongs to physical package/socket 1).
- **Dependencies**: Correlates with other CPUs in `linux-test8` and with `core_id`/sibling lists to reconstruct full topology.
- **Integration role**: Supports test assertions for multi-socket topology handling in host CPU discovery logic.
- **Risks**: Incorrect package IDs can produce false positives/negatives in socket-aware scheduling and capability tests.
- **Study notes**: Package ID scope is machine-local and kernel-reported; verify consistency across sibling CPU fixture entries.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu57/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT/hyperthread sibling set for `cpu57`.
- **Important symbol/config**: Value `57,61` indicates logical CPUs 57 and 61 share one physical core.
- **Dependencies**: Should align with corresponding `core_id` values for CPUs 57 and 61 and with package placement.
- **Integration role**: Used by libvirt tests to verify thread-sibling parsing and topology graph construction.
- **Risks**: Mismatched sibling lists can break assumptions about SMT pairing and lead to incorrect CPU pinning behavior in higher layers.
- **Study notes**: Sibling list format is comma-separated CPU IDs; compare bidirectionally (CPU57 lists 61 and CPU61 should list 57).

