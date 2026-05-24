# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu10/topology/thread_siblings_list

Source group: `group-031178-fd163521ace3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu10/topology/core_id`

- **Purpose**: Test fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU `10` in the `linux-high-ids` scenario.
- **Important symbol/config**: `4095` (very high core ID).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests that read mock sysfs trees under `tests/virhostcpudata/...`.
- **Integration role**: Helps validate libvirt correctly parses and preserves large numeric topology IDs instead of assuming small ranges.
- **Risks**: Potential overflow/truncation/format assumptions in parser code or test helpers if IDs are treated as bounded low integers.
- **Study notes**: This value should be interpreted alongside sibling/package files for the same CPU to confirm topology coherence.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu10/topology/core_siblings_list`

- **Purpose**: Fixture for CPU package-level sibling mask/list for logical CPU `10`.
- **Important symbol/config**: `8-15` (CPU10 shares package-level siblings with CPUs 8 through 15).
- **Dependencies**: Parsed by topology code handling Linux list syntax (`N-M` ranges).
- **Integration role**: Tests range parsing and mapping of core/package relationships in high-ID datasets.
- **Risks**: Bugs in range parsing or assumptions about contiguous CPU numbering can miscompute sibling sets.
- **Study notes**: Compare with `thread_siblings_list` (`10-11`) to distinguish package/core-level vs SMT-thread-level relationships.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu10/topology/physical_package_id`

- **Purpose**: Fixture for socket/package identifier of logical CPU `10`.
- **Important symbol/config**: `6143` (high physical package ID).
- **Dependencies**: Used by code that groups CPUs by package/socket from sysfs topology.
- **Integration role**: Ensures libvirt topology ingestion handles unusually large package IDs without normalization errors.
- **Risks**: Integer-size assumptions, sorting/grouping bugs, or accidental remapping of sparse/high package IDs.
- **Study notes**: High `physical_package_id` with high `core_id` indicates this dataset is specifically stress-testing ID upper bounds.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu10/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread sibling list for logical CPU `10`.
- **Important symbol/config**: `10-11` (CPU10 is SMT-paired with CPU11).
- **Dependencies**: Parsed by thread-topology logic that reads Linux sibling list/range syntax.
- **Integration role**: Verifies correct detection of hyperthread sibling sets in the same mock topology tree.
- **Risks**: Incorrect parsing may break vCPU pinning/topology reporting behavior derived from host SMT layout.
- **Study notes**: Serves as a fine-grained complement to broader `core_siblings_list` (`8-15`), confirming multi-level topology semantics in tests.

