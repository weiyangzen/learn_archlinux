# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu15/topology/thread_siblings_list

Source group: `group-029847-4362fc89f450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu15/topology/core_id`
- **Purpose**: Provides the Linux sysfs `core_id` value for logical CPU 15 in a libvirt test fixture.
- **Important symbols/config**: Value is `15` (core identifier within the package scope used by kernel topology reporting).
- **Dependencies**: Consumed alongside sibling/package topology files (`core_siblings_list`, `thread_siblings_list`, `physical_package_id`) when libvirt test code reconstructs CPU layout.
- **Integration role**: Part of mocked host CPU topology input for `vircaps2xmldata` conversion tests.
- **Risks**: `core_id` semantics can vary by architecture/kernel; assuming global uniqueness may be wrong outside this fixture.
- **Study notes**: Compare with other `cpu*/topology/core_id` entries to confirm whether IDs are per-socket or globally monotonic in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu15/topology/core_siblings_list`
- **Purpose**: Encodes CPUs sharing the same physical package as CPU 15.
- **Important symbols/config**: Value `12-15` indicates package-level sibling mask/list.
- **Dependencies**: Interpreted together with `physical_package_id=3` to define socket membership.
- **Integration role**: Helps test parser logic for package/socket grouping in capability XML generation.
- **Risks**: Range-format parsing (`12-15`) must be handled correctly; off-by-one or string-split errors are common.
- **Study notes**: Validate that CPUs 12,13,14,15 all map to package `3` in corresponding fixture files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu15/topology/physical_package_id`
- **Purpose**: Declares the socket/package ID for logical CPU 15.
- **Important symbols/config**: Value `3` (CPU belongs to physical package/socket 3).
- **Dependencies**: Cross-check target for `core_siblings_list`; also relevant to NUMA/socket layout expectations in higher-level capability output.
- **Integration role**: Input to libvirt’s host topology modeling in test conversion path.
- **Risks**: Package IDs are not guaranteed contiguous on all systems; tests relying on contiguity may be brittle.
- **Study notes**: Inspect sibling CPU package IDs to ensure consistency of package grouping in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu15/topology/thread_siblings_list`
- **Purpose**: Lists SMT thread siblings for CPU 15.
- **Important symbols/config**: Value `15` only, implying no sibling hyperthread (single-threaded core view for this CPU).
- **Dependencies**: Interacts with `core_id` and sibling lists to distinguish core-sharing vs package-sharing relationships.
- **Integration role**: Verifies parser behavior for degenerate/solo thread sibling sets in topology export.
- **Risks**: Misinterpreting singleton list as missing data could incorrectly infer SMT presence/absence.
- **Study notes**: Compare other CPUs’ `thread_siblings_list` in the fixture to determine whether SMT is globally disabled or per-core asymmetric.

