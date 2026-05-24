# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/topology/thread_siblings_list

Source group: `group-030966-8bf6417fb319`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, giving CPU9’s core index.
- **Important symbol/config**: `3` means logical CPU9 is assigned to core ID 3 (within its package namespace).
- **Dependencies**: Interpreted with sibling/package files in the same topology tree (`thread_siblings_list`, `core_siblings_list`, `physical_package_id`).
- **Integration role**: Helps libvirt test logic reconstruct host CPU topology for `vircaps2xml`/resctrl capability modeling.
- **Risks**: If other CPUs in the same core/package fixtures do not align with this ID, tests may encode impossible topology.
- **Study notes**: Verify whether any other CPU has `core_id=3`; if none, fixture implies no SMT pairing for this core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/topology/core_siblings_list`

- **Purpose**: Encodes CPUs sharing the same physical package as CPU9.
- **Important symbol/config**: `6-11` indicates package-level siblings are CPUs 6 through 11 inclusive.
- **Dependencies**: Must match package identity from `physical_package_id` for CPU9 and peers CPU6..CPU11.
- **Integration role**: Used by topology parsing to derive socket/package boundaries in generated capabilities XML.
- **Risks**: Range formatting or mismatched peer files can cause parser discrepancies and invalid package grouping.
- **Study notes**: Cross-check that every CPU in `6-11` reports the same `core_siblings_list` and package ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/topology/physical_package_id`

- **Purpose**: Declares CPU9’s socket/package number in sysfs topology fixture.
- **Important symbol/config**: `1` identifies CPU9 as belonging to physical package 1.
- **Dependencies**: Should be consistent with `core_siblings_list` (`6-11`) and corresponding files for those CPUs.
- **Integration role**: Critical for package-level topology assembly in libvirt host capability conversion tests.
- **Risks**: Off-by-one or inconsistent package IDs across sibling CPUs can silently distort NUMA/package assumptions in tests.
- **Study notes**: Confirm whether package numbering in this fixture is zero- or one-based across the full dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread siblings for CPU9.
- **Important symbol/config**: `9` (self-only) implies no sibling hyperthread is modeled for CPU9.
- **Dependencies**: Should align with `core_id` and with thread sibling files of any would-be paired logical CPU.
- **Integration role**: Guides libvirt test parsing of core/thread structure, affecting reported threads-per-core.
- **Risks**: If other fixture files imply SMT on this core, self-only thread list creates internal inconsistency.
- **Study notes**: Validate whether this test scenario intentionally models single-thread cores (or selectively disabled SMT).

