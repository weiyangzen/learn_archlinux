# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu2/topology/thread_siblings_list

Source group: `group-031190-2acf7a382093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu2/topology/core_id`
- **Purpose**: Test fixture value for Linux CPU topology parsing (`sysfs`-style `core_id`) in a high-ID scenario.
- **Important value**: `4095` (very large core ID).
- **Dependencies**: Consumed with sibling topology files in the same `cpu2/topology/` directory.
- **Integration role**: Helps libvirt tests verify handling of non-small/non-sequential core IDs without truncation or assumptions.
- **Risks**: Code that assumes low-bit or compact IDs may overflow, mis-sort, or collapse topology.
- **Study notes**: Validate parser behavior for numeric width, signed/unsigned handling, and mapping logic keyed by `core_id`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu2/topology/core_siblings_list`
- **Purpose**: Fixture for package-level sibling mask/list (`core_siblings_list`) for CPU2.
- **Important value**: `0-3` (CPU2 shares package/core-sibling domain with CPUs 0–3).
- **Dependencies**: Interpreted alongside `physical_package_id` and per-CPU sibling/thread lists.
- **Integration role**: Exercises list-range parsing and topology grouping in host CPU discovery tests.
- **Risks**: Off-by-one or range parser bugs (`a-b` expansion) can break NUMA/socket/core placement logic.
- **Study notes**: Ensure normalized expansion to `{0,1,2,3}` and consistency checks against package ID.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu2/topology/physical_package_id`
- **Purpose**: Fixture value representing socket/package ID for CPU2.
- **Important value**: `2047` (high package ID).
- **Dependencies**: Must align logically with `core_siblings_list` membership.
- **Integration role**: Verifies libvirt can ingest large `physical_package_id` values in synthetic host data.
- **Risks**: Assumptions that package IDs are dense/small may cause incorrect socket indexing or memory sizing errors.
- **Study notes**: Check whether internal structures index by ID directly vs remapped compact indices.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu2/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT thread sibling relation of CPU2.
- **Important value**: `2-3` (CPU2 is SMT-paired within CPUs 2 and 3).
- **Dependencies**: Should be coherent with `core_id` semantics and broader CPU topology fixture.
- **Integration role**: Tests parser handling of thread sibling ranges and hyperthread grouping under high-ID metadata.
- **Risks**: Misinterpreting thread sibling sets can break vCPU pinning heuristics and topology exposure.
- **Study notes**: Confirm parser keeps this local sibling relation separate from broader `core_siblings_list` scope.

