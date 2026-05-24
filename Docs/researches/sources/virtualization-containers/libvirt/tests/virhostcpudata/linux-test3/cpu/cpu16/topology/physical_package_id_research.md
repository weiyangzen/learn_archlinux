# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu16/topology/physical_package_id

Source group: `group-031831-715c013ace4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu16/topology/core_id`

- **Purpose**: Fixture value for CPU topology in a libvirt host-CPU data test case (`linux-test3`), specifically the `core_id` of logical CPU `cpu16`.
- **Important symbol/configuration**:  
  - Value: `4`  
  - Interpreted as: logical CPU 16 is mapped to core ID 4 (within its package/socket scope).
- **Dependencies**: Consumed by test logic that reads Linux-style CPU topology fixtures (mirroring `/sys/devices/system/cpu/.../topology/core_id` semantics).
- **Integration role**: Helps validate libvirt’s CPU topology parsing/model-building across per-CPU files; meaningful only in combination with sibling topology fields (e.g., package/socket IDs and other CPUs’ core IDs).
- **Risks**:
  - If inconsistent with related fixture files, tests may pass/fail for the wrong reason (topology mismatch vs parser behavior).
  - `core_id` alone is ambiguous without package context.
- **Study notes**:
  - Track how `core_id` is grouped with package/socket values during topology normalization.
  - Verify whether tests assert exact IDs or only structural relationships.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu16/topology/physical_package_id`

- **Purpose**: Fixture value indicating the physical package (socket) assignment for logical CPU `cpu16`.
- **Important symbol/configuration**:  
  - Value: `0`  
  - Interpreted as: CPU 16 belongs to package/socket 0.
- **Dependencies**: Used by the same topology ingestion path as `core_id`, matching Linux sysfs-style topology metadata.
- **Integration role**: Provides socket-level placement required to disambiguate core IDs and build full NUMA/socket/core/thread topology in tests.
- **Risks**:
  - Incorrect package ID can distort simulated multi-socket layout and invalidate scheduler/capability expectations in downstream test assertions.
  - Single-value files are fragile to formatting/parsing assumptions (newline handling, integer parsing strictness).
- **Study notes**:
  - Cross-check this value with other CPUs in `linux-test3` to understand socket distribution.
  - Confirm whether libvirt treats package IDs as opaque labels or requires contiguous numbering.

