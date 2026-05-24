# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu2/topology/physical_package_id

Source group: `group-031839-9a73e5469709`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu2/topology/core_id`

- **Purpose**: Test-fixture leaf value for CPU topology, representing the logical CPU’s `core_id` in a Linux-style sysfs snapshot used by libvirt tests.
- **Observed value**: `0`
- **Important symbol/config**: `core_id` is the per-package core index for `cpu2`.
- **Dependencies**: Consumed by libvirt host-CPU data parsing logic in tests (the test suite reads this file as part of the `linux-test3` fixture tree).
- **Integration role**: Helps validate that topology discovery maps `cpu2` to core `0` (in combination with sibling topology files such as package/socket identifiers).
- **Risks**:
  - If inconsistent with other fixture files (e.g., thread siblings, package ID), tests may fail or validate the wrong topology behavior.
  - Single-value fixture can hide edge cases (non-zero core IDs, sparse numbering).
- **Study notes**: This value is only meaningful when correlated with `physical_package_id` and other CPUs’ topology entries in the same fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Test-fixture leaf value indicating socket/package membership for `cpu2` in the same sysfs-style topology snapshot.
- **Observed value**: `2`
- **Important symbol/config**: `physical_package_id` identifies CPU package (socket) index.
- **Dependencies**: Parsed alongside `core_id` and other topology fields by libvirt test logic for host CPU topology reconstruction.
- **Integration role**: Establishes that `cpu2` belongs to package `2`, enabling tests for multi-socket mapping and correctness of package/core grouping.
- **Risks**:
  - Fixture drift (mismatch across CPUs or expected outputs) can produce brittle or misleading topology test outcomes.
  - Package numbering assumptions (zero-based/contiguous) may not generalize if parser behavior changes.
- **Study notes**: With `core_id=0`, this implies “core 0 of package 2” for `cpu2` within this fixture; verify consistency across sibling CPU directories before drawing broader conclusions.

