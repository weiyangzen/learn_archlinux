# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu2/topology/thread_siblings_list

Source group: `group-031967-33b9163e0f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu2/topology/core_id`

- **Purpose**: Fixture value representing Linux sysfs `core_id` for logical CPU `cpu2` in `virhostcpudata` test input set `linux-test6`.
- **Important symbol/config**: Value is `9` (core identifier within a package/socket namespace).
- **Dependencies**: Interpreted together with sibling/topology files in the same `cpu2/topology/` directory (especially `physical_package_id` and `thread_siblings_list`).
- **Integration role**: Used by libvirt host CPU data parsing tests to validate topology reconstruction from sysfs-like inputs.
- **Risks**: `core_id` numbering is platform/kernel dependent and not guaranteed to be contiguous or aligned with logical CPU index; tests that assume simple mapping could regress.
- **Study notes**: Treat `core_id` as an identifier key, not as ordinal position.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package membership of logical CPU `cpu2`.
- **Important symbol/config**: Value is `0` (CPU belongs to physical package/socket 0).
- **Dependencies**: Must be consistent with other CPUs in the same test dataset and combined with `core_id`/siblings to derive full topology.
- **Integration role**: Supports libvirt test validation for multi-core/package topology grouping logic.
- **Risks**: If other fixture files encode different package assumptions, topology assertions may fail in ways that look like parser bugs.
- **Study notes**: `physical_package_id` defines socket grouping; core/thread relationships are separate dimensions.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Fixture value emulating Linux sysfs SMT sibling list for logical CPU `cpu2`.
- **Important symbol/config**: Value `2,6` indicates CPUs 2 and 6 are thread siblings (same physical core from scheduler perspective).
- **Dependencies**: Should align with sibling lists for `cpu6` and with `core_id` expectations across the dataset.
- **Integration role**: Critical input for libvirt tests that verify SMT/thread-topology detection and vCPU placement-related host modeling.
- **Risks**: Inconsistent reciprocal sibling encoding across fixture CPUs can cause subtle topology mismatches; parsers must correctly handle list format.
- **Study notes**: This is a list-form topology signal (not a bitmask file), useful for checking parser handling of comma-separated CPU sets.

