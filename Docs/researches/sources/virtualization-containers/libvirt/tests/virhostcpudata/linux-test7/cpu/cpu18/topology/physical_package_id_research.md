# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu18/topology/physical_package_id

Source group: `group-031999-df5f87a6c873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu18/topology/core_id`

- **Purpose**: Provides the Linux sysfs-style `core_id` value for logical CPU `cpu18` in the `linux-test7` host CPU test fixture.
- **Important symbols/configuration**: Single scalar value: `0`.
- **Dependencies**: Interpreted by libvirt test code that reads synthetic CPU topology data under `tests/virhostcpudata/...` (exact parser not shown in this work item).
- **Integration role**: Contributes per-CPU topology metadata used to reconstruct socket/core/thread layout during test execution. Paired with sibling files (e.g., `physical_package_id`) for the same CPU directory.
- **Risks**:
  - If inconsistent with other CPUs in the fixture, topology assertions may fail or produce misleading NUMA/socket mapping.
  - Meaning depends on Linux topology conventions; standalone value is not sufficient without sibling topology fields.
- **Study notes**: Treat as fixture data, not logic. Validate against nearby `cpu*/topology/*` files when reasoning about expected host topology shape.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu18/topology/physical_package_id`

- **Purpose**: Provides the Linux sysfs-style `physical_package_id` (socket/package identifier) for logical CPU `cpu18` in the same fixture.
- **Important symbols/configuration**: Single scalar value: `1`.
- **Dependencies**: Consumed by the same libvirt host-CPU topology test readers that ingest per-CPU topology files.
- **Integration role**: Identifies `cpu18` as belonging to package/socket `1`; combines with `core_id` and other per-CPU attributes to model multi-socket topology in tests.
- **Risks**:
  - Cross-file inconsistency (e.g., mismatched package distribution across CPUs) can invalidate topology expectations.
  - Ambiguity if read without full fixture context (thread siblings, die/cluster IDs, etc., if present elsewhere).
- **Study notes**: For topology debugging, inspect all `cpu*/topology/physical_package_id` entries to confirm intended socket partitioning and symmetry.

