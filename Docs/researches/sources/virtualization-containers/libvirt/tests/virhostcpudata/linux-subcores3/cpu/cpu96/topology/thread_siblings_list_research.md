# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu96/topology/thread_siblings_list

Source group: `group-031792-bbe8da3b9aea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu96/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs CPU topology for `cpu96`; records the kernel-reported core identifier.
- **Important symbol/configuration**: `2144` (core ID for this logical CPU in this captured host layout).
- **Dependencies**: Consumed by libvirt host CPU data parsing/tests that read `topology/core_id` files from fixture trees.
- **Integration role**: Helps validate that libvirt correctly ingests non-trivial core numbering (large, non-dense IDs) rather than assuming small sequential IDs.
- **Risks**: Parsers/tests that assume contiguous core IDs or smaller ranges could mis-handle this value.
- **Study notes**: Compare with sibling files for the same CPU to infer topology semantics; core ID is not the same as Linux CPU index (`96`).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu96/topology/core_siblings_list`

- **Purpose**: Fixture for package-level sibling set of `cpu96`, matching Linux `core_siblings_list` semantics.
- **Important symbol/configuration**: `80,88,96,104,112` (logical CPUs considered core siblings, typically sharing package/LLC domain).
- **Dependencies**: Used by topology-reading test logic expecting comma/range-formatted sibling lists.
- **Integration role**: Verifies libvirt handling of sparse sibling sets and multi-CPU grouping in subcore-style layouts.
- **Risks**: Incorrect CSV/range parsing, ordering assumptions, or deduplication bugs could produce wrong socket/package mappings.
- **Study notes**: Cross-check with `physical_package_id=16`; all listed siblings are expected to map consistently to that package in full fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu96/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package association of `cpu96`.
- **Important symbol/configuration**: `16` (physical package ID).
- **Dependencies**: Parsed by libvirt test paths that build socket/package topology from sysfs snapshots.
- **Integration role**: Anchors higher-level grouping so sibling/core data can be validated against socket identity.
- **Risks**: If code assumes package IDs start at 0 and are dense, mapping logic may break on real-world IDs like `16`.
- **Study notes**: Use alongside sibling lists to verify package-consistent grouping behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu96/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread sibling relation of `cpu96`.
- **Important symbol/configuration**: `96` (only itself listed).
- **Dependencies**: Consumed by parsers expecting Linux `thread_siblings_list` formatting.
- **Integration role**: Represents a no-SMT (or SMT-disabled/per-subcore exposed) case for this CPU, important for vCPU placement/topology inference tests.
- **Risks**: Code that assumes at least two siblings for HT systems may misclassify topology.
- **Study notes**: Contrast with broader `core_siblings_list`; here thread-level sibling cardinality is 1 while package-level group is larger.

