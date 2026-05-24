# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu39/topology/thread_siblings_list

Source group: `group-032095-cee66680d672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu39/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs CPU topology (`.../cpu39/topology/core_id`) for libvirt host CPU data parsing tests.
- **Important symbol/configuration**: Value is `1`, meaning logical CPU 39 is assigned to core ID 1 (within its package/NUMA topology model).
- **Dependencies**: Consumed with sibling topology files for the same CPU (`thread_siblings_list`, `physical_package_id`) and likely other CPUs in `linux-test8`.
- **Integration role**: Helps libvirt verify that it reconstructs core/thread relationships correctly from per-CPU topology files.
- **Risks**:  
  - Misinterpreting `core_id` as globally unique across packages (it is typically package-local).  
  - Fixture drift if related CPU entries are edited inconsistently.
- **Study notes**: Cross-check with CPU 35/39 sibling pairing and package ID 3 to confirm core-local SMT modeling.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu39/topology/physical_package_id`

- **Purpose**: Fixture for Linux sysfs package/socket identity of logical CPU 39.
- **Important symbol/configuration**: Value is `3`, indicating CPU 39 belongs to physical package (socket) 3.
- **Dependencies**: Interpreted jointly with `core_id` and sibling masks/lists; also depends on consistency with other `cpu*/topology/physical_package_id` entries.
- **Integration role**: Validates libvirt’s socket/package grouping logic when building host CPU topology.
- **Risks**:  
  - Off-by-one or string/int parsing assumptions in tests.  
  - Inconsistency with other CPUs in package 3 can cause misleading failures.
- **Study notes**: Confirm all SMT siblings of cpu39 share package ID 3 and that package-level counts in expected outputs align.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu39/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT sibling relationship list for logical CPU 39.
- **Important symbol/configuration**: Value `35,39` means CPUs 35 and 39 are thread siblings on the same physical core.
- **Dependencies**: Should align with sibling CPU files (e.g., cpu35’s `thread_siblings_list`) and `core_id` equality across siblings.
- **Integration role**: Exercises libvirt logic that identifies threads-per-core and maps logical CPUs to shared cores.
- **Risks**:  
  - Asymmetric sibling lists between paired CPUs.  
  - Parser edge cases if list format changes (`-` ranges vs comma lists in other fixtures).
- **Study notes**: Verify reciprocal consistency (`cpu35` should also list `35,39`) and matching core/package IDs for both CPUs.

