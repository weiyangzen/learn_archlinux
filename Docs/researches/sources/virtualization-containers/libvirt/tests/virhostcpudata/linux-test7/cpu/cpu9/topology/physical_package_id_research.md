# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu9/topology/physical_package_id

Source group: `group-032025-f82120d12ce0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu9/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, representing `cpu9`’s core identifier.
- **Important symbol/config**: File content is `3` (single integer), matching Linux sysfs-style `topology/core_id`.
- **Dependencies**: Consumed by libvirt host CPU data test logic that reads per-CPU topology files from fixture trees.
- **Integration role**: Helps validate that libvirt correctly maps logical CPU (`cpu9`) to a core index within topology reconstruction.
- **Risks**:  
  - If this value is inconsistent with sibling topology files, tests may pass/fail for the wrong reason.  
  - Parsers must handle newline-terminated numeric text exactly as in sysfs fixtures.
- **Study notes**: Treat as authoritative fixture input, not computed data; compare with adjacent CPU entries to understand expected SMT/core grouping.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu9/topology/physical_package_id`

- **Purpose**: Test fixture value for socket/package placement of `cpu9`.
- **Important symbol/config**: File content is `0`, corresponding to Linux sysfs `topology/physical_package_id`.
- **Dependencies**: Read alongside `core_id` and other topology files when libvirt test code builds host CPU/socket topology models.
- **Integration role**: Anchors `cpu9` to package/socket `0`, enabling validation of multi-core/multi-socket interpretation in test scenarios.
- **Risks**:  
  - Mismatch with expected fixture topology can mask bugs in socket aggregation logic.  
  - Any non-numeric or formatting drift from sysfs conventions can break parser assumptions.
- **Study notes**: Analyze jointly with `core_id` and nearby CPUs to verify expected package/core relationships in `linux-test7`.

