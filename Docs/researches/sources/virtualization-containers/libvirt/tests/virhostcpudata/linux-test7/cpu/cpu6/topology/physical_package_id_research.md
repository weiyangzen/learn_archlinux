# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu6/topology/physical_package_id

Source group: `group-032019-feda94f5ea3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu6/topology/core_id`

- **Purpose**: Test fixture value for CPU topology, representing `cpu6`’s core ID in a Linux-like sysfs snapshot used by libvirt tests.
- **Important symbols/configuration**: File content is the scalar `0` (newline-terminated), implying `core_id=0` for this logical CPU in the fixture.
- **Dependencies**: Consumed by test code that reads topology data from the `tests/virhostcpudata/.../cpu/*/topology/*` tree. Interpretation depends on sibling files (e.g., package ID, thread siblings) rather than this file alone.
- **Integration role**: Contributes one field to reconstructed host CPU topology during test execution; helps validate libvirt’s parsing/modeling of Linux CPU metadata.
- **Risks**: Alone, value `0` is ambiguous; incorrect sibling values could create inconsistent topology while this file still looks valid. Also sensitive to parser assumptions about formatting (single integer with trailing newline).
- **Study notes**: Verify consistency of `core_id` across related CPUs in `linux-test7` to confirm expected SMT/core grouping and avoid false confidence from single-file inspection.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Test fixture value for socket/package placement of `cpu6` in the same synthetic sysfs dataset.
- **Important symbols/configuration**: File content is `0`, indicating `physical_package_id=0` (socket 0) for this logical CPU.
- **Dependencies**: Read with other topology fields in the fixture tree; meaningful only when correlated with other CPUs’ package/core/thread data.
- **Integration role**: Helps tests verify whether libvirt correctly maps logical CPUs to physical packages when building host CPU topology.
- **Risks**: If package IDs across fixture CPUs are mismatched, topology tests may fail or encode wrong expectations; this file by itself cannot reveal cross-CPU consistency issues.
- **Study notes**: Compare package IDs across all `cpu*` entries in `linux-test7` to confirm intended single-socket vs multi-socket scenario and ensure fixture intent is documented.

