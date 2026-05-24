# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu1/topology/physical_package_id

Source group: `group-031981-c0a9f9219417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu1/topology/core_id`

- **Purpose**: Test fixture value representing the Linux sysfs CPU topology `core_id` for logical CPU `cpu1`.
- **Important symbols/configuration**: Contains a single scalar value: `1` (core identifier within a package).
- **Dependencies**: Consumed with sibling topology fixture files (for the same CPU) such as `physical_package_id`, and likely other per-CPU topology attributes in this test dataset.
- **Integration role**: Helps libvirt host CPU data parsing tests validate mapping from sysfs-like topology data into libvirt’s internal CPU/core/thread model.
- **Risks**:
  - Misalignment with sibling topology files can create invalid synthetic topology.
  - Numeric semantics (`core_id` uniqueness scope) may be misunderstood if assumed global rather than package-scoped.
- **Study notes**:
  - Compare against other `cpu*/topology/core_id` entries in `linux-test7` to infer intended socket/core/thread layout.
  - Cross-check expected test assertions to see whether `core_id=1` is treated as core index or opaque kernel-provided ID.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu1/topology/physical_package_id`

- **Purpose**: Test fixture value for Linux sysfs `physical_package_id` of logical CPU `cpu1`.
- **Important symbols/configuration**: Single scalar value: `0` (package/socket identifier).
- **Dependencies**: Works with `core_id` and other topology files under `cpu1/topology/` and peer CPU directories to define complete multi-CPU package structure.
- **Integration role**: Enables tests to confirm libvirt correctly groups CPUs by physical package/socket when ingesting host CPU topology data.
- **Risks**:
  - If other CPUs in the fixture are inconsistent, socket grouping logic could be tested against unrealistic topology.
  - Ambiguity in package ID numbering assumptions (must be treated as IDs, not guaranteed contiguous labels).
- **Study notes**:
  - Inspect all `physical_package_id` files in `linux-test7` to verify intended socket count.
  - Validate that expected outputs in related tests explicitly depend on `package_id=0` grouping behavior.

