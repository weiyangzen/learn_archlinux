# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu1/topology/thread_siblings_list

Source group: `group-029914-5e334c92bc91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu1/topology/core_id`
- **Purpose**: Test fixture value for CPU1 core topology in a sysfs-like tree used by `vircaps2xml` tests.
- **Important symbol/config**: `0` means CPU1 is mapped to core ID 0.
- **Dependencies**: Consumed by libvirt test code that reads Linux CPU topology files from fixture directories.
- **Integration role**: Helps construct expected CPU/socket/core/thread relationships in generated capabilities XML (HMAT-focused test dataset).
- **Risks**: If inconsistent with sibling/package files, test topology interpretation may be misleading or fail.
- **Study notes**: Validate together with `thread_siblings_list` and package/die IDs, not in isolation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu1/topology/die_id`
- **Purpose**: Provides die identifier for CPU1 in the test topology dataset.
- **Important symbol/config**: `0` sets CPU1 die membership to die 0.
- **Dependencies**: Parsed by topology discovery logic used during capabilities XML generation.
- **Integration role**: Contributes die-level grouping in synthetic host capabilities for regression testing.
- **Risks**: Die/core/package combinations can become internally inconsistent if fixture edits are partial.
- **Study notes**: Confirm expected platform model in nearby fixture files when updating die semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu1/topology/physical_package_id`
- **Purpose**: Encodes socket/package assignment for CPU1 in this fixture.
- **Important symbol/config**: `1` places CPU1 in physical package (socket) 1.
- **Dependencies**: Read alongside other topology files to synthesize NUMA/socket layout in tests.
- **Integration role**: Key discriminator for multi-socket topology behavior in generated capabilities XML.
- **Risks**: A package ID of `1` with core/die IDs of `0` can be valid, but may confuse reviewers if cross-CPU fixtures are not checked.
- **Study notes**: Compare with `cpu0` and other CPUs in the same fixture tree to understand full socket mapping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu1/topology/thread_siblings_list`
- **Purpose**: Specifies SMT sibling list for logical CPU1 in the test input.
- **Important symbol/config**: `1` indicates only itself is listed as a thread sibling (no paired SMT sibling shown here).
- **Dependencies**: Parsed by CPU sibling/topology logic in libvirt test path.
- **Integration role**: Influences whether capabilities output reflects SMT sharing for this logical CPU.
- **Risks**: If other files imply SMT but this remains singleton, tests may encode contradictory expectations.
- **Study notes**: Cross-check with any `thread_siblings` bitmap/list files for other CPUs in this fixture set.

