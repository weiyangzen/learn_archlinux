# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu1/topology/thread_siblings_list

Source group: `group-031233-70ee7028c8c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu1/topology/core_id`

- **Purpose**: Test-fixture copy of Linux sysfs CPU topology for `cpu1`, used by libvirt host CPU data parsing tests.
- **Important symbol/config**: Value is `1`, meaning logical CPU1 is mapped to core ID 1 (within its package).
- **Dependencies**: Interpreted together with sibling/package files in the same fixture directory, and by libvirt test code that emulates `/sys/devices/system/cpu/.../topology`.
- **Integration role**: Helps validate that libvirt correctly ingests per-CPU core identifiers and builds topology models.
- **Risks**: Core IDs are not globally unique across sockets on some systems; mis-assuming global uniqueness can break topology logic.
- **Study notes**: Cross-check against `physical_package_id` and siblings lists to confirm whether this CPU is SMT-enabled or single-threaded in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu1/topology/core_siblings_list`

- **Purpose**: Encodes package-level sibling mask/list for `cpu1` in the fixture.
- **Important symbol/config**: `0-7` indicates CPUs 0 through 7 are in the same core-sibling domain (typically same socket/package sharing higher-level cache/NUMA-local package context).
- **Dependencies**: Parsed using Linux list/range syntax handling in libvirt test paths.
- **Integration role**: Verifies that libvirt handles compressed CPU range strings and derives socket-level grouping correctly.
- **Risks**: Confusing `core_siblings_list` with `thread_siblings_list` can cause wrong socket vs SMT mapping.
- **Study notes**: Compare with per-CPU `physical_package_id`; this value should align with all CPUs in range belonging to package 0 in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu1/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package ID of `cpu1`.
- **Important symbol/config**: `0` means CPU1 belongs to physical package (socket) 0.
- **Dependencies**: Combined with `core_id` and sibling lists to reconstruct full topology.
- **Integration role**: Supports libvirt tests that validate package detection and CPU-to-socket assignment.
- **Risks**: Package numbering is kernel/firmware-reported and zero-based; assuming one-based IDs would misclassify topology.
- **Study notes**: Confirm consistency: `core_siblings_list` of `0-7` is coherent with a single package containing those CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu1/topology/thread_siblings_list`

- **Purpose**: Fixture representation of SMT/thread sibling set for logical CPU1.
- **Important symbol/config**: `1` means CPU1 has no separate hyperthread sibling listed (single-thread core in this fixture view).
- **Dependencies**: Relies on list parsing logic shared with other topology files.
- **Integration role**: Lets tests confirm libvirt behavior for non-SMT (or SMT-disabled) CPUs where thread sibling set contains only self.
- **Risks**: If parser expects multi-CPU sets only, single-value sets could be mishandled.
- **Study notes**: Contrasts with broad `core_siblings_list`; useful to distinguish package peers from thread peers in topology reconstruction.

