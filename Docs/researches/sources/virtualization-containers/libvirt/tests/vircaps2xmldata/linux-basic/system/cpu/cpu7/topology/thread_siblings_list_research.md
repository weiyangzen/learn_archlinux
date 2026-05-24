# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu7/topology/thread_siblings_list

Source group: `group-029853-0dbec22c1f6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu7/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, giving `cpu7`’s core identifier.
- **Important symbol/config**: Value is `7` (core ID within its package/node context, not a global CPU count).
- **Dependencies**: Consumed by libvirt `vircaps2xml` test input parser that reads `/sys/devices/system/cpu/cpu*/topology/*`.
- **Integration role**: Helps validate that capability-to-XML conversion preserves per-CPU core mapping semantics.
- **Risks**: Core IDs are platform-dependent and may be non-contiguous; test assumptions must avoid treating this as ordinal index.
- **Study notes**: Compare with `physical_package_id` and sibling lists to infer socket/core/thread layout consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu7/topology/core_siblings_list`

- **Purpose**: Declares CPUs that share the same physical package (socket) as `cpu7`.
- **Important symbol/config**: Value `4-7` indicates package-level sibling mask/list.
- **Dependencies**: Interpreted alongside `physical_package_id` and other CPUs’ topology files in the same fixture tree.
- **Integration role**: Drives test coverage for socket grouping in generated capability XML (NUMA/socket topology correctness).
- **Risks**: Range format parsing (`4-7`) must be handled correctly; malformed assumptions can break on mixed list/range forms.
- **Study notes**: This implies a 4-CPU socket segment here; verify other CPU directories mirror the same package membership.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu7/topology/physical_package_id`

- **Purpose**: Provides socket/package ID for `cpu7`.
- **Important symbol/config**: Value `1` means `cpu7` belongs to physical package/socket 1.
- **Dependencies**: Correlates with `core_siblings_list` and neighboring `cpu*` package IDs in fixture data.
- **Integration role**: Used to test libvirt host CPU topology modeling across multiple sockets.
- **Risks**: Package IDs are not guaranteed to start at 0 or be contiguous across all systems; tests should rely on equality/grouping, not ordering assumptions.
- **Study notes**: Together with `core_siblings_list=4-7`, this likely models socket 1 containing logical CPUs 4–7.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu7/topology/thread_siblings_list`

- **Purpose**: Lists logical CPUs that are SMT siblings of `cpu7` on the same core.
- **Important symbol/config**: Value `7` only, indicating no additional hyperthread sibling is present in this fixture view.
- **Dependencies**: Read by topology parsing logic that distinguishes SMT threads vs cores/sockets.
- **Integration role**: Validates non-SMT or single-thread-per-core behavior in capability XML generation.
- **Risks**: Could be misread as missing data vs intentional single-entry thread set; parser/test must handle singleton lists.
- **Study notes**: Cross-check with other CPUs’ `thread_siblings_list` to confirm whether fixture models SMT disabled or asymmetric topology.

