# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu18/topology/thread_siblings_list

Source group: `group-032049-8d13451e4557`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu18/topology/core_id`

- **Purpose**: Test fixture value for CPU topology, representing the logical CPU’s core index within a package/NUMA layout snapshot.
- **Important symbol/config**: Value is `4` (CPU18 belongs to core ID 4).
- **Dependencies**: Consumed with sibling files under the same CPU directory (`physical_package_id`, `thread_siblings_list`, etc.) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt correctly reconstructs host topology from sysfs-style per-CPU metadata in `virhostcpudata` test datasets.
- **Risks**: If this value is changed without matching related topology files, tests may fail or, worse, validate inconsistent topology assumptions.
- **Study notes**: Interpret as a single scalar field; meaning depends on coordinated values across the full `cpu18/topology/` set.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu18/topology/physical_package_id`

- **Purpose**: Encodes which physical socket/package the logical CPU is assigned to in the test snapshot.
- **Important symbol/config**: Value is `2` (CPU18 is in package/socket 2).
- **Dependencies**: Must align with core/thread topology files and any higher-level expected topology output in corresponding test expectations.
- **Integration role**: Used by topology-detection logic tests to verify correct socket grouping behavior.
- **Risks**: Socket ID mismatches can produce incorrect package counts/grouping during parsing and can mask regressions if fixture consistency is broken.
- **Study notes**: Package IDs are fixture-local identifiers; compare against other CPUs in `linux-test8` to understand full socket layout.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu18/topology/thread_siblings_list`

- **Purpose**: Provides SMT sibling relationship for CPU18 in list format.
- **Important symbol/config**: Value is `18,22` (CPU18 and CPU22 are sibling threads on the same core).
- **Dependencies**: Should be consistent with `core_id` and reciprocal sibling data under `cpu22/topology/thread_siblings_list`.
- **Integration role**: Validates libvirt parsing of hyperthread sibling sets from Linux sysfs-style topology files.
- **Risks**: Non-reciprocal or inconsistent sibling lists can cause ambiguous topology reconstruction and brittle tests.
- **Study notes**: This is a compact range/list syntax used by Linux topology interfaces; parser behavior should be checked for both comma lists and hyphen ranges in other fixtures.

