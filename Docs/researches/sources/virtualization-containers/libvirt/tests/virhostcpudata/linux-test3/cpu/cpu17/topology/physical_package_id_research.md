# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu17/topology/physical_package_id

Source group: `group-031833-a07a57d5c34f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu17/topology/core_id`

- **Purpose**: Test fixture value for CPU 17’s `core_id` in a mocked Linux `sysfs` CPU topology tree.
- **Important symbol/config**: Contents are `4`, meaning logical CPU 17 is assigned to core index 4 (within its package’s numbering domain).
- **Dependencies**: Interpreted together with sibling topology files (`physical_package_id`, likely `thread_siblings*`, etc.) and libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt’s Linux host CPU topology reader maps per-CPU core IDs correctly from `.../topology/core_id`.
- **Risks**:  
  - If sibling fixture values are inconsistent, topology reconstruction tests can become misleading.  
  - Core ID uniqueness assumptions can be wrong if test logic incorrectly treats `core_id` as globally unique instead of package-scoped.
- **Study notes**: Compare with other `cpu*/topology/core_id` files in `linux-test3` to confirm expected sharing/duplication patterns for SMT and multi-socket layout.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu17/topology/physical_package_id`

- **Purpose**: Test fixture value for CPU 17’s socket/package assignment in mocked Linux `sysfs`.
- **Important symbol/config**: Contents are `3`, meaning CPU 17 belongs to physical package (socket) 3.
- **Dependencies**: Used with `core_id` and other per-CPU topology fixtures; consumed by libvirt virhostcpudata test paths that parse `.../topology/physical_package_id`.
- **Integration role**: Verifies package/socket detection and grouping logic in host CPU topology modeling.
- **Risks**:  
  - Off-by-one or inconsistent package IDs across fixture CPUs can break expected NUMA/socket topology assertions.  
  - Changes in parser assumptions (string parsing, whitespace handling) can cause silent misclassification if fixture coverage is narrow.
- **Study notes**: Cross-check all CPUs assigned to package `3` in this dataset to validate expected socket population and relation to core/thread sibling maps.

