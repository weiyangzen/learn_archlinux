# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu48/topology/thread_siblings_list

Source group: `group-031092-8b1c9f92440c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu48/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU `48` in libvirt host CPU data tests.
- **Important symbol/config**: Value is `168`, representing the kernel-reported core identifier within this topology snapshot.
- **Dependencies**: Consumed by libvirt test code that parses `cpu*/topology/*` files and reconstructs host CPU layout.
- **Integration role**: Helps validate mapping logic from logical CPU IDs to core grouping during `virhostcpudata` test runs.
- **Risks**: `core_id` numbering is platform/kernel-specific and non-contiguous; tests must not assume dense or globally unique numbering beyond package/context rules.
- **Study notes**: Treat as data fixture, not an algorithmic constant. Cross-check with sibling files for consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu48/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package/socket as CPU `48`.
- **Important symbol/config**: `40,48,72` indicates the package sibling set seen by kernel for this CPU.
- **Dependencies**: Parsed alongside package/core/thread fields by topology discovery tests.
- **Integration role**: Verifies libvirt can ingest cpulist syntax and derive socket-level affinity/grouping.
- **Risks**: Misinterpreting this as thread siblings would produce wrong SMT/core topology; cpulist parsing edge cases (ranges vs discrete values) are common failure points.
- **Study notes**: In Linux topology terms, `core_siblings_list` is package-level, broader than per-core thread siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu48/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID of logical CPU `48`.
- **Important symbol/config**: Value `1` identifies this CPU as belonging to physical package 1.
- **Dependencies**: Used with sibling lists and core ID to build full NUMA/socket topology model in tests.
- **Integration role**: Anchors package grouping checks and validates socket-aware host CPU reporting.
- **Risks**: Package IDs are host-specific labels, not guaranteed to start at 0 or be contiguous across all systems.
- **Study notes**: Consistency check: `core_siblings_list` members should share this package ID in the fixture dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu48/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of CPU `48` at core level.
- **Important symbol/config**: Value `48` (self-only) implies no sibling thread is online/visible for this core in this dataset.
- **Dependencies**: Parsed by libvirt thread-topology logic and compared against core/package data.
- **Integration role**: Tests behavior for effectively single-thread-visible cores even when package sibling sets include multiple CPUs.
- **Risks**: Could reflect SMT disabled, offlined sibling, or topology asymmetry in fixture; code must handle singleton sibling lists correctly.
- **Study notes**: Important contrast: package siblings (`40,48,72`) vs thread siblings (`48`) exercises multi-level topology distinction.

