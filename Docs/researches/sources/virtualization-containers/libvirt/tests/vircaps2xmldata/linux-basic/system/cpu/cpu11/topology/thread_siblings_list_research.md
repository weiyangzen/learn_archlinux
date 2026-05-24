# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu11/topology/thread_siblings_list

Source group: `group-029843-57b258fc7483`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu11/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`) used by libvirt `vircaps2xml` tests.
- **Important symbol/config**: `11` (core ID of logical CPU 11 within its package/node context).
- **Dependencies**: Consumed with sibling/package files under the same `cpu11/topology/` directory.
- **Integration role**: Helps verify libvirt maps per-CPU core identifiers into capability XML correctly.
- **Risks**: As an isolated scalar, it is easy to misread globally; correctness depends on consistency with sibling and package fixtures.
- **Study notes**: Compare with other `cpu*/topology/core_id` entries to confirm numbering scheme and whether IDs are unique only per package.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu11/topology/core_siblings_list`

- **Purpose**: Defines CPUs sharing the same physical package/socket as CPU 11 in test topology.
- **Important symbol/config**: `8-11` (socket-level sibling mask/list).
- **Dependencies**: Must align with `physical_package_id` and other CPUs’ `core_siblings_list` in this fixture set.
- **Integration role**: Validates libvirt parsing of package-level CPU grouping.
- **Risks**: Range syntax parsing (`8-11`) is a common edge for off-by-one or mask/list conversion bugs.
- **Study notes**: Check reciprocal consistency: CPUs 8,9,10,11 should report the same package sibling range in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Socket/package identifier for CPU 11 in the test sysfs tree.
- **Important symbol/config**: `2` (CPU 11 belongs to physical package/socket 2).
- **Dependencies**: Should match package grouping implied by `core_siblings_list` and peer CPU entries.
- **Integration role**: Drives expected NUMA/socket topology in generated capabilities XML.
- **Risks**: Misalignment with sibling lists can produce internally inconsistent topology fixtures and ambiguous test failures.
- **Study notes**: Validate whether package IDs are zero-based and contiguous across the full `linux-basic/system/cpu` fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu11/topology/thread_siblings_list`

- **Purpose**: Defines SMT/thread-level siblings for logical CPU 11.
- **Important symbol/config**: `11` (only itself listed).
- **Dependencies**: Interpreted alongside `core_id` and other CPUs’ thread sibling lists.
- **Integration role**: Tests libvirt behavior when a CPU has no additional hyperthread sibling in fixture data.
- **Risks**: Could represent single-thread core topology or reduced/partial fixture modeling; assumptions about SMT must be cautious.
- **Study notes**: Cross-check nearby CPUs (e.g., 10/11 pairs) to determine whether this dataset models SMT disabled or simply one-thread-per-core for this socket.

