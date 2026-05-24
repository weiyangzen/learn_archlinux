# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu26/topology/physical_package_id

Source group: `group-031853-5f25cd29f544`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu26/topology/core_id`

- **Purpose**: Test fixture value for Linux sysfs-style CPU topology; records the core index for logical CPU `cpu26`.
- **Important symbol/configuration**: Content is `0`, meaning `cpu26` is assigned to core ID 0 (within its package/NUMA topology context).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests (`virhostcpudata` path suggests fixture-driven topology parsing).
- **Integration role**: Helps validate that libvirt correctly reads and maps per-CPU topology attributes from file-based host data snapshots.
- **Risks**:  
  - Misinterpreting scope: `core_id` is typically package-local, not globally unique across sockets.  
  - Fixture drift: if related topology files change (siblings under `cpu26/topology/`), this value may become internally inconsistent.
- **Study notes**: Verify alongside sibling fields such as `physical_package_id`, `thread_siblings*`, and `core_siblings*` to confirm expected socket/core/thread relationships.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu26/topology/physical_package_id`

- **Purpose**: Test fixture value identifying socket/package placement for logical CPU `cpu26`.
- **Important symbol/configuration**: Content is `2`, meaning `cpu26` belongs to physical CPU package/socket ID 2.
- **Dependencies**: Used with other topology fixture files to emulate `/sys/devices/system/cpu/.../topology/*` for parser tests.
- **Integration role**: Supports validation of multi-socket topology detection and correct grouping of logical CPUs by package in libvirt.
- **Risks**:  
  - Assumption mismatch: package IDs may be non-contiguous or platform-specific in real systems; tests must avoid overfitting to sequential IDs.  
  - Cross-file inconsistency risk if package ID conflicts with sibling masks or other CPUs in the same dataset.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` values in `linux-test3` to confirm intended socket distribution and expected parser output.

