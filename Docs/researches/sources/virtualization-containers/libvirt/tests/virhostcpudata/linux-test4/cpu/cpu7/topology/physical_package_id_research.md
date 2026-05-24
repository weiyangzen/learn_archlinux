# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu7/topology/physical_package_id

Source group: `group-031946-32a655a18c32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu7/topology/core_id`

- **Purpose**: Test-fixture data point representing Linux sysfs CPU topology for logical CPU `cpu7`; value `24` is the core identifier exposed by the kernel for that CPU.
- **Important symbol/config**: Raw scalar `24` (no key/value wrapper). In this fixture format, filename conveys the field name (`core_id`), file content is the value.
- **Dependencies**: Interpreted together with sibling topology files (`physical_package_id`, likely `thread_siblings*`, `core_siblings*`, etc.) under the same `cpu7` tree.
- **Integration role**: Part of libvirt `virhostcpudata` test input set (`linux-test4`) used to validate host CPU topology parsing and normalization logic.
- **Risks**: If `core_id` is inconsistent with sibling topology masks/IDs, tests may fail or validate incorrect parser assumptions. Large/non-sequential IDs can expose assumptions that IDs are dense.
- **Study notes**: Treat `core_id` as kernel-provided identifier, not guaranteed to be contiguous or equal to logical CPU index.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu7/topology/physical_package_id`

- **Purpose**: Test-fixture field for socket/package mapping of logical CPU `cpu7`; value `0` indicates package/socket 0.
- **Important symbol/config**: Raw scalar `0` in file `physical_package_id`.
- **Dependencies**: Must align with other CPUs in the same fixture to represent a coherent multi-CPU package layout; consumed with per-CPU topology metadata.
- **Integration role**: Supports libvirt tests that verify package/socket detection when building host CPU topology models from Linux-style data.
- **Risks**: Incorrect package IDs can silently skew NUMA/socket grouping expectations and produce misleading pass/fail behavior in topology tests.
- **Study notes**: Package ID is a grouping key only; it should be interpreted relative to the full fixture, not as standalone hardware truth.

