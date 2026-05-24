# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu36/topology/physical_package_id

Source group: `group-031875-fb1db9743b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu36/topology/core_id`

- **Purpose**: Fixture data for libvirt host CPU topology tests, representing Linux sysfs `core_id` for logical CPU `cpu36`.
- **Key value / symbol**: `3`  
  - Interpreted as logical CPU 36 belonging to core ID 3 (within its package’s numbering scheme).
- **Dependencies**: Consumed with sibling topology files (`physical_package_id`, thread siblings, etc.) under the same test dataset; meaningful only in aggregate.
- **Integration role**: Helps validate libvirt parsing/normalization of host topology (`virhostcpudata`) against expected sysfs-style inputs.
- **Risks / caveats**:
  - `core_id` numbering is platform/kernel-dependent and not globally unique without package context.
  - Editing this single value without updating related topology files can silently invalidate fixture consistency.
- **Study notes**: Treat as raw kernel-exported test input, not a derived libvirt abstraction.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu36/topology/physical_package_id`

- **Purpose**: Fixture data for the same test host snapshot, representing Linux sysfs `physical_package_id` for logical CPU `cpu36`.
- **Key value / symbol**: `0`  
  - Indicates CPU 36 is in socket/package 0.
- **Dependencies**: Complements `core_id` and other per-CPU topology attributes; package ID is required to disambiguate core placement across sockets.
- **Integration role**: Used by topology-detection tests to confirm libvirt maps CPUs to correct physical package/socket boundaries.
- **Risks / caveats**:
  - Socket/package IDs may be sparse/non-contiguous on real systems; tests must not assume dense numbering unless fixture-wide constraints do.
  - Inconsistent package IDs across related fixture files can produce misleading test failures.
- **Study notes**: Read together with `cpu36/topology/core_id` (`3`) to interpret placement as core 3 in package 0.

