# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu47/topology/thread_siblings_list

Source group: `group-032113-f55011c6e0b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu47/topology/core_id`

- **Purpose**: Test-fixture input mirroring Linux sysfs topology for logical CPU `47`; provides the core identifier used by libvirt host CPU topology parsing tests.
- **Important symbol/config**: Value is `3` (core ID within a package/socket namespace).
- **Dependencies**: Consumed together with sibling topology files (notably `physical_package_id`, `thread_siblings_list`) by libvirt test code that reconstructs CPU/core/socket relationships.
- **Integration role**: Helps validate that CPU 47 is grouped into the correct core when building host topology structures.
- **Risks**: As a scalar fixture, risk is mainly **cross-file inconsistency** (e.g., mismatched sibling/core mapping across related files).
- **Study notes**: Compare against CPU 43’s topology entry to confirm the SMT pair implied by `thread_siblings_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu47/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of logical CPU `47` in linux-test8 topology data.
- **Important symbol/config**: Value is `3` (physical package/socket ID).
- **Dependencies**: Interpreted alongside `core_id` and full per-CPU dataset to validate socket-level grouping logic.
- **Integration role**: Ensures libvirt test paths correctly assign CPU 47 to package 3 in synthesized host CPU maps.
- **Risks**: If package IDs are inconsistent across CPUs in the same intended socket, tests may pass/fail for the wrong reason depending on assertions.
- **Study notes**: Verify whether other CPUs listed as siblings/nearby cores also map to package `3` in this fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu47/topology/thread_siblings_list`

- **Purpose**: Defines SMT/hyperthread sibling relationship for logical CPU `47` in sysfs-compatible format.
- **Important symbol/config**: Value is `43,47`, indicating CPU 47 shares a core with CPU 43.
- **Dependencies**: Must align with `core_id` and corresponding sibling CPU (`cpu43`) topology files; parsed by libvirt test helpers expecting Linux list syntax.
- **Integration role**: Critical for validating thread-to-core collapsing and sibling detection logic in host CPU data ingestion.
- **Risks**: Format sensitivity (`comma-separated list`) and symmetry assumptions (CPU 43 should reciprocally reference `43,47` or equivalent) are common fixture breakpoints.
- **Study notes**: Check reciprocal sibling list and matching core/package IDs on CPU 43 to confirm fixture coherence.

