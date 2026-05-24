# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/topology/thread_siblings_list

Source group: `group-029901-0611d2f58e96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/topology/core_id`
- **Purpose**: Fixture value for Linux sysfs CPU topology, giving the core index for logical CPU `cpu7`.
- **Important symbol/config**: `3` means `cpu7` is mapped to core ID 3.
- **Dependencies**: Interpreted alongside `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` in the same fixture tree.
- **Integration role**: Used by libvirt `vircaps2xml` test data to validate CPU/core/thread topology parsing and XML emission.
- **Risks**: If parsed as globally unique without package context, core identity can be misinterpreted on multi-socket systems.
- **Study notes**: Here, core ID is local topology metadata; pair with package/socket info before deriving placement rules.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/topology/core_siblings_list`
- **Purpose**: Fixture for CPUs sharing the same physical package/socket as `cpu7`.
- **Important symbol/config**: `0-7` indicates all logical CPUs 0 through 7 are in one socket sibling domain.
- **Dependencies**: Correlates with `physical_package_id=0`; should align with package-wide CPU mask in related fixture files.
- **Integration role**: Validates that libvirt sees one socket containing CPUs 0–7 when generating capabilities XML.
- **Risks**: Mask range parsing bugs (`0-7`) could break socket detection or NUMA/socket reporting.
- **Study notes**: This implies a single-package test topology for this cache dataset slice.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/topology/physical_package_id`
- **Purpose**: Fixture socket/package ID for `cpu7`.
- **Important symbol/config**: `0` means `cpu7` belongs to physical package (socket) 0.
- **Dependencies**: Must be consistent with `core_siblings_list=0-7` and other CPUs’ package IDs in the same fixture.
- **Integration role**: Supports libvirt’s socket topology reconstruction in test conversion from sysfs-like input to XML.
- **Risks**: Inconsistent package IDs across fixture files would produce misleading capabilities output and fragile tests.
- **Study notes**: Package ID is the anchor for grouping cores/threads into sockets.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT/hyperthread sibling set of `cpu7`.
- **Important symbol/config**: `3,7` indicates logical CPUs 3 and 7 are threads of the same core.
- **Dependencies**: Must align with `core_id=3`; together they describe one core with two hardware threads.
- **Integration role**: Ensures libvirt correctly models per-core thread count and sibling relationships in generated capabilities XML.
- **Risks**: Incorrect CSV-list parsing or mismatch with `core_id` can cause wrong thread topology in tests.
- **Study notes**: This fixture suggests 2-way SMT for core 3 within socket 0.

