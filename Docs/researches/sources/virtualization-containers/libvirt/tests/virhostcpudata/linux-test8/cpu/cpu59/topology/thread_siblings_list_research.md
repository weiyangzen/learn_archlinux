# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu59/topology/thread_siblings_list

Source group: `group-032139-42b99524ab6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu59/topology/core_id`

- **Purpose**: Provides the Linux sysfs-like `core_id` value for logical CPU `59` in a libvirt test fixture (`linux-test8`).
- **Important symbol/configuration**: Value is `6`, meaning CPU 59 is mapped to core identifier 6 (within its package/NUMA topology model).
- **Dependencies**: Consumed with sibling topology files (`physical_package_id`, `thread_siblings_list`, and likely other per-CPU topology entries) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt reconstructs host CPU topology correctly from kernel-style topology metadata.
- **Risks**: `core_id` scope can be package-local, not globally unique; misinterpreting it as globally unique can produce incorrect topology assertions.
- **Study notes**: Cross-check against CPU 63 (listed as sibling) to confirm same `core_id` and package in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu59/topology/physical_package_id`

- **Purpose**: Encodes socket/package membership for logical CPU `59` in the same test dataset.
- **Important symbol/configuration**: Value is `3`, indicating CPU 59 belongs to physical package/socket 3.
- **Dependencies**: Must align with package IDs for sibling threads and other CPUs in the fixture; used by topology parsing/verification logic.
- **Integration role**: Enables tests to verify package-level grouping (socket detection) in libvirt CPU topology handling.
- **Risks**: If fixture data is internally inconsistent (e.g., sibling threads across packages), tests may fail in non-obvious ways.
- **Study notes**: Validate that CPU 63 (thread sibling) also reports `physical_package_id = 3`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu59/topology/thread_siblings_list`

- **Purpose**: Declares SMT/hyperthread sibling set for logical CPU `59`.
- **Important symbol/configuration**: Value `59,63` indicates two hardware threads share one core (CPU 59 and 63 are siblings).
- **Dependencies**: Interpreted alongside `core_id` and `physical_package_id`; parser may also compare against `thread_siblings` bitmask files (if present elsewhere in fixture).
- **Integration role**: Critical for validating libvirt’s detection of thread topology (threads per core and sibling relationships).
- **Risks**: Asymmetric or non-reciprocal sibling lists across CPUs can break assumptions in topology-building code.
- **Study notes**: Confirm reciprocal entry in CPU 63’s `thread_siblings_list` and consistency with expected SMT width for `linux-test8`.

