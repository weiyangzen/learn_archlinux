# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/topology/thread_siblings_list

Source group: `group-029959-b6a11f98c330`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs CPU topology attribute `core_id` for logical CPU `cpu18`.
- **Important symbol/config**: Value is `0` (core index within its package/die context).
- **Dependencies**: Consumed by libvirt `vircaps2xml` test parsing logic that reads mocked `/sys/devices/system/cpu/.../topology/*` files.
- **Integration role**: Helps reconstruct CPU topology in generated capabilities XML for the `linux-hmat` test dataset.
- **Risks**: Meaning of `0` depends on sibling/package context; isolated reading can mislead if other CPUs’ topology files are inconsistent.
- **Study notes**: Validate against `thread_siblings_list`, `die_id`, and `physical_package_id` to confirm whether this is a single-thread core or first SMT thread.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/topology/die_id`

- **Purpose**: Fixture value for `die_id` of logical CPU `cpu18`.
- **Important symbol/config**: Value is `0` (die index within package).
- **Dependencies**: Parsed alongside other topology files by test code simulating kernel sysfs input.
- **Integration role**: Contributes die-level grouping in capability XML topology output.
- **Risks**: If package/die numbering conventions differ across platforms, test assumptions may become too platform-specific.
- **Study notes**: Compare with other CPUs in the same package to ensure die grouping is coherent across the fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package assignment of `cpu18`.
- **Important symbol/config**: Value is `18` (physical CPU package/socket ID).
- **Dependencies**: Used with `core_id`, `die_id`, NUMA/HMAT fixture data, and sibling metadata.
- **Integration role**: Drives socket-level topology mapping in generated libvirt capabilities XML.
- **Risks**: High package ID with low core/die IDs may be valid but can look anomalous; fixture consistency across all CPUs is critical.
- **Study notes**: Check whether package IDs are dense or sparse in this dataset; sparse IDs can expose parser assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/topology/thread_siblings_list`

- **Purpose**: Fixture value for SMT sibling list of `cpu18`.
- **Important symbol/config**: Value is `18` (only itself listed).
- **Dependencies**: Interpreted with `core_id` and possibly `thread_siblings` bitmask (if present elsewhere in fixture).
- **Integration role**: Indicates threading topology for capability generation; here it suggests no SMT sibling for this logical CPU in fixture terms.
- **Risks**: If other CPUs claim shared core with `cpu18` but this list is singleton, parser/test outcomes may diverge or hide inconsistencies.
- **Study notes**: Confirm reciprocal sibling relationships across neighboring CPU topology entries to detect fixture drift.

