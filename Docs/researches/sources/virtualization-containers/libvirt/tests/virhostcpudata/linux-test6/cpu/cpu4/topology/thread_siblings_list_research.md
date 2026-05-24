# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu4/topology/thread_siblings_list

Source group: `group-031971-223c7d53abd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu4/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs `core_id` for logical CPU `cpu4`.
- **Important symbol/config**: Content is `0`, meaning this logical CPU is in core index 0 (within its package namespace).
- **Dependencies**: Consumed by libvirt host CPU topology parsing code in tests that read sysfs-like trees.
- **Integration role**: Helps reconstruct `(package, core, thread)` topology for the `linux-test6` dataset.
- **Risks**: If related files (siblings/package IDs) drift out of sync, tests may still parse but validate the wrong topology semantics.
- **Study notes**: Validate against sibling CPU entries (especially `cpu0`/`cpu4`) to confirm expected SMT pairing behavior.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Fixture for Linux sysfs `physical_package_id` of `cpu4`.
- **Important symbol/config**: Value `0`, placing this CPU in socket/package 0.
- **Dependencies**: Used alongside `core_id` and sibling lists to derive full NUMA/socket/core/thread mapping in tests.
- **Integration role**: Confirms this logical CPU belongs to the first physical package in `linux-test6`.
- **Risks**: Cross-file mismatch (e.g., package IDs inconsistent with other CPUs) can hide topology bugs or cause brittle assertions.
- **Study notes**: Compare package IDs across all CPUs in this fixture to infer single-socket vs multi-socket scenario.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Fixture representing Linux sysfs SMT sibling mask/list for `cpu4`.
- **Important symbol/config**: `0,4` indicates logical CPUs 0 and 4 are thread siblings on the same core.
- **Dependencies**: Must align with each sibling CPU’s own `thread_siblings_list` and matching `core_id`/`physical_package_id`.
- **Integration role**: Critical for test validation of hyperthread detection and thread-to-core grouping logic.
- **Risks**: Asymmetric or malformed sibling lists can produce subtle parser/normalization issues; ordering/format assumptions may vary across kernels.
- **Study notes**: Check reciprocal entry under `cpu0/topology/thread_siblings_list` and confirm list formatting expected by libvirt test parsers.

