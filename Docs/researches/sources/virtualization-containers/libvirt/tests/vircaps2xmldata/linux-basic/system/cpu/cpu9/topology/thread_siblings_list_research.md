# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu9/topology/thread_siblings_list

Source group: `group-029855-e47fc96fa691`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu9/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs-style CPU topology; declares CPU `9` belongs to core ID `9`.
- **Important symbol/config:** Single scalar `9` (core identifier as exposed by kernel topology files).
- **Dependencies:** Read by libvirt test logic that walks `.../system/cpu/*/topology/*` to synthesize host CPU capabilities XML.
- **Integration role:** Helps map logical CPU 9 to a core object in the `vircaps2xml` conversion test dataset.
- **Risks:** If mismatched with sibling files, tests may encode impossible topology (e.g., core ID uniqueness vs SMT expectations).
- **Study notes:** Compare with neighboring `cpu8..cpu11/core_id` to confirm whether IDs are per-thread or per-core in this fixture model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu9/topology/core_siblings_list`
- **Purpose:** Fixture for CPUs sharing package-level/core sibling mask with CPU 9.
- **Important symbol/config:** `8-11` range syntax, matching Linux list-format CPU masks.
- **Dependencies:** Parsed by topology readers that interpret sibling sets for NUMA/socket/package relationships.
- **Integration role:** Constrains how libvirt groups CPU 9 with CPUs 8–11 in generated capabilities.
- **Risks:** Range parsing errors or inconsistency with `physical_package_id` can skew socket/package detection in tests.
- **Study notes:** Validate this range aligns with all CPUs claiming `physical_package_id=2` in the same fixture tree.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu9/topology/physical_package_id`
- **Purpose:** Fixture value for CPU package/socket membership.
- **Important symbol/config:** Scalar `2` indicating CPU 9 is in physical package (socket) 2.
- **Dependencies:** Used alongside sibling/core files to reconstruct full host topology.
- **Integration role:** Drives socket-level grouping in expected capabilities XML from `vircaps2xml` tests.
- **Risks:** Divergence from other CPUs’ package IDs can silently alter expected socket counts.
- **Study notes:** Cross-check package IDs for CPUs `8-11`; they should usually match this file if `core_siblings_list` is package-scoped.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu9/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT thread siblings of CPU 9.
- **Important symbol/config:** `9` (self-only sibling list), implying no hyperthread pair for this logical CPU in fixture data.
- **Dependencies:** Consumed by parsers distinguishing core siblings vs thread siblings.
- **Integration role:** Indicates single-thread-per-core behavior for CPU 9 in this synthetic environment.
- **Risks:** If other files imply SMT but this remains self-only, resulting topology can be contradictory.
- **Study notes:** Compare with `cpu9/core_siblings_list` (`8-11`) to see deliberate modeling: shared package cohort but no SMT sibling.

