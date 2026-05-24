# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu6/topology/thread_siblings_list

Source group: `group-031169-9c160ae8e7d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu6/topology/core_id`
- **Purpose**: Fixture value for CPU6’s per-core identifier in libvirt host CPU topology tests.
- **Important symbol/config**: Value is `0` (core index within its physical package).
- **Dependencies**: Consumed by test logic that emulates/parses Linux sysfs topology (`cpu*/topology/core_id`).
- **Integration role**: Helps map logical CPU6 to a core object when reconstructing host topology.
- **Risks**: If code assumes globally unique `core_id`, topology can be mis-grouped (Linux `core_id` is typically package-local).
- **Study notes**: Cross-check with `physical_package_id` to scope `core_id` correctly.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu6/topology/core_siblings_list`
- **Purpose**: Declares CPUs in the same physical package/socket as CPU6.
- **Important symbol/config**: Value `6-7` (range syntax).
- **Dependencies**: Requires parser support for Linux CPU list/range format.
- **Integration role**: Used to derive socket-level sibling relationships and package boundaries in the test dataset.
- **Risks**: Range parsing bugs (`6-7` expansion) can break package topology reconstruction.
- **Study notes**: Validate consistency with `physical_package_id=3` and corresponding CPU7 fixture data.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu6/topology/physical_package_id`
- **Purpose**: Records CPU6’s socket/package ID.
- **Important symbol/config**: Value `3`.
- **Dependencies**: Paired with sibling/core fields to build full CPU hierarchy.
- **Integration role**: Primary key for grouping logical CPUs into physical packages in host capability detection tests.
- **Risks**: Off-by-one or mistaken assumption of contiguous package IDs may affect placement logic.
- **Study notes**: Confirm all CPUs listed in `core_siblings_list` share package `3`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu6/topology/thread_siblings_list`
- **Purpose**: Identifies logical CPUs that are SMT/hyperthread siblings of CPU6.
- **Important symbol/config**: Value `6` (self-only list).
- **Dependencies**: Parsed with same CPU list parser as sibling lists.
- **Integration role**: Indicates core-level threading topology for scheduler/pinning-related capability tests.
- **Risks**: Test code that assumes SMT pairs may fail/misinterpret self-only lists.
- **Study notes**: Self-only suggests no SMT sibling visible for CPU6 in this fixture; compare with other CPUs to verify expected platform threading model.

