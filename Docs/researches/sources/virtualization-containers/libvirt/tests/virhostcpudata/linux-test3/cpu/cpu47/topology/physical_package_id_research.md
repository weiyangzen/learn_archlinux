# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu47/topology/physical_package_id

Source group: `group-031899-bf9631788344`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu47/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology sysfs data in libvirt tests; records the core identifier for logical CPU `cpu47`.
- **Important symbol/configuration**: Raw value `5` (core ID).
- **Dependencies**: Interpreted together with sibling topology files (`physical_package_id`, likely `thread_siblings*`, `core_siblings*`) under the same mock CPU directory.
- **Integration role**: Helps test code reconstruct socket/core/thread layout from host CPU data; this value contributes to grouping `cpu47` with other CPUs sharing core ID `5` in the same package.
- **Risks**: If inconsistent with related fixture files, tests may validate an impossible topology or fail nondeterministically when matching expected CPU maps.
- **Study notes**: Treat as data-only test input mirroring `/sys/devices/system/cpu/cpu*/topology/core_id`; correctness depends on cross-file consistency, not this file alone.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu47/topology/physical_package_id`

- **Purpose**: Fixture value for CPU socket/package assignment of logical CPU `cpu47` in libvirt host-CPU-data tests.
- **Important symbol/configuration**: Raw value `1` (physical package/socket ID).
- **Dependencies**: Must align with `core_id` and other CPU directories in `linux-test3` to represent a coherent multi-socket topology.
- **Integration role**: Used by topology parsing/normalization paths to place `cpu47` under package `1`, affecting NUMA/placement and capability modeling tests.
- **Risks**: Mislabeling package ID can silently skew expected socket counts or CPU affinity calculations in tests built from this dataset.
- **Study notes**: This is a scalar sysfs-mimic input (`.../topology/physical_package_id`); validate by comparing all `cpu*/topology/physical_package_id` values in the same fixture set.

