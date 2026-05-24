# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu9/topology/thread_siblings_list

Source group: `group-032155-b3b29ae6d00e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu9/topology/core_id`
- **Purpose**: Test fixture value for CPU topology, representing `cpu9`’s core index within its package.
- **Important symbol/config**: Literal value `2`.
- **Dependencies**: Consumed by libvirt host CPU discovery/parsing logic in tests that read sysfs-like topology files.
- **Integration role**: Helps reconstruct `(package, core, thread)` relationships for `linux-test8` expected topology.
- **Risks**: `core_id` meaning is only unique within a socket/package; misuse as globally unique can cause grouping bugs.
- **Study notes**: Verify consistency with sibling CPUs (especially `cpu13`, since `thread_siblings_list` links them).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu9/topology/physical_package_id`
- **Purpose**: Fixture for socket/package placement of `cpu9`.
- **Important symbol/config**: Literal value `1` (package/socket ID).
- **Dependencies**: Topology merge logic combining package ID with core/thread data.
- **Integration role**: Ensures tests validate multi-package awareness and correct socket-level grouping.
- **Risks**: Off-by-one or assumptions about contiguous package IDs can break topology interpretation.
- **Study notes**: Cross-check that all CPUs in this sibling/core group share package `1`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu9/topology/thread_siblings_list`
- **Purpose**: Fixture listing SMT siblings for `cpu9`.
- **Important symbol/config**: String `9,13` (CPU IDs sharing the same physical core).
- **Dependencies**: Parser that handles Linux sibling-list format (comma/range syntax).
- **Integration role**: Validates hyperthread/SMT detection and pairing logic in host CPU topology processing.
- **Risks**: Parser fragility if code only supports simple comma lists and not ranges (e.g., `0-3,8` in other fixtures).
- **Study notes**: Confirm reciprocal relationship in `cpu13/topology/thread_siblings_list` and matching `core_id`/`physical_package_id`.

