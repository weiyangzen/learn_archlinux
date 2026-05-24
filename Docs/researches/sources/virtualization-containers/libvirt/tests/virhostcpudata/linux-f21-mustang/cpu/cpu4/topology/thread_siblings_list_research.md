# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu4/topology/thread_siblings_list

Source group: `group-031165-32c12de119a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu4/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology; identifies CPU4’s core index within its package.
- **Important symbol/config**: `0` (core ID).
- **Dependencies**: Interpreted alongside `physical_package_id` and sibling masks/lists when libvirt test code reconstructs host CPU topology.
- **Integration role**: Helps validate that libvirt’s host CPU discovery maps logical CPU4 to core `0` on its socket/package in this test dataset.
- **Risks**: Alone, `core_id=0` is ambiguous across packages; correctness depends on consistent package/thread sibling data.
- **Study notes**: In multi-socket fixtures, expect repeated `core_id` values across different `physical_package_id`s.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu4/topology/core_siblings_list`

- **Purpose**: Declares CPUs sharing the same physical package (socket) as CPU4.
- **Important symbol/config**: `4-5`.
- **Dependencies**: Must align with other CPUs’ `physical_package_id` and reciprocal sibling lists in the same fixture tree.
- **Integration role**: Used by topology parsing tests to verify socket-level grouping and NUMA/placement-relevant host capabilities.
- **Risks**: Range formatting (`4-5`) requires parser support for list/range syntax; inconsistencies can cause false topology inference.
- **Study notes**: Implies this package has at least logical CPUs 4 and 5 visible in the captured dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Identifies CPU4’s socket/package in the fixture.
- **Important symbol/config**: `2` (package ID).
- **Dependencies**: Cross-checked with package siblings (`core_siblings_list`) and per-CPU package IDs for CPUs 4 and 5.
- **Integration role**: Critical for libvirt test assertions around host socket count and CPU placement policies.
- **Risks**: Package IDs are kernel-exposed identifiers, not guaranteed contiguous/starting at 0 across all systems; tests must avoid over-assuming numbering semantics.
- **Study notes**: Combined with `core_id=0`, this models “core 0 of package 2” for CPU4.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Lists logical CPUs that are SMT/hyperthread siblings of CPU4.
- **Important symbol/config**: `4` (only itself).
- **Dependencies**: Should be consistent with thread sibling data for neighboring CPUs and with core-level topology expectations.
- **Integration role**: Validates that libvirt interprets this CPU as non-SMT (or SMT not exposed) in this fixture snapshot.
- **Risks**: A singleton sibling list may reflect disabled SMT, architecture differences, or capture-time configuration; tests should treat it as fixture-specific, not universal behavior.
- **Study notes**: Contrasts with `core_siblings_list=4-5`, indicating same package peer exists (CPU5) but not same thread/core sibling set for CPU4.

