# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/thread_siblings_list

Source group: `group-032051-6c5baf685f55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/core_id)
- **Purpose:** Fixture value for Linux sysfs topology attribute `core_id` for logical CPU 19.
- **Important symbol/config:** Value is `4` (with trailing newline), representing core index within a physical package.
- **Dependencies:** Interpreted together with `physical_package_id`, `thread_siblings_list`, and peer CPU entries (notably cpu23) in the same dataset.
- **Integration role:** Helps libvirt host-CPU-data tests reconstruct expected socket/core/thread topology from synthetic sysfs trees (`linux-test8` fixture).
- **Risks:** If `core_id` diverges from sibling/pair metadata, topology parsing tests can pass/fail for the wrong reason.
- **Study notes:** In this fixture, cpu19 and cpu23 share `thread_siblings_list=19,23` but have different `core_id` values (`4` vs `5`), so this dataset likely exercises parser robustness rather than strict real-hardware symmetry.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/physical_package_id)
- **Purpose:** Fixture value for sysfs `physical_package_id` (socket/package mapping) for logical CPU 19.
- **Important symbol/config:** Value is `3`.
- **Dependencies:** Consumed with `core_id` and sibling metadata; correlated with NUMA/package patterns across other CPUs in `linux-test8`.
- **Integration role:** Feeds package-level grouping logic in libvirt’s host topology ingestion tests.
- **Risks:** Package ID inconsistencies can distort socket counts and affinity expectations in higher-level scheduler/capability tests.
- **Study notes:** Nearby CPUs show a rotating package pattern (`0..3`), and cpu19 belongs to package `3`, matching cpu23’s package.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu19/topology/thread_siblings_list)
- **Purpose:** Fixture value for sysfs SMT sibling list for logical CPU 19.
- **Important symbol/config:** Value is `19,23`, indicating CPU 19 is paired with CPU 23.
- **Dependencies:** Must align with cpu23’s corresponding `thread_siblings_list`, CPU online state, and topology identifiers.
- **Integration role:** Drives test expectations for thread-level (SMT) relationships when libvirt parses host CPU maps.
- **Risks:** Asymmetric or malformed sibling lists are a high-impact failure mode for topology parsing and pinning logic.
- **Study notes:** cpu23 also reports `19,23`, so sibling symmetry is preserved in this pair even though `core_id` differs.

