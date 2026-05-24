# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu15/topology/physical_package_id

Source group: `group-031993-1b51bda702bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu15/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs `core_id` for logical CPU `cpu15`.
- **Important symbol/config**: Value is `3`, meaning this logical CPU is assigned to core index 3 (within its package/NUMA topology context as modeled by the fixture).
- **Dependencies**: Interpreted together with sibling topology files (`physical_package_id`, possibly thread/core sibling maps in the same fixture tree). On its own, it is just a scalar datum.
- **Integration role**: Used by libvirt host CPU data parsing/tests to validate topology reconstruction from filesystem snapshots (`virhostcpudata` test inputs).
- **Risks**:  
  - Semantics are fixture-specific and hardware-derived; wrong assumptions about global core numbering can cause misread expectations.  
  - If related topology files change without updating this value, topology consistency tests may become misleading.
- **Study notes**: Treat as part of a multi-file topology tuple for `cpu15`, not an independent configuration knob.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu15/topology/physical_package_id`

- **Purpose**: Test fixture value representing Linux sysfs `physical_package_id` for logical CPU `cpu15`.
- **Important symbol/config**: Value is `1`, indicating CPU15 belongs to physical socket/package 1 in this captured topology.
- **Dependencies**: Must align with `core_id` and other per-CPU topology fixture files to describe full socket/core/thread placement.
- **Integration role**: Supports libvirt test validation for host topology detection, especially package/socket grouping logic.
- **Risks**:  
  - Socket numbering is platform-dependent; tests must compare against fixture semantics, not universal numbering conventions.  
  - Inconsistent package IDs across fixture files can create false negatives/positives in topology parsing tests.
- **Study notes**: Combine with `cpu15/topology/core_id` (`3`) to identify CPU15 as core 3 on package 1 within `linux-test7`.

