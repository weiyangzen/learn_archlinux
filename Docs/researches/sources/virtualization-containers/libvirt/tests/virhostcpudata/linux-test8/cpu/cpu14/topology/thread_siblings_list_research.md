# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/thread_siblings_list

Source group: `group-032041-5476375001ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/core_id)

- **Purpose**: Fixture value for mock sysfs CPU topology, representing `cpu14`’s `core_id`.
- **Important symbols/configuration**: Literal value `3` (single-line file, newline-terminated).
- **Dependencies**: Read as part of libvirt host CPU test fixtures under `virhostcpudata/linux-test8`; test harness remaps sysfs reads via `virFileWrapperAddPrefix(...)` in [virhostcputest.c:163](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:163).
- **Integration role**: Participates in reconstructed topology used for expected-output comparison in `linuxTestHostCPU(...)`.
- **Risks**: With `thread_siblings_list=10,14` for `cpu14`, this `core_id=3` differs from `cpu10`’s `core_id=2`; that is atypical for SMT siblings and may be intentional edge-case data or a fixture inconsistency.
- **Study notes**: Cross-check sibling CPU fixture at `cpu10/topology/*` when analyzing topology parser behavior.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/physical_package_id)

- **Purpose**: Fixture for socket/package placement of logical CPU 14.
- **Important symbols/configuration**: Literal value `2`, indicating package/socket id `2` in the mock dataset.
- **Dependencies**: Consumed together with other per-CPU topology files (`core_id`, `thread_siblings_list`) during sysfs-backed host CPU topology probing in tests.
- **Integration role**: Helps define NUMA/socket topology shape expected by `linux-test8` golden outputs.
- **Risks**: If package IDs drift from peer sibling entries, topology-derived capabilities may change and break expected files; here it is consistent with `cpu10` (`physical_package_id=2`).
- **Study notes**: Validate package-level grouping against all `cpu*/topology/physical_package_id` entries for `linux-test8` if investigating socket mapping failures.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu14/topology/thread_siblings_list)

- **Purpose**: Declares SMT/thread sibling set for logical CPU 14 in Linux sysfs list syntax.
- **Important symbols/configuration**: Literal value `10,14` (comma-separated CPU list).
- **Dependencies**: Interpreted with per-CPU `core_id`/`physical_package_id`; also relies on sibling CPU entries existing and being online (`cpu10/online=1`, `cpu14/online=1`, `present=0-63`).
- **Integration role**: Drives hyperthreading relationship reconstruction in host capability generation for this fixture.
- **Risks**: Potential semantic conflict with `core_id` mismatch (`cpu10=2`, `cpu14=3`) can stress parser assumptions; if code assumes sibling CPUs share `core_id`, behavior may become fragile or order-dependent.
- **Study notes**: Check whether parser trusts `thread_siblings_list` over `core_id` when they disagree; this fixture is useful for that edge-case analysis.

