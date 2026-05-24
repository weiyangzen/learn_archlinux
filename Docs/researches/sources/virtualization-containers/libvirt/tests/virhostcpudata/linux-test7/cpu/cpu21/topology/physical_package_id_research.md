# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu21/topology/physical_package_id

Source group: `group-032007-5b80cff69b74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu21/topology/core_id`

- **Purpose**: Fixture value representing Linux sysfs CPU topology for logical CPU `21`, specifically its `core_id`.
- **Important symbols/configuration**:  
  - Value: `3`  
  - Interpreted as the core index within a package/socket in kernel topology reporting.
- **Dependencies**: Used with sibling topology fixture files (for the same CPU) such as `physical_package_id`, and likely broader `thread_siblings`/`core_siblings` data in this test dataset.
- **Integration role**: Contributes to libvirt host CPU topology parsing/normalization tests (`virhostcpudata`); helps validate mapping from sysfs topology into libvirt’s internal CPU/socket/core/thread model.
- **Risks**:
  - If inconsistent with other CPU21 topology fixture files, test behavior can become misleading or flaky.
  - Numeric-only fixture values are brittle to accidental whitespace/format edits.
- **Study notes**:
  - Treat as raw sysfs-like scalar input, not computed metadata.
  - Verify consistency against all CPUs in `linux-test7` when investigating topology-related regressions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu21/topology/physical_package_id`

- **Purpose**: Fixture value for logical CPU `21` physical package/socket identifier.
- **Important symbols/configuration**:  
  - Value: `1`  
  - Indicates CPU21 belongs to socket/package `1`.
- **Dependencies**: Interdependent with `core_id` and other per-CPU topology files in the same fixture set; package ID is meaningful only in whole-topology context.
- **Integration role**: Supports test validation of multi-socket host topology detection in libvirt’s host CPU data ingestion path.
- **Risks**:
  - Cross-file mismatch (e.g., impossible package/core combinations) can mask parser bugs or create false failures.
  - Assumptions about package numbering (0-based vs 1-based) must match test expectations.
- **Study notes**:
  - Compare with package IDs of neighboring logical CPUs to infer intended socket distribution in `linux-test7`.
  - Keep this value aligned with any golden/output expectations tied to this fixture set.

