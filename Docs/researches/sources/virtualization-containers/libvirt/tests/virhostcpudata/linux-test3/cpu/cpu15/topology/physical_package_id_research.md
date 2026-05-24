# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu15/topology/physical_package_id

Source group: `group-031829-3ea362df8422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu15/topology/core_id)

- **Purpose**: Test fixture value representing Linux sysfs CPU topology attribute `core_id` for logical CPU `cpu15`.
- **Important value/config**: `3` (the logical CPU is tagged as core index/id 3 within its package/socket context).
- **Dependencies**: Interpreted together with sibling topology fixtures for the same CPU (`physical_package_id`, likely `thread_siblings*`, `core_siblings*`, etc.) and libvirt host CPU topology parsing code under test.
- **Integration role**: Contributes one datum in the `linux-test3` synthetic host layout used by libvirt tests to validate CPU topology discovery and normalization.
- **Risks**: If this value is inconsistent with other per-CPU topology files in the fixture set, tests may pass/fail for the wrong reason (fixture drift vs parser bug). Core-id semantics can vary across platforms, so assumptions should remain Linux/sysfs-specific.
- **Study notes**: Verify how `cpu15` maps to siblings and NUMA/package grouping in this dataset; confirm whether `core_id` is treated as unique only within a package (usual sysfs behavior).

### FILE: [physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu15/topology/physical_package_id)

- **Purpose**: Test fixture value for sysfs topology attribute `physical_package_id` for logical CPU `cpu15`.
- **Important value/config**: `1` (CPU 15 is assigned to physical package/socket 1).
- **Dependencies**: Must align with all other CPUs in `linux-test3` that belong to the same socket and with parsing logic that builds socket/package topology from sysfs.
- **Integration role**: Defines socket membership for this logical CPU in libvirt’s host CPU data test corpus, affecting expected package/core/thread hierarchy.
- **Risks**: Misalignment with related fixture files can corrupt expected topology shape and mask regressions. Cross-architecture/socket numbering differences may make this fixture non-portable outside intended Linux test assumptions.
- **Study notes**: Cross-check package distribution across all `cpu*/topology/physical_package_id` files in `linux-test3` to confirm intended multi-socket layout and balance.

