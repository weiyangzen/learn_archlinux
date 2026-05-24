# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/topology/thread_siblings_list

Source group: `group-030924-ad86def7c775`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, representing logical CPU `cpu2`’s core index.
- **Important symbol/config**: `2` (core ID).
- **Dependencies**: Consumed by libvirt test code that reads `/system/cpu/*/topology/*` fixtures to emulate host CPU layout.
- **Integration role**: Helps capability/XML generation logic group CPUs by core when building topology-aware output.
- **Risks**: If inconsistent with sibling lists, tests may pass/fail for the wrong reason (topology contradiction).
- **Study notes**: In Linux, `core_id` is per-package core numbering, not globally unique across sockets.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package/socket as `cpu2`.
- **Important symbol/config**: `0-5` (socket-level sibling CPU set).
- **Dependencies**: Parsed as a CPU range list by topology parsing utilities in the test path.
- **Integration role**: Drives package/socket topology inference used in generated capabilities data.
- **Risks**: Range syntax parsing bugs (`0-5`) can mask errors if tests don’t validate edge formats.
- **Study notes**: `core_siblings_list` is broader than SMT siblings; it usually spans all CPUs in a socket.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Fixture identifying socket/package membership for `cpu2`.
- **Important symbol/config**: `0` (package ID).
- **Dependencies**: Used with `core_id`/siblings to reconstruct package-core-thread hierarchy.
- **Integration role**: Anchors `cpu2` to socket 0 in test-generated host topology/capabilities.
- **Risks**: If package ID conflicts with `core_siblings_list`, topology model becomes internally inconsistent.
- **Study notes**: Package IDs are kernel-reported and can be non-contiguous on some systems; fixtures should mirror intended scenario.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings of `cpu2`.
- **Important symbol/config**: `2` (only itself listed).
- **Dependencies**: Parsed by CPU topology logic that detects hyperthreading relationships.
- **Integration role**: Encodes a **no-SMT for this core** case in the test dataset, affecting thread-per-core interpretation.
- **Risks**: Easy to misread as missing data; actually meaningful for single-thread core topology.
- **Study notes**: Contrast with multi-thread examples where this file contains comma/range lists (e.g., `2,8`).

