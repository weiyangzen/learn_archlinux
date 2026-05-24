# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu0/topology/thread_siblings_list

Source group: `group-031248-2dc898f61619`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu0/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for `cpu0` in a libvirt host CPU data test corpus.
- **Important symbols/configuration**: Value is `32`, indicating the logical core identifier as exposed by sysfs for this CPU entry.
- **Dependencies**: Relies on Linux sysfs topology conventions (`/sys/devices/system/cpu/cpu*/topology/core_id`) and libvirt test parsers consuming this fixture.
- **Integration role**: Used with sibling/package files to validate libvirt’s host-topology interpretation, especially non-trivial numbering/subcore layouts.
- **Risks**: Core IDs are not guaranteed contiguous or zero-based; incorrect assumptions in code/tests can cause false failures.
- **Study notes**: Treat `core_id` as an opaque topology label scoped by package, not as a CPU index.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu0/topology/core_siblings_list`

- **Purpose**: Encodes cpulist of CPUs sharing the same physical package (socket-level sibling mask) for `cpu0`.
- **Important symbols/configuration**: `0,8,16,24,32` indicates five logical CPUs grouped as core siblings in this synthetic/recorded topology.
- **Dependencies**: Linux cpulist format parsing and libvirt test logic that maps sibling masks into socket/core hierarchy.
- **Integration role**: Cross-check point against `physical_package_id` and per-CPU topology files; helps verify handling of sparse/non-sequential CPU IDs.
- **Risks**: Parsers that only expect ranges (`0-4`) or dense lists can break; mask/list normalization bugs are common.
- **Study notes**: Compare with `thread_siblings_list` to distinguish package-level siblings vs SMT-thread siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Fixture for socket/package assignment of `cpu0`.
- **Important symbols/configuration**: Value `0` places this CPU in package/socket 0.
- **Dependencies**: Linux sysfs topology field semantics and libvirt code that groups CPUs by package.
- **Integration role**: Anchor for validating package grouping consistency with `core_siblings_list`.
- **Risks**: Assuming single-socket behavior from one sample CPU can mislead; full dataset context is required for topology-wide conclusions.
- **Study notes**: Use alongside other CPUs’ `physical_package_id` values when reconstructing full host topology.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu0/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of `cpu0` at core level.
- **Important symbols/configuration**: Value `0` means only itself is listed as thread sibling (effectively no SMT sibling visible for this CPU entry).
- **Dependencies**: Linux cpulist semantics for `thread_siblings_list` and libvirt parser behavior for SMT detection.
- **Integration role**: Critical for tests around SMT/subcore interpretation; contrasts with broader `core_siblings_list`.
- **Risks**: Code that assumes SMT always yields multi-entry thread sibling lists may mis-detect topology.
- **Study notes**: Single-entry thread sibling lists should be handled as valid, not exceptional.

