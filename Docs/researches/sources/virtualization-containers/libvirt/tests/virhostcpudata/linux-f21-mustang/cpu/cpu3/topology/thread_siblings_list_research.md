# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu3/topology/thread_siblings_list

Source group: `group-031163-c34b26e1e718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu3/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs CPU topology: core ID of logical CPU `cpu3`.
- **Key configuration/symbol:** `1` (core identifier within a package).
- **Dependencies:** Consumed by libvirt host-CPU-data test code that reads `cpu*/topology/*` files and reconstructs topology.
- **Integration role:** Helps validate mapping of logical CPU to core in the `linux-f21-mustang` test dataset.
- **Risks:** If mismatched with `thread_siblings_list` or neighboring CPU fixtures, topology inference tests may fail or mask parser bugs.
- **Study notes:** Interpret as an integer, not a range/list; compare with other `cpuN/topology/core_id` files for uniqueness rules per package.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu3/topology/core_siblings_list`
- **Purpose:** Fixture for CPUs that share the same physical package as `cpu3`.
- **Key configuration/symbol:** `2-3` (CPU list format used by Linux cpulist parser).
- **Dependencies:** Requires cpulist parsing logic (range expansion) in test/production topology readers.
- **Integration role:** Encodes package-level sibling set; should align with `physical_package_id`.
- **Risks:** Parser edge cases around ranges (`2-3`) can break package-sibling reconstruction; inconsistency with other CPUs in the same package causes ambiguous topology.
- **Study notes:** Distinct from thread siblings; this is package scope, not same-core scope.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu3/topology/physical_package_id`
- **Purpose:** Fixture for socket/package ID of `cpu3`.
- **Key configuration/symbol:** `1` (physical package index).
- **Dependencies:** Combined with `core_siblings_list` and per-CPU package IDs across the dataset.
- **Integration role:** Drives socket-level grouping in host CPU topology detection tests.
- **Risks:** If package IDs conflict with sibling lists, tests may pass only partially depending on validation strictness.
- **Study notes:** Treat as numeric ID local to host topology snapshot, not globally meaningful outside fixture context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu3/topology/thread_siblings_list`
- **Purpose:** Fixture for logical CPUs sharing the same core/thread group as `cpu3`.
- **Key configuration/symbol:** `3` (singleton cpulist).
- **Dependencies:** Uses same cpulist parsing path as other sibling-list fields.
- **Integration role:** Indicates per-core SMT/thread relationship for this CPU in the test data.
- **Risks:** Singleton list may be misread by code expecting multi-CPU SMT pairs; mismatch with `core_id` semantics can reveal/trigger parser assumptions.
- **Study notes:** This value suggests no additional sibling thread is exposed for `cpu3` in this fixture snapshot.

