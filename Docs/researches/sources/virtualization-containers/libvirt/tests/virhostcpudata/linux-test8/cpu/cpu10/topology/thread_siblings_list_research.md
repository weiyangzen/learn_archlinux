# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu10/topology/thread_siblings_list

Source group: `group-032033-d8358c9538df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu10/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology (`sysfs`-style) giving the core index for logical CPU `10`.
- **Important symbol/config**: Value is `2` (core ID within its package/socket namespace).
- **Dependencies**: Interpreted together with sibling topology files in the same fixture tree (especially `physical_package_id` and `thread_siblings_list`).
- **Integration role**: Used by libvirt host CPU data tests to reconstruct/validate per-CPU topology parsing behavior.
- **Risks**: If this value is inconsistent with sibling/package data, topology-derived assertions may fail or mask parser bugs.
- **Study notes**: In Linux topology data, `core_id` is not globally unique; it is typically meaningful within a physical package.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu10/topology/physical_package_id`

- **Purpose**: Fixture value indicating which physical CPU package/socket logical CPU `10` belongs to.
- **Important symbol/config**: Value is `2` (socket/package ID).
- **Dependencies**: Must align with other CPUs under `linux-test8` and with `core_id`/siblings relationships.
- **Integration role**: Feeds libvirt test logic that groups logical CPUs by package/socket.
- **Risks**: Wrong package ID can distort NUMA/socket topology interpretation in tests.
- **Study notes**: Package IDs are platform-provided identifiers and may be sparse/non-zero-based in real systems; tests should not assume contiguity unless intended.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu10/topology/thread_siblings_list`

- **Purpose**: Fixture list of logical CPUs sharing the same core as CPU `10` (SMT siblings).
- **Important symbol/config**: Value is `10,14`, implying CPU `10` is sibling-paired with CPU `14`.
- **Dependencies**: Should be consistent with corresponding sibling files for CPU `14` and compatible with `core_id=2`, `physical_package_id=2`.
- **Integration role**: Supports validation of libvirt parsing for SMT/thread topology and core sibling masks/lists.
- **Risks**: Asymmetry (e.g., CPU10 lists 14 but CPU14 does not list 10) or mismatch with core/package IDs can create flaky or misleading topology tests.
- **Study notes**: `thread_siblings_list` is a list-format view; related kernel topology interfaces also expose bitmask forms that parsers may cross-check.

