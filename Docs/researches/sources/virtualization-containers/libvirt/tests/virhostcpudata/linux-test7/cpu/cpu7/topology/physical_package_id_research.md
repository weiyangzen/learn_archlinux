# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu7/topology/physical_package_id

Source group: `group-032021-af4e5798c57b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu7/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, representing `cpu7`’s core identifier.
- **Important symbol/configuration**: Value is `1`, which maps to sysfs-style `topology/core_id`.
- **Dependencies**: Consumed by libvirt host CPU data parsing tests (`virhostcpudata`) that read synthetic `/sys/devices/system/cpu/...` trees.
- **Integration role**: Helps validate that libvirt correctly groups/logically maps CPUs by core ID when building topology models from kernel-exposed files.
- **Risks**:  
  - If inconsistent with sibling fixture files (e.g., thread siblings, die/package IDs), tests may pass/fail for the wrong reason.  
  - Single scalar value has no inline metadata; interpretation depends entirely on directory context.
- **Study notes**: Treat as one datum in a larger topology matrix; verify alongside `cpu7` sibling topology files to confirm intended SMT/core grouping.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu7/topology/physical_package_id`

- **Purpose**: Test fixture value indicating socket/package membership for `cpu7`.
- **Important symbol/configuration**: Value is `0`, corresponding to sysfs `topology/physical_package_id`.
- **Dependencies**: Read by the same libvirt topology test pipeline that parses per-CPU Linux topology attributes.
- **Integration role**: Used to validate package/socket detection and multi-socket topology reconstruction in libvirt’s host CPU data logic.
- **Risks**:  
  - Misalignment with other CPUs’ `physical_package_id` values can distort expected socket layout in tests.  
  - Without higher-level expected-output files, this value alone cannot confirm correctness of topology intent.
- **Study notes**: Cross-check against all `cpu*/topology/physical_package_id` entries in `linux-test7` to infer whether fixture models single-socket or multi-socket behavior.

