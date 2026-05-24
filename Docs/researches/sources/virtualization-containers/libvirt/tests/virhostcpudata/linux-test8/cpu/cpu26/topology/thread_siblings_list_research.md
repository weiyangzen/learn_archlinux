# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu26/topology/thread_siblings_list

Source group: `group-032067-67f0dc3e5eb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu26/topology/core_id`
- **Purpose**: Fixture value for Linux CPU topology (`sysfs`-style) indicating CPU 26’s core index within its package.
- **Important symbol/config**: `6` (core ID).
- **Dependencies**: Interpreted alongside sibling topology files for the same CPU (`physical_package_id`, `thread_siblings_list`) and peer CPUs in `linux-test8`.
- **Integration role**: Used by libvirt host CPU data parsing tests to validate how core identity is reconstructed from filesystem snapshots.
- **Risks**: If fixture values drift from expected test topology assumptions, parser/normalization tests may fail or hide regressions.
- **Study notes**: Value suggests CPU 26 is mapped to core 6 (not globally unique without package context).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu26/topology/physical_package_id`
- **Purpose**: Fixture value for CPU socket/package membership of CPU 26.
- **Important symbol/config**: `2` (physical package/socket ID).
- **Dependencies**: Must be consistent with other CPUs in the same test snapshot and with CPU 26’s core/thread files.
- **Integration role**: Lets tests verify package-level grouping logic in libvirt’s host topology ingestion.
- **Risks**: Package numbering is host/fixture-specific; incorrect assumptions about contiguous or zero-based semantics can cause fragile test logic.
- **Study notes**: CPU 26 is expected to belong to package/socket 2 in this captured topology.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu26/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT sibling relationship of CPU 26.
- **Important symbol/config**: `26,30` (CPUs sharing the same physical core).
- **Dependencies**: Should align with `core_id` and related sibling data for CPU 30; consumed with full per-CPU topology tree.
- **Integration role**: Validates parsing of Linux sibling-list format and correct thread/core association in libvirt tests.
- **Risks**: Format parsing edge cases (ranges vs comma lists), and inconsistency between reciprocal sibling files can introduce subtle test gaps.
- **Study notes**: Indicates 2-way SMT for this core: logical CPUs 26 and 30 are thread siblings.

