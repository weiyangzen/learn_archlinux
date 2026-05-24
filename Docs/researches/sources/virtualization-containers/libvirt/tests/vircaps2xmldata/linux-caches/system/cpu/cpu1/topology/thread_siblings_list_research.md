# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/topology/thread_siblings_list

Source group: `group-029871-098b290c26f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, representing CPU1’s core ID.
- **Important symbol/config**: `1` means logical CPU1 belongs to core index 1 (within its package’s numbering scheme).
- **Dependencies**: Consumed with sibling/package topology files under the same fixture tree (`core_siblings_list`, `thread_siblings_list`, `physical_package_id`).
- **Integration role**: Helps libvirt test code reconstruct host CPU/core/thread structure during `vircaps2xml` capability conversion.
- **Risks**: Core ID semantics are platform-dependent (not globally unique across sockets). Tests must avoid assuming monotonic/global uniqueness.
- **Study notes**: Validate consistency against `thread_siblings_list` (SMT peers should share core identity conceptually) and package ID scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package as CPU1.
- **Important symbol/config**: `0-7` indicates CPUs 0 through 7 are in the same socket/package.
- **Dependencies**: Interpreted alongside `physical_package_id` and per-CPU topology files for all CPUs in range.
- **Integration role**: Drives package-level grouping in capability XML generation and affects cache/topology modeling.
- **Risks**: Parser must correctly handle range syntax (`a-b`) and not confuse package siblings with SMT siblings.
- **Study notes**: Compare with `thread_siblings_list` to separate socket-wide affinity from per-core SMT pairing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/topology/physical_package_id`

- **Purpose**: Fixture value for CPU1’s socket/package identifier.
- **Important symbol/config**: `0` means CPU1 is on package/socket 0.
- **Dependencies**: Must align with `core_siblings_list` membership and other CPUs’ package IDs in the fixture.
- **Integration role**: Used by libvirt’s capability probing path to build socket topology in exported XML.
- **Risks**: Incorrect assumptions about contiguous package IDs can break on exotic systems; test fixtures should remain internally consistent.
- **Study notes**: Cross-check that all CPUs listed in CPU1 `core_siblings_list` resolve to package 0 in their own files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/hyperthread siblings of CPU1 (same physical core threads).
- **Important symbol/config**: `1,5` indicates CPU1 and CPU5 are thread siblings on one core.
- **Dependencies**: Coupled with `core_id` and equivalent topology entries for CPU5.
- **Integration role**: Enables libvirt tests to verify core-vs-thread mapping and correct topology emission for threaded CPUs.
- **Risks**: Parser must handle comma-separated lists; confusion with `core_siblings_list` can produce wrong core/thread counts.
- **Study notes**: Check reciprocal symmetry (CPU5 should list `1,5` too) and ensure SMT pairing is coherent with overall CPU count (`0-7`).

