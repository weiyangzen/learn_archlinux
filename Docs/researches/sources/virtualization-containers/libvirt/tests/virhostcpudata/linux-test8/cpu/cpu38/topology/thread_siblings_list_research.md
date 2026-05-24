# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu38/topology/thread_siblings_list

Source group: `group-032093-613aa0bd94f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu38/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology attribute `core_id` for logical CPU `cpu38`.
- **Important symbol/config**: Value is `1`, meaning this logical CPU is mapped to core ID 1 (within its package/node context).
- **Dependencies**: Consumed with sibling topology files (`thread_siblings_list`, `physical_package_id`, and likely other per-CPU topology entries) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt correctly groups logical CPUs into cores when reconstructing host topology from sysfs-like data.
- **Risks**: On its own, ambiguous globally; correctness depends on consistency with package/socket and sibling files. Any mismatch across fixture files can cause misleading test behavior.
- **Study notes**: Cross-check with other `cpu*/topology/core_id` entries to confirm expected SMT/core grouping patterns in `linux-test8`.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu38/topology/physical_package_id`

- **Purpose**: Fixture for CPU socket/package assignment of `cpu38`.
- **Important symbol/config**: Value is `2`, indicating logical CPU 38 belongs to physical package/socket ID 2.
- **Dependencies**: Interpreted alongside core/thread topology files and global CPU fixture layout.
- **Integration role**: Ensures parser/test logic can place CPU 38 under the correct package when building hierarchical topology (package → core → thread).
- **Risks**: Package numbering semantics are platform/kernel dependent; fixture validity relies on internal consistency, not universal numbering assumptions.
- **Study notes**: Verify other CPUs sharing package `2` to understand socket-level distribution in this test dataset.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu38/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT thread siblings for logical CPU `38`.
- **Important symbol/config**: Value `34,38` indicates CPUs 34 and 38 are sibling threads of the same physical core.
- **Dependencies**: Should align with reciprocal sibling list in `cpu34` and with matching `core_id`/`physical_package_id` values.
- **Integration role**: Critical for testing thread-pair detection and CPU affinity/topology reasoning in libvirt host CPU data handling.
- **Risks**: If sibling relation is non-reciprocal or inconsistent with core/package IDs, topology reconstruction may still parse but represent an invalid host model.
- **Study notes**: Confirm reciprocity (`cpu34` should list `34,38`) and check whether this fixture models 2-way SMT across the dataset.

