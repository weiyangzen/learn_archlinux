# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu27/topology/thread_siblings_list

Source group: `group-032069-2d9318cc785f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu27/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs `core_id` for logical CPU 27 in a captured host topology dataset (`linux-test8`).
- **Important symbol/configuration**: `6` (CPU 27 is assigned core ID 6 within its package/NUMA-local topology model).
- **Dependencies**: Interpreted alongside sibling topology files for the same CPU (`physical_package_id`, `thread_siblings_list`, and typically other per-CPU topology entries in this fixture tree).
- **Integration role**: Input to libvirt host CPU data parsing tests; helps verify correct reconstruction of socket/core/thread hierarchy from sysfs-like data.
- **Risks**: If this value is inconsistent with sibling-thread mappings, tests may encode impossible topology or mask parser issues.
- **Study notes**: Compare with CPU 31’s `core_id` to confirm SMT pairing expectations for `thread_siblings_list=27,31`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu27/topology/physical_package_id`

- **Purpose**: Fixture for Linux sysfs `physical_package_id` of logical CPU 27.
- **Important symbol/configuration**: `3` (CPU 27 belongs to physical package/socket 3 in this captured topology).
- **Dependencies**: Must align with package IDs of CPUs referenced as siblings and with the broader `linux-test8` per-CPU dataset.
- **Integration role**: Used by topology parsing/validation logic to group logical CPUs into sockets during test execution.
- **Risks**: Socket ID mismatches across related CPUs can create invalid cross-socket sibling relationships and brittle test expectations.
- **Study notes**: Validate that all logical CPUs sharing core/thread affinity with CPU 27 also map to package 3.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu27/topology/thread_siblings_list`

- **Purpose**: Fixture for Linux sysfs `thread_siblings_list` for logical CPU 27.
- **Important symbol/configuration**: `27,31` (CPU 27 and CPU 31 are SMT/hyperthread siblings on the same core).
- **Dependencies**: Should be consistent with both CPUs’ `core_id` and `physical_package_id`; parser must correctly handle comma/range list syntax used by sysfs.
- **Integration role**: Critical for tests that validate thread-level topology discovery and sibling mask/list normalization in libvirt.
- **Risks**: Formatting/parsing edge cases (lists vs ranges) and asymmetry (if CPU31 does not reciprocally list 27) can cause subtle test failures.
- **Study notes**: Cross-check reciprocal entry in `cpu31/topology/thread_siblings_list` and ensure both map to the same core/socket.

