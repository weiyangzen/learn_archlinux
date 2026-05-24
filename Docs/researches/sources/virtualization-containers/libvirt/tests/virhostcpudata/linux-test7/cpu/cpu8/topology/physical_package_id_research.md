# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu8/topology/physical_package_id

Source group: `group-032023-0f2d5086fa2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu8/topology/core_id`

- **Purpose**: Test-fixture leaf file representing Linux CPU topology data for logical CPU `cpu8`; specifically its core index within a package.
- **Important value/config**: Contains `2`, meaning this logical CPU is mapped to core ID 2.
- **Dependencies**: Consumed with sibling topology files under the same `cpu8` directory (especially `physical_package_id`) and by libvirt host CPU data parsing logic used in tests.
- **Integration role**: Helps validate that libvirt reconstructs CPU topology correctly from sysfs-like fixture inputs (`cpu*/topology/*`).
- **Risks**: If this value is changed without matching related fixture fields, tests may still parse but assert incorrect topology relationships.
- **Study notes**: Interpret `core_id` only relative to its package/socket context; it is not globally unique across all packages.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu8/topology/physical_package_id`

- **Purpose**: Test-fixture leaf file representing the socket/package assignment for logical CPU `cpu8`.
- **Important value/config**: Contains `0`, meaning this CPU belongs to physical package (socket) 0.
- **Dependencies**: Paired with `core_id` and other per-CPU topology fixture files to model full host CPU layout in `linux-test7`.
- **Integration role**: Enables tests to verify package-level grouping and socket-aware topology handling in libvirt’s host CPU data ingestion.
- **Risks**: Inconsistent package IDs across fixture CPUs can produce misleading topology expectations and brittle test outcomes.
- **Study notes**: `physical_package_id` provides the socket boundary; combine with `core_id` to reason about core placement within that socket.

