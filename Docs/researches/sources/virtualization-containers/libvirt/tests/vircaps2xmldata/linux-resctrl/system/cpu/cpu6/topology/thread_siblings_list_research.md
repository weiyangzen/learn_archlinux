# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/topology/thread_siblings_list

Source group: `group-030948-66b4a7128318`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/topology/core_id`

- **Purpose**: Test fixture value for `/sys/devices/system/cpu/cpu6/topology/core_id`.
- **Value / symbol**: `0` (CPU6 is mapped to core ID 0 within its package).
- **Dependencies**: Consumed with sibling/package files in same fixture (`core_siblings_list`, `physical_package_id`, `thread_siblings_list`).
- **Integration role**: Helps `vircaps2xml` tests validate how libvirt derives socket/core/thread topology from Linux sysfs snapshots.
- **Risks**: If this value is changed without matching sibling/package data, expected topology inference can become inconsistent.
- **Study notes**: Core IDs are package-local, so `core_id=0` is valid even when CPU index is `6`.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package/socket as CPU6.
- **Value / symbol**: `6-11` (socket-level sibling mask/list).
- **Dependencies**: Must align with `physical_package_id=1` and per-CPU topology files for CPUs 6..11.
- **Integration role**: Lets tests verify socket grouping and package boundary detection in capability XML generation.
- **Risks**: Range mismatches can break assumptions about socket size and package membership in expected XML.
- **Study notes**: In Linux topology, `core_siblings_list` is typically “all logical CPUs in the package,” not just SMT siblings.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID of CPU6.
- **Value / symbol**: `1` (CPU6 belongs to package/socket 1).
- **Dependencies**: Should be consistent with `core_siblings_list=6-11` and other CPUs’ package IDs in this mock tree.
- **Integration role**: Drives libvirt’s socket enumeration in generated capabilities XML for this test scenario.
- **Risks**: Divergence from sibling lists creates contradictory topology inputs and brittle test outcomes.
- **Study notes**: Package IDs are numeric labels from kernel topology, not guaranteed globally contiguous in all systems (but are contiguous here).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings of CPU6.
- **Value / symbol**: `6` (no additional hyperthread sibling; effectively 1 thread per core for this CPU).
- **Dependencies**: Interpreted together with `core_id=0` and broader CPU fixture data.
- **Integration role**: Confirms libvirt handles non-SMT (or disabled SMT) topology where each logical CPU is its own thread sibling set.
- **Risks**: If other CPUs in same core are modeled differently, thread/core counts could conflict in derived topology.
- **Study notes**: Single-entry `thread_siblings_list` is a key indicator of no SMT pairing in this synthetic environment.

