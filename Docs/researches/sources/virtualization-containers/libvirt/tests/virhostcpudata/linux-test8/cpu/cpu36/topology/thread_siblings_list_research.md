# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu36/topology/thread_siblings_list

Source group: `group-032089-b6aa81d2d614`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu36/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`-style) indicating the core index of logical CPU 36.
- **Important symbol/config**: Value is `1`, meaning CPU 36 belongs to core ID 1 (within its package’s numbering scheme).
- **Dependencies**: Interpreted together with sibling/package files in the same test dataset (`physical_package_id`, `thread_siblings_list`, and other CPUs’ topology entries).
- **Integration role**: Used by libvirt host CPU data tests to validate parsing/grouping of logical CPUs into cores and sockets.
- **Risks**: If this value drifts from related fixture entries, tests may encode inconsistent topology and either fail unexpectedly or validate wrong assumptions.
- **Study notes**: Core IDs are not globally unique across sockets; treat as package-local unless code explicitly documents otherwise.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu36/topology/physical_package_id`

- **Purpose**: Fixture value representing socket/package membership for logical CPU 36.
- **Important symbol/config**: Value is `0`, so CPU 36 is in physical package (socket) 0.
- **Dependencies**: Must align with CPU 36’s other topology files and peer CPUs in package 0 in this `linux-test8` fixture tree.
- **Integration role**: Supports libvirt test coverage for socket-level topology detection and host capability modeling.
- **Risks**: Mismatch with sibling/core mappings can produce invalid synthetic topology and misleading parser test outcomes.
- **Study notes**: In Linux sysfs topology, `physical_package_id` is central for socket grouping; cross-check with NUMA/node fixtures if present elsewhere.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu36/topology/thread_siblings_list`

- **Purpose**: Fixture list of SMT/hyperthread siblings for logical CPU 36.
- **Important symbol/config**: Value `32,36` indicates CPU 36 shares a physical core with CPU 32.
- **Dependencies**: Should be consistent with `core_id=1` for both sibling CPUs and reciprocal sibling lists under `cpu32/.../thread_siblings_list`.
- **Integration role**: Enables tests of libvirt’s thread/core topology parsing, especially SMT pairing logic.
- **Risks**: Non-reciprocal or malformed sibling lists can break deterministic topology reconstruction and hide parser edge cases.
- **Study notes**: This format is Linux list syntax (comma/range capable). Parsers should handle both discrete IDs and ranges consistently.

