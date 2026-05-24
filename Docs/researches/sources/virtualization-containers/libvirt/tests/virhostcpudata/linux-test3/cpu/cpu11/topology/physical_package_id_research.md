# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu11/topology/physical_package_id

Source group: `group-031821-02ddbf244dde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu11/topology/core_id`

- **Purpose**: Encodes the Linux sysfs CPU topology attribute `core_id` for logical CPU `cpu11` in a libvirt host-CPU test fixture.
- **Content**: `2` (core index within a package/socket, as exposed by kernel topology data).
- **Important symbols/configuration**:  
  - No code symbols; this is raw fixture data.  
  - Key semantic: `core_id=2` is meaningful only when paired with sibling topology files (`physical_package_id`, thread siblings, etc.).
- **Dependencies**: Consumed by libvirt test code that parses synthetic `sysfs`-like trees under `tests/virhostcpudata/...`.
- **Integration role**: Helps validate libvirt CPU topology detection/mapping logic against deterministic host snapshots.
- **Risks**:  
  - Misalignment with related topology files can create false test failures/passes.  
  - `core_id` numbering is platform/kernel-dependent in real systems; fixtures must stay internally consistent rather than universally “correct.”
- **Study notes**: Verify this value against sibling CPUs in the same fixture to confirm expected SMT/core grouping behavior.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Stores `physical_package_id` (socket/package identifier) for logical CPU `cpu11` in the same test dataset.
- **Content**: `1` (CPU belongs to package/socket 1).
- **Important symbols/configuration**:  
  - No code symbols; single-value topology datum.  
  - Critical config linkage: package ID should align with NUMA/package expectations across the fixture.
- **Dependencies**: Read by libvirt host CPU parsing tests together with per-CPU topology files.
- **Integration role**: Enables tests to validate multi-socket topology reconstruction (e.g., CPU-to-package mapping).
- **Risks**:  
  - Inconsistent package IDs across fixture CPUs can distort socket counts and placement logic in tests.  
  - If fixture updates touch only one file, silent topology drift is possible.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` files in `linux-test3` to confirm coherent package partitioning.

