# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu3/topology/thread_siblings_list

Source group: `group-031192-5801a9470b18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu3/topology/core_id`

- **Purpose**: Provides the per-CPU `core_id` sysfs value for test CPU `cpu3` in the `linux-high-ids` fixture.
- **Important symbol/config**: Value is `4095` (very high core ID).
- **Dependencies**: Consumed with other topology files under the same `cpu3/topology` directory; interpreted by libvirt host CPU data parsing logic that emulates Linux sysfs reads.
- **Integration role**: Validates that libvirt test code handles large numeric topology identifiers without truncation/overflow or assumptions about “small” IDs.
- **Risks**: Any parser using narrow integer types, implicit signed conversions, or assumptions about contiguous/small IDs could mis-handle this value.
- **Study notes**: Compare with `thread_siblings_list` (`2-3`) and `physical_package_id` (`2047`) to see that logical CPU indices and topology IDs are intentionally decoupled.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu3/topology/core_siblings_list`

- **Purpose**: Encodes the socket/package sibling CPU mask in Linux list format for `cpu3`.
- **Important symbol/config**: Value is `0-3` (CPUs 0 through 3 share package-level affinity).
- **Dependencies**: Depends on Linux cpulist syntax parsing (`N-M` ranges); cross-checked with `physical_package_id`.
- **Integration role**: Exercises sibling-list parsing and topology grouping logic in test paths handling host CPU/package relationships.
- **Risks**: Range parsing bugs (off-by-one, delimiter handling) can produce incorrect sibling sets and wrong NUMA/socket topology derivation.
- **Study notes**: This indicates full package sharing among 4 logical CPUs in fixture scope, despite high package/core IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu3/topology/physical_package_id`

- **Purpose**: Supplies package/socket identifier for `cpu3` in the high-ID topology fixture.
- **Important symbol/config**: Value is `2047` (high package ID).
- **Dependencies**: Interpreted alongside `core_siblings_list`; parser must accept large integer IDs from sysfs.
- **Integration role**: Confirms libvirt can map CPUs to packages when package IDs are sparse/high rather than low dense indices.
- **Risks**: Code that uses package ID directly as array index without normalization/bounds strategy may fail or allocate excessively.
- **Study notes**: High package ID plus `core_siblings_list=0-3` is a strong test for distinguishing identifier value from sibling membership semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu3/topology/thread_siblings_list`

- **Purpose**: Represents SMT/thread sibling relationship for `cpu3`.
- **Important symbol/config**: Value is `2-3` (CPU3 is hyperthread-paired with CPU2).
- **Dependencies**: Uses Linux cpulist syntax; interpreted with `core_id` to form core/thread topology.
- **Integration role**: Validates thread-sibling parsing and core assembly under high-ID metadata conditions.
- **Risks**: Incorrect cpulist parsing or conflating thread siblings with core/package siblings can break vCPU pinning/topology reporting.
- **Study notes**: Useful for checking that sibling sets remain small/local even when identifier fields (`core_id`, `physical_package_id`) are very large.

