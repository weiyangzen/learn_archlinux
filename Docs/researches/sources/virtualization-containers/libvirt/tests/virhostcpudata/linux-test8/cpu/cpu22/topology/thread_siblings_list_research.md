# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu22/topology/thread_siblings_list

Source group: `group-032059-fd708620869a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu22/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology in libvirt test data; models `cpu22`’s core index as seen in sysfs.
- **Important symbols/configuration**: Value is `5`, meaning logical CPU 22 is assigned to core ID 5 (within its package/NUMA topology model).
- **Dependencies**: Consumed with sibling topology files in the same CPU directory (`physical_package_id`, `thread_siblings_list`, and usually related `core_siblings*` fixtures) by virhost CPU parsing tests.
- **Integration role**: Helps validate that libvirt reconstructs host topology consistently from sysfs-like inputs, especially core/thread grouping.
- **Risks**: If this value drifts from sibling/package fixtures, tests may encode an impossible topology or fail for the wrong reason.
- **Study notes**: In Linux, `core_id` is not globally unique across sockets; interpret it together with `physical_package_id`.

---

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu22/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of logical CPU 22.
- **Important symbols/configuration**: Value is `2`, indicating CPU 22 belongs to physical package (socket) 2.
- **Dependencies**: Must align with `core_id` and `thread_siblings_list` for this CPU and peer CPUs in package 2.
- **Integration role**: Enables test coverage for multi-socket topology parsing and package-aware CPU accounting/pinning behavior.
- **Risks**: Wrong package IDs can silently skew expected topology shape (e.g., socket counts) and invalidate higher-level scheduler/pinning assumptions.
- **Study notes**: Package IDs are kernel-reported identifiers; tests should treat them as labels, not guaranteed contiguous numbering unless fixture set enforces it.

---

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu22/topology/thread_siblings_list`

- **Purpose**: Fixture representing SMT/hyperthread sibling relationship for logical CPU 22.
- **Important symbols/configuration**: Value `18,22` means CPUs 18 and 22 are threads of the same physical core.
- **Dependencies**: Should be consistent with `core_id=5` and package ID (`2`) for both sibling CPUs’ directories.
- **Integration role**: Critical for validating libvirt’s detection of thread pairs and CPU topology used by affinity and vCPU placement logic.
- **Risks**: Asymmetric or mismatched sibling lists across CPUs can create non-bijective thread mappings and brittle test expectations.
- **Study notes**: `thread_siblings_list` is often easier to reason about than bitmask forms; verify reciprocal mapping (`cpu18` should list `18,22` as well) when auditing fixture integrity.

