# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu3/topology/physical_package_id

Source group: `group-032013-245c69103353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu3/topology/core_id`

- **Purpose**: Fixture datum representing Linux sysfs CPU topology for logical CPU `cpu3`; specifically its `core_id`.
- **Value observed**: `3`.
- **Important symbols/config**: The filename itself is the key (`core_id`), and the file content is the configured expected value for this synthetic test host.
- **Dependencies**: Consumed by libvirt test code that parses host CPU topology fixtures under `tests/virhostcpudata/...` (likely emulating `/sys/devices/system/cpu/.../topology/core_id`).
- **Integration role**: Helps define CPU thread/core mapping for `linux-test7`; together with sibling topology files, it drives expected host CPU layout during test assertions.
- **Risks**:
  - Misalignment with other topology fields (`thread_siblings`, `core_siblings`, `physical_package_id`) can create inconsistent synthetic topology and brittle tests.
  - If parser assumptions change (numeric format, newline handling), this minimal file can still fail reads.
- **Study notes**: Verify how `core_id` is interpreted in this test set (per-socket uniqueness vs local indexing) by checking adjacent CPU fixture entries for pattern consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu3/topology/physical_package_id`

- **Purpose**: Fixture datum for logical CPU `cpu3` socket/package membership.
- **Value observed**: `0`.
- **Important symbols/config**: Key is `physical_package_id`; content indicates CPU 3 belongs to package/socket 0.
- **Dependencies**: Same fixture ingestion path as above; consumed alongside `core_id` and other topology files to reconstruct host NUMA/socket topology in tests.
- **Integration role**: Establishes socket-level grouping in `linux-test7`, affecting scheduler/placement/capability logic that depends on package boundaries.
- **Risks**:
  - Inconsistency with other CPUs’ `physical_package_id` values can invalidate intended multi-socket/single-socket scenario coverage.
  - Overly simplified package layout may miss regressions in cross-socket logic.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` values in `linux-test7` to confirm the scenario intent (single-socket vs multi-socket) before drawing conclusions from test behavior.

