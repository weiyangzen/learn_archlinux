# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/topology/thread_siblings_list

Source group: `group-031633-bb24305e33d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/topology/core_id`
- **Purpose**: Fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU `112`.
- **Important symbol/config**: `2160` (core identifier as exposed by kernel topology).
- **Dependencies**: Parsed alongside sibling/package topology files in the same fixture tree; depends on Linux sysfs semantics.
- **Integration role**: Helps libvirt host-CPU-data tests validate topology parsing and mapping behavior for the `linux-subcores3` scenario.
- **Risks**: If this ID is inconsistent with sibling/package mappings in nearby fixture files, tests may fail or validate the wrong assumption.
- **Study notes**: `core_id` is not necessarily contiguous/small; large numeric IDs can be intentional in synthetic or specific platform topologies.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/topology/core_siblings_list`
- **Purpose**: Encodes the core-level sibling mask/list for CPU `112`.
- **Important symbol/config**: `80,88,96,104,112` (CPUs considered in the same core-sibling domain by kernel topology rules).
- **Dependencies**: Interpreted together with `thread_siblings_list`, `core_id`, and package IDs of listed CPUs.
- **Integration role**: Provides expected sibling grouping used by libvirt tests when reconstructing host topology from sysfs-like inputs.
- **Risks**: Misalignment with corresponding files under `cpu80/cpu88/...` would create internal fixture inconsistency and brittle test outcomes.
- **Study notes**: Multi-entry core sibling lists here indicate a nontrivial topology case (useful for subcore/sibling parsing edge coverage).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/topology/physical_package_id`
- **Purpose**: Fixture package/socket identifier for logical CPU `112`.
- **Important symbol/config**: `16` (physical package ID).
- **Dependencies**: Must align with package IDs of sibling CPUs and any higher-level NUMA/package expectations in the same dataset.
- **Integration role**: Enables tests to verify correct socket/package attribution when libvirt ingests host CPU topology.
- **Risks**: Incorrect package ID can silently skew topology grouping logic (socket counts, placement assumptions).
- **Study notes**: Package IDs are kernel-exposed identifiers; they are identifiers, not guaranteed dense indices.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/topology/thread_siblings_list`
- **Purpose**: Declares thread-level siblings for CPU `112` (SMT/hyperthread pairing/grouping).
- **Important symbol/config**: `112` (only itself listed).
- **Dependencies**: Should be coherent with `core_siblings_list` and overall SMT expectations of the `linux-subcores3` fixture.
- **Integration role**: Exercises parser behavior for cases where a CPU has no additional thread sibling entries.
- **Risks**: If test logic assumes SMT pairs, singleton lists can expose edge-case bugs or false expectations.
- **Study notes**: A singleton thread-sibling list typically models no SMT peer (or SMT disabled/not present) for that logical CPU.

