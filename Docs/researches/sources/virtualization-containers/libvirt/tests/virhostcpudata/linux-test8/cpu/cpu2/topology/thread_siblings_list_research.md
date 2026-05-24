# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu2/topology/thread_siblings_list

Source group: `group-032053-02df9f80b446`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu2/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology, representing `cpu2`’s core ID in a synthetic host dataset (`linux-test8`) used by libvirt tests.
- **Important symbols/configuration**: Value is `0`, meaning logical CPU 2 is mapped to core index 0 (within whatever package/node scheme this fixture models).
- **Dependencies**: Interpreted with sibling topology files (`thread_siblings_list`, package ID, and likely other per-CPU topology files in the same fixture tree).
- **Integration role**: Helps test libvirt host CPU discovery/parsing logic against expected sysfs-style topology data.
- **Risks**: If other CPUs in the fixture are inconsistent with this mapping, topology parsing tests may fail or mask real bugs.
- **Study notes**: Validate cross-file coherence: CPUs listed as siblings should typically share `core_id` while differing by SMT thread index.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Fixture for `cpu2` socket/package placement.
- **Important symbols/configuration**: Value is `2`, indicating logical CPU 2 belongs to physical package/socket 2 in this test model.
- **Dependencies**: Should align with other `cpu*/topology/physical_package_id` entries and higher-level expected host topology in tests.
- **Integration role**: Used by libvirt test paths that group CPUs by socket/package and compute host CPU layout.
- **Risks**: Non-standard numbering (e.g., starting at 2 or sparse IDs) can be intentional for robustness, but can break assumptions in code/tests that expect dense/zero-based package IDs.
- **Study notes**: Compare package IDs across all CPUs in `linux-test8` to confirm intended socket count and distribution.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT thread siblings for logical CPU 2.
- **Important symbols/configuration**: Value `2,6` means CPUs 2 and 6 are sibling threads on the same physical core.
- **Dependencies**: Must be consistent with each sibling CPU’s own topology files (especially matching `core_id` and package placement where expected).
- **Integration role**: Critical input for tests validating hyperthread/SMT detection and CPU affinity/topology handling in libvirt.
- **Risks**: Asymmetric sibling definitions (e.g., CPU2 lists 6 but CPU6 does not list 2) can cause subtle parser/test behavior issues.
- **Study notes**: Check reciprocal entries and ensure sibling lists are sorted/canonical in the fixture format expected by the test harness.

