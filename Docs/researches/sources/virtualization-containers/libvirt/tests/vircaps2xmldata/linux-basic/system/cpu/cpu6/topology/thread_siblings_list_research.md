# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu6/topology/thread_siblings_list

Source group: `group-029852-17734ed1518a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu6/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, representing `cpu6`’s core ID in `vircaps2xml` tests.
- **Important symbol/config**: Value is `6`, meaning logical CPU 6 is mapped to core ID 6 (within its package’s numbering scheme).
- **Dependencies**: Consumed by libvirt test code that parses `/sys/devices/system/cpu/cpu*/topology/*`-style data and converts it into capabilities XML.
- **Integration role**: Helps validate that per-CPU core identity is preserved in capability generation.
- **Risks**: Core ID semantics are platform/kernel-dependent; assuming global uniqueness across sockets can cause incorrect topology interpretation.
- **Study notes**: Compare with `physical_package_id` and sibling lists to understand whether this is SMT-disabled or single-thread-per-core modeling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu6/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs that share the same physical package (socket) as `cpu6`.
- **Important symbol/config**: Value `4-7` indicates `cpu6` is in a socket containing CPUs 4, 5, 6, 7.
- **Dependencies**: Parsed alongside package/core/thread topology files during test capability extraction.
- **Integration role**: Verifies socket-level grouping logic in libvirt’s host CPU topology handling.
- **Risks**: Range parsing bugs (`4-7`) can break grouping; inconsistencies with `physical_package_id` would create invalid topology graphs.
- **Study notes**: Cross-check with each sibling CPU’s own topology fixtures to ensure bidirectional consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID of `cpu6`.
- **Important symbol/config**: Value `1` means `cpu6` belongs to physical package (socket) 1.
- **Dependencies**: Combined with sibling lists and core IDs in topology synthesis.
- **Integration role**: Anchors socket assignment used in generated capabilities XML CPU topology sections.
- **Risks**: Off-by-one assumptions (expecting package IDs to start at 0 or be contiguous) can produce incorrect XML or failed comparisons.
- **Study notes**: Validate alignment with `core_siblings_list=4-7`; all those CPUs should normally map to package 1 in the fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu6/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of `cpu6` (same core, different hardware threads).
- **Important symbol/config**: Value `6` indicates no additional sibling thread is exposed for this CPU (single-thread core in this dataset).
- **Dependencies**: Interpreted with `core_id` to determine core/thread topology.
- **Integration role**: Ensures libvirt correctly handles cores without SMT siblings during capability conversion.
- **Risks**: Misreading a singleton list as missing data could falsely imply incomplete topology.
- **Study notes**: Useful baseline case for tests contrasting SMT-enabled fixtures where thread sibling lists contain multiple CPUs.

