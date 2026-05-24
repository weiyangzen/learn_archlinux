# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu120/topology/thread_siblings_list

Source group: `group-031008-08e0c012da7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu120/topology/core_id`
- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for logical CPU `120` in libvirt host CPU data tests.
- **Important symbol/config**: `2208` (core identifier as exposed by sysfs).
- **Dependencies**: Consumed with sibling/package topology files under the same `cpu120/topology/` directory.
- **Integration role**: Helps validate libvirt’s parsing/mapping of per-CPU core identity in a deconfigured-CPU scenario.
- **Risks**: `core_id` numbering is platform/kernel-derived and non-portable; tests relying on exact numeric meaning beyond fixture matching can be brittle.
- **Study notes**: High `core_id` suggests large-ID topology space; treat as opaque ID, not a dense index.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu120/topology/core_siblings_list`
- **Purpose**: Fixture for `core_siblings_list` for CPU `120`.
- **Important symbol/config**: `120,128,136` (comma-separated CPU list).
- **Dependencies**: Interpreted alongside `physical_package_id` and `thread_siblings_list`.
- **Integration role**: Used to verify libvirt handles sibling-list parsing and affinity relationships from sysfs-format CPU lists.
- **Risks**: List semantics/format handling (ordering, delimiters, ranges) can cause parser regressions; this fixture uses explicit values, not ranges.
- **Study notes**: In this dataset, sibling scope appears constrained (likely due to deconfigured/offline CPUs), so do not assume full-socket enumeration.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu120/topology/physical_package_id`
- **Purpose**: Fixture for socket/package membership of CPU `120`.
- **Important symbol/config**: `17` (physical package/socket ID).
- **Dependencies**: Must be coherent with sibling lists for topology consistency checks.
- **Integration role**: Supports validation of libvirt’s package-level topology extraction in test snapshots.
- **Risks**: Package IDs are host-specific identifiers; assumptions about contiguous/low numbering may break across environments.
- **Study notes**: Useful anchor value when cross-checking whether sibling sets are expected to share package context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu120/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT/thread sibling mapping of CPU `120`.
- **Important symbol/config**: `120` (singleton list).
- **Dependencies**: Related to `core_id` and `core_siblings_list`; reflects per-core threading visibility.
- **Integration role**: Verifies parser behavior for singleton sibling lists (no visible SMT peer in this snapshot).
- **Risks**: Easy to misinterpret as “no SMT support” vs “SMT sibling absent/offline/deconfigured”; test intent should stay at parsing fidelity.
- **Study notes**: Singleton `thread_siblings_list` is a key edge case for topology logic that expects paired hyperthreads.

