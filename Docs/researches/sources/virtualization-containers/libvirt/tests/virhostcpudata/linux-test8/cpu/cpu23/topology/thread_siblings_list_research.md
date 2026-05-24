# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu23/topology/thread_siblings_list

Source group: `group-032061-4770b778193e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu23/topology/core_id`

- **Purpose**: Encodes the Linux sysfs `core_id` value for logical CPU `23` in a libvirt host CPU data test fixture.
- **Important value**: `5` (CPU 23 belongs to core index/id 5 within its package).
- **Dependencies**: Interpreted together with sibling topology files (`physical_package_id`, `thread_siblings_list`) and other `cpu*/topology/*` entries in `linux-test8`.
- **Integration role**: Used by libvirt test logic that reconstructs/validates CPU topology from captured host-like data.
- **Risks**: If inconsistent with sibling/thread mappings, tests may fail or mask topology parsing bugs.
- **Study notes**: Compare this `core_id` with the matching sibling CPU (`19`, from `thread_siblings_list`) to verify both threads report the same core identity.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu23/topology/physical_package_id`

- **Purpose**: Stores the socket/package identifier for logical CPU `23` in the same test dataset.
- **Important value**: `3` (CPU 23 is in physical package/socket 3).
- **Dependencies**: Must align with package IDs for CPUs listed as siblings and other CPUs in the same package.
- **Integration role**: Contributes to multi-socket topology reconstruction in libvirt’s host CPU data tests.
- **Risks**: Wrong package ID can cause incorrect NUMA/socket grouping behavior in tests.
- **Study notes**: Check all `cpu*/topology/physical_package_id` values to confirm expected socket distribution in `linux-test8`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu23/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread sibling relationship for logical CPU `23`.
- **Important value**: `19,23` (CPU 23 is hyperthread-paired with CPU 19).
- **Dependencies**: Should be symmetric with `cpu19/topology/thread_siblings_list` and consistent with shared `core_id`.
- **Integration role**: Drives validation of thread/core mapping logic (SMT awareness) in test consumers.
- **Risks**: Asymmetry or mismatch with `core_id` can produce subtle topology validation failures.
- **Study notes**: Verify reciprocal listing and confirm both CPUs map to same `core_id` and `physical_package_id` for internal coherence.

