# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu48/topology/thread_siblings_list

Source group: `group-032115-976c111a391e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu48/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology (`core_id`) for logical CPU `48` in `linux-test8`.
- **Important symbol/config**: Literal value `4` (core index within its package/socket context).
- **Dependencies**: Consumed with sibling topology fixture files (especially `thread_siblings_list`, `physical_package_id`) by libvirt host-CPU-data parsing tests.
- **Integration role**: Helps test that libvirt reconstructs CPU/core/thread relationships from sysfs-like test data.
- **Risks**:
  - If inconsistent with sibling files, tests may validate an impossible topology or fail for the wrong reason.
  - Small scalar fixtures are easy to “fix” incorrectly during refactors because meaning is implicit.
- **Study notes**: In this fixture, logical CPU 48 belongs to **core 4**, which should align with its SMT sibling mapping.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu48/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of logical CPU `48`.
- **Important symbol/config**: Literal value `0` (CPU is in physical package/socket 0).
- **Dependencies**: Interpreted alongside per-CPU topology files across the same dataset; package IDs are meaningful only in aggregate.
- **Integration role**: Supports validation of libvirt’s package/socket detection logic from Linux topology inputs.
- **Risks**:
  - Mislabeling package ID can silently skew expected socket/core distribution in tests.
  - Single-package fixtures may under-cover multi-socket edge cases if over-relied upon.
- **Study notes**: This indicates CPU 48 is on socket 0; cross-check with other CPUs in `linux-test8` for socket boundary patterns.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu48/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread sibling relationship of logical CPU `48`.
- **Important symbol/config**: String `48,52` (sibling set for this hardware thread context).
- **Dependencies**: Must be coherent with `core_id` and matching sibling CPU entries (e.g., cpu52 should reference the same sibling pair).
- **Integration role**: Used to test libvirt parsing of Linux thread sibling lists and derivation of threads-per-core.
- **Risks**:
  - Formatting sensitivity (comma-separated list) can break parsers if altered.
  - Asymmetric sibling declarations across CPUs can introduce hard-to-spot fixture defects.
- **Study notes**: This encodes a 2-thread SMT core for CPU 48 (paired with 52), consistent with hyperthreading-style topology fixtures.

