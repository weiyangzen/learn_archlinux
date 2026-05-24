# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu13/topology/physical_package_id

Source group: `group-031825-e0a7c6a6f73f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu13/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology (`sysfs`-style) used by libvirt host CPU data parsing tests.
- **Important symbol/config**: Raw scalar `3` = logical CPU `cpu13` is assigned core ID `3` within its package.
- **Dependencies**: Consumed with sibling topology files (especially `physical_package_id`, thread siblings, etc.) by libvirt test code that reconstructs host topology.
- **Integration role**: Part of the deterministic `linux-test3` dataset; helps validate that parser/topology builder maps CPU->core correctly.
- **Risks**:
  - Fixture drift if other topology files are edited without keeping this mapping consistent.
  - Ambiguity if tests assume global core numbering vs per-package numbering.
- **Study notes**: Compare with all `cpu*/topology/core_id` values in the same fixture to verify expected core/thread layout and NUMA/socket assumptions.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu13/topology/physical_package_id`

- **Purpose**: Test fixture for CPU socket/package membership in libvirt host CPU topology tests.
- **Important symbol/config**: Raw scalar `3` = `cpu13` belongs to physical package (socket) ID `3`.
- **Dependencies**: Interpreted jointly with `core_id` and other per-CPU topology files to build hierarchical topology (package -> core -> CPU/thread).
- **Integration role**: Ensures libvirt test logic handles non-zero, possibly multi-socket package IDs correctly in `linux-test3`.
- **Risks**:
  - Inconsistency with other CPUs’ package IDs can produce invalid synthetic topology and misleading test failures.
  - Assumptions in consuming code about contiguous/zero-based package IDs may be exposed by this value.
- **Study notes**: Validate package-level grouping by scanning all `physical_package_id` files in `linux-test3`; confirm expected CPUs share package `3` and align with other topology metadata.

