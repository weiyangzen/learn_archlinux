# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu24/topology/thread_siblings_list

Source group: `group-031517-99c7c9df0bd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu24/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology parsing tests (`virhostcpudata`) for logical CPU 24.
- **Important symbol/config**: `96` (core ID as exported by sysfs).
- **Dependencies**: Consumed together with sibling/package topology files under the same `cpu24/topology/` directory.
- **Integration role**: Helps validate that libvirt correctly reads non-trivial core numbering (core IDs are not required to be small or contiguous).
- **Risks**: Test logic that assumes dense/low core IDs could mis-handle this case.
- **Study notes**: Compare with `core_siblings_list` and `thread_siblings_list` to distinguish core identity vs sharing groups.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu24/topology/core_siblings_list`

- **Purpose**: Defines CPUs in the same physical package scope for CPU 24 in this test dataset.
- **Important symbol/config**: `0,8,16,24,32`.
- **Dependencies**: Interpreted with `physical_package_id` and per-CPU topology files for sibling CPUs.
- **Integration role**: Exercises parser behavior for sibling lists in list format (not bitmask), including sparse stepping.
- **Risks**: Incorrect parsing of comma-separated CPU lists or assumptions about sequential IDs can break host topology modeling.
- **Study notes**: In Linux topology, this usually maps to package-level sibling set; verify how libvirt names/uses it internally.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu24/topology/physical_package_id`

- **Purpose**: Declares socket/package association for logical CPU 24.
- **Important symbol/config**: `0` (package/socket ID).
- **Dependencies**: Must align with other CPUs in the same fixture to form coherent multi-CPU package topology.
- **Integration role**: Used by libvirt host CPU discovery tests to group CPUs by physical package.
- **Risks**: If package grouping is misread, NUMA/scheduling or topology reporting decisions may be wrong.
- **Study notes**: Cross-check with sibling list entries expected to share package `0`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu24/topology/thread_siblings_list`

- **Purpose**: SMT/thread sibling definition for CPU 24 in this synthetic/recorded host data.
- **Important symbol/config**: `24` (only itself listed).
- **Dependencies**: Should be interpreted alongside `core_id` and `core_siblings_list`.
- **Integration role**: Validates libvirt handling of CPUs with no additional SMT sibling (or effectively SMT-disabled view).
- **Risks**: Code assuming at least 2 thread siblings per core may fail; parser must support singleton lists.
- **Study notes**: This is a useful edge case contrasting broad core/package sibling sets with a singleton thread set.

