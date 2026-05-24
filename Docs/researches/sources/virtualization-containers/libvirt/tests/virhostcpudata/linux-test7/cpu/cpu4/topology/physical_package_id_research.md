# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu4/topology/physical_package_id

Source group: `group-032015-73857138aa5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu4/topology/core_id`

- **Purpose**: Test fixture value representing Linux CPU topology for logical CPU `cpu4`; `core_id` is `4`.
- **Important symbols/configuration**: The single scalar `4` is the key datum. In Linux sysfs-style topology data, `core_id` identifies the core index within a package.
- **Dependencies**: Consumed by libvirt test logic that parses host CPU topology snapshots (likely alongside sibling files under the same `cpu4/topology/` directory).
- **Integration role**: Helps validate that topology parsing preserves per-CPU core mapping for this synthetic host dataset (`linux-test7`).
- **Risks**:  
  - Semantics can be misread as globally unique across all sockets/NUMA nodes; typically it is package-scoped.  
  - If other fixture files are inconsistent (thread siblings, package IDs), tests may fail in non-obvious ways.
- **Study notes**: Interpret only in combination with `physical_package_id` and other CPU entries to reconstruct full socket/core/thread layout.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Test fixture value for logical CPU `cpu4` package/socket placement; `physical_package_id` is `0`.
- **Important symbols/configuration**: The scalar `0` indicates CPU4 belongs to package/socket 0 in this fixture dataset.
- **Dependencies**: Used with `core_id` and other topology files to build expected host CPU hierarchy during test execution.
- **Integration role**: Anchors CPU4 to a specific socket so libvirt’s host CPU topology detection can be verified against known input.
- **Risks**:  
  - Cross-file mismatch (e.g., CPUs claiming impossible package/core combos) can invalidate the fixture model.  
  - Assumptions about socket numbering stability across environments should stay test-local.
- **Study notes**: This value is only meaningful relative to the rest of `linux-test7` CPU topology fixtures; review all CPU directories for full mapping consistency.

