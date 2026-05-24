# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu120/topology/thread_siblings_list

Source group: `group-031276-b2adf8228edd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu120/topology/core_id`

- **Purpose**: Encodes Linux sysfs topology attribute `core_id` for logical CPU `120` in a libvirt host CPU data test fixture.
- **Important symbol/config**: Value is `2208` (kernel-reported core identifier, not the logical CPU index).
- **Dependencies**: Interpreted together with sibling/package topology files under the same `cpu120/topology/` directory.
- **Integration role**: Used by libvirt test logic that reconstructs host topology from sysfs snapshots and validates expected parsing/placement behavior.
- **Risks**: Misreading `core_id` as globally unique across all sockets/NUMA domains can cause incorrect grouping; fixture drift vs kernel behavior can break brittle tests.
- **Study notes**: Compare with `thread_siblings_list` to infer whether this core has SMT siblings in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu120/topology/core_siblings_list`

- **Purpose**: Provides kernel topology mask/list of CPUs considered in the same package-level sibling domain as CPU `120`.
- **Important symbol/config**: `120,128,136,144,152`.
- **Dependencies**: Semantics depend on Linux sysfs topology conventions; should be cross-checked with `physical_package_id` and other CPUs’ sibling lists in the fixture.
- **Integration role**: Feeds libvirt topology parsing tests for package/core-domain relationships under the `linux-subcores1` scenario.
- **Risks**: Confusing `core_siblings_list` (package/domain siblings) with `thread_siblings_list` (SMT threads) can produce wrong CPU pinning/topology assumptions.
- **Study notes**: The spaced sequence (step of 8) suggests a constrained/partitioned topology pattern in this synthetic dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu120/topology/physical_package_id`

- **Purpose**: Captures socket/package identifier for logical CPU `120`.
- **Important symbol/config**: Value `17`.
- **Dependencies**: Must align with sibling-list files and other CPUs that share package `17`.
- **Integration role**: Enables tests validating package/socket grouping in libvirt’s host CPU discovery path.
- **Risks**: Assuming package IDs are contiguous or start at zero can cause parser/test errors; IDs are kernel-provided labels.
- **Study notes**: Use alongside `core_siblings_list` to verify all listed CPUs are expected to map to package `17` in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu120/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread siblings for CPU `120`.
- **Important symbol/config**: `120` only (singleton).
- **Dependencies**: Interacts with `core_id` and overall topology assumptions for SMT/hyperthreading presence.
- **Integration role**: Critical for tests ensuring libvirt correctly handles non-SMT (or SMT-disabled/isolated) logical CPUs in host topology parsing.
- **Risks**: Code that assumes at least two thread siblings per core will fail on this valid singleton case.
- **Study notes**: This value indicates CPU `120` has no additional online thread sibling in the captured topology view.

