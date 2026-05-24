# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/topology/thread_siblings_list

Source group: `group-029886-a0d9561913ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology (`cpu4`) used by `vircaps2xml` test inputs.
- **Important symbol/config**: `0` means logical CPU 4 is mapped to **core ID 0** (core index within package, kernel-defined numbering).
- **Dependencies**: Parsed by libvirt test code that reads sysfs-like topology files; semantics depend on Linux `/sys/devices/system/cpu/*/topology/core_id`.
- **Integration role**: Contributes to expected CPU/core mapping in generated capabilities XML.
- **Risks**: Easy to misread as “CPU 0”; it is core ID, not CPU index. Any parser assuming unique core IDs globally (instead of per package) can be wrong.
- **Study notes**: Cross-check with `thread_siblings_list` (`0,4`) to understand SMT pairing under the same core ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/topology/core_siblings_list`

- **Purpose**: Fixture for package-level sibling mask/list of `cpu4`.
- **Important symbol/config**: `0-7` indicates CPUs 0 through 7 are in the same physical package/socket as `cpu4`.
- **Dependencies**: Linux sysfs topology format; libvirt parser must correctly handle range syntax.
- **Integration role**: Drives socket/package topology detection in capabilities conversion tests.
- **Risks**: Range parsing bugs (`0-7`) can collapse/expand incorrectly; test assumptions may break if parser expects comma-only lists.
- **Study notes**: Together with `physical_package_id=0`, this models a single-socket 8-CPU topology segment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID for `cpu4`.
- **Important symbol/config**: `0` means `cpu4` is in physical package/socket 0.
- **Dependencies**: Linux kernel sysfs convention for package IDs; consumed by libvirt topology readers in tests.
- **Integration role**: Anchors package grouping logic used when building XML CPU topology/capabilities.
- **Risks**: Package IDs are numeric labels, not guaranteed contiguous across all systems; overfitted logic in tests/tools can mis-handle real hardware.
- **Study notes**: Must be consistent with `core_siblings_list` (`0-7`) for coherent fixture topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/hyperthread sibling relationship of `cpu4`.
- **Important symbol/config**: `0,4` indicates `cpu4` shares a core with `cpu0` (two hardware threads on one core).
- **Dependencies**: Linux sysfs list formatting (comma-separated CPU IDs); parsed by libvirt test path.
- **Integration role**: Validates thread-level topology extraction and XML representation of core/thread counts.
- **Risks**: Confusing with core/package siblings; incorrect interpretation can inflate core count or misreport SMT.
- **Study notes**: This aligns with `core_id=0`, implying CPUs 0 and 4 are sibling threads of core 0 in package 0.

