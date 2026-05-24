# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu7/topology/physical_package_id

Source group: `group-031905-a71fc1e94a6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu7/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology (`core_id`) for logical CPU `cpu7` in libvirt host CPU data tests.
- **Important symbols/config**: File content is `1`, representing core index/ID within a package (as exposed by Linux sysfs topology files).
- **Dependencies**: Consumed by libvirt test code that reads mocked `cpu/*/topology/*` files under this fixture tree.
- **Integration role**: Helps validate topology parsing and mapping logic (thread/core/socket relationships) using deterministic fixture data.
- **Risks**: On its own, value semantics are ambiguous without sibling topology files (`thread_siblings`, `core_siblings`, other CPUs). Misaligned fixture values across CPUs can produce misleading test expectations.
- **Study notes**: Treat as a scalar input node in a larger synthetic sysfs snapshot; verify consistency against `physical_package_id` and adjacent CPU entries when analyzing failures.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu7/topology/physical_package_id`

- **Purpose**: Test fixture value for socket/package placement of logical CPU `cpu7`.
- **Important symbols/config**: File content is `1`, indicating package/socket ID `1` in this mocked topology.
- **Dependencies**: Read by the same topology-discovery test path that consumes `core_id` and other CPU topology attributes.
- **Integration role**: Provides package-level grouping data used to reconstruct NUMA/socket-aware CPU topology in libvirt tests.
- **Risks**: If package IDs across fixture CPUs are inconsistent with expected test topology, parser behavior may appear broken when fixture is the root issue.
- **Study notes**: Correlate with all `cpu*/topology/physical_package_id` files in `linux-test3` before drawing conclusions about socket-detection logic.

