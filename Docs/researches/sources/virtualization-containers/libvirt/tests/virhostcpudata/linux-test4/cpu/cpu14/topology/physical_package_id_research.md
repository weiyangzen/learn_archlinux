# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu14/topology/physical_package_id

Source group: `group-031932-d6e5bf0ad801`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu14/topology/core_id`

- **Purpose**: Encodes the Linux sysfs CPU topology `core_id` value for logical CPU `cpu14` in a libvirt host-CPU-data test fixture.
- **Important symbol/configuration**: Value is `18`, meaning this logical CPU is mapped to core identifier 18 (within whatever numbering scheme the fixture models).
- **Dependencies**: Interpreted together with sibling topology files in the same CPU directory (especially `physical_package_id`, thread siblings, and related CPU entries) by libvirt test code that reconstructs host topology.
- **Integration role**: Part of static golden test data under `tests/virhostcpudata`; used to validate parsing/normalization of Linux topology data in libvirt.
- **Risks**: On its own, `18` has no semantic guarantees unless consistent with the rest of the fixture. Mismatch across CPUs can cause false test failures or hide parser bugs.
- **Study notes**: Treat as a raw sysfs snapshot atom, not a computed value. Verify cross-file coherence (same core IDs across SMT siblings if expected).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu14/topology/physical_package_id`

- **Purpose**: Stores the Linux sysfs `physical_package_id` for `cpu14` in the same libvirt test dataset.
- **Important symbol/configuration**: Value is `1`, indicating CPU14 belongs to socket/package 1 in this fixture.
- **Dependencies**: Must align with package assignments of other CPUs in `linux-test4`; consumed with `core_id` and other topology attributes during test parsing.
- **Integration role**: Contributes socket-level placement information for libvirt’s host CPU topology test coverage.
- **Risks**: Incorrect package ID can skew NUMA/socket expectations and invalidate topology-derived assertions.
- **Study notes**: Read jointly with neighboring CPU directories to infer package boundaries; this file alone does not describe total socket count.

