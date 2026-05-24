# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu155/topology/thread_siblings_list

Source group: `group-031686-e377baaaff7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu155/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`) used by libvirt host CPU data tests.
- **Important symbol/config**: `core_id = 2288` for logical CPU `cpu155`.
- **Dependencies**: Interpreted together with sibling/package topology files in the same `cpu155/topology/` directory.
- **Integration role**: Helps tests verify parsing/normalization of high core IDs in collected host topology data.
- **Risks**: If this value is changed without aligned sibling/package fixtures, expected topology relationships may break.
- **Study notes**: Value is unusually large, useful for catching assumptions that core IDs are small or contiguous.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu155/topology/core_siblings_list`

- **Purpose**: Fixture for socket/package-level sibling mask list for `cpu155`.
- **Important symbol/config**: `core_siblings_list = 128,136,152-159`.
- **Dependencies**: Must be coherent with `physical_package_id` and per-thread sibling data in this CPU fixture set.
- **Integration role**: Exercises parser behavior for mixed list syntax (single IDs + ranges) in Linux topology strings.
- **Risks**: Formatting-sensitive; malformed commas/ranges can cause parse failures or incorrect affinity grouping.
- **Study notes**: Non-contiguous entries imply selected CPUs in same package, not a simple dense range.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu155/topology/physical_package_id`

- **Purpose**: Fixture for package/socket identity of logical CPU `155`.
- **Important symbol/config**: `physical_package_id = 17`.
- **Dependencies**: Cross-check point for `core_siblings_list` and other CPUs that should share package `17`.
- **Integration role**: Used in host topology reconstruction and package grouping assertions in tests.
- **Risks**: Inconsistency with sibling lists can create false negatives/positives in topology validation.
- **Study notes**: High package index suggests dataset models a large multi-socket or partitioned environment.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu155/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings associated with logical CPU `155`.
- **Important symbol/config**: `thread_siblings_list = 152-159`.
- **Dependencies**: Should align with `core_id` semantics and be a subset compatible with `core_siblings_list`.
- **Integration role**: Validates thread-level topology parsing (range handling and sibling set construction).
- **Risks**: If thread sibling set diverges from intended core/package relationships, test expectations may drift silently.
- **Study notes**: Contains an 8-CPU contiguous range; likely chosen to stress subcore/SMT grouping logic.

