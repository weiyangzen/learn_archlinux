# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu28/topology/thread_siblings_list

Source group: `group-032071-2dd419d34f9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu28/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs `core_id` for logical CPU 28.
- **Important symbol/config**: `7` means CPU 28 is mapped to core index 7 (within its package).
- **Dependencies**: Consumed with sibling/topology files (especially `thread_siblings_list`, `physical_package_id`) by libvirt host CPU topology parsing tests.
- **Integration role**: Helps libvirt validate core-level grouping logic (which logical CPUs belong to the same physical core).
- **Risks**: If inconsistent with siblings data, topology reconstruction in tests can silently validate wrong assumptions or fail in non-obvious ways.
- **Study notes**: In Linux topology fixtures, `core_id` is local to package, not globally unique across all sockets.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu28/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of logical CPU 28.
- **Important symbol/config**: `0` indicates CPU 28 belongs to package/socket 0.
- **Dependencies**: Interpreted alongside per-CPU topology entries across the dataset to build full NUMA/socket/core model in tests.
- **Integration role**: Verifies libvirt’s package/socket detection and placement logic for host capabilities reporting.
- **Risks**: Package IDs are platform-provided labels; tests may overfit to numbering assumptions (e.g., expecting contiguous IDs).
- **Study notes**: Socket ID correctness is critical for scheduler pinning and capability exposure paths in virtualization stacks.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu28/topology/thread_siblings_list`

- **Purpose**: Fixture expressing SMT thread siblings for logical CPU 28.
- **Important symbol/config**: `24,28` means CPUs 24 and 28 share one physical core (2-way SMT pair).
- **Dependencies**: Must align with `core_id` and global CPU fixture set; parser expects Linux list format (comma/range syntax).
- **Integration role**: Drives libvirt validation of hyperthread sibling detection and thread-to-core mapping.
- **Risks**: Format/parsing edge cases (ranges, sparse sets) and mismatch vs. `core_id` can break topology derivation.
- **Study notes**: This value strongly implies SMT enabled in the fixture; useful anchor when checking expected vCPU pinning behavior in tests.

