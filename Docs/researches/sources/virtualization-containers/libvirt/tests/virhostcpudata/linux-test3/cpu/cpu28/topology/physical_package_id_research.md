# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu28/topology/physical_package_id

Source group: `group-031857-bb079355d116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu28/topology/core_id`

- **Purpose**: Test fixture value representing the Linux sysfs CPU topology attribute `core_id` for logical CPU `cpu28`.
- **Important symbol/config**:  
  - Value: `1`  
  - Interpreted as the core index within a package/socket context (as exposed by `/sys/devices/system/cpu/.../topology/core_id`).
- **Dependencies**: Consumed together with sibling topology files (for the same CPU), especially `physical_package_id`, and likely thread/cluster topology fields in the same test dataset.
- **Integration role**: Part of libvirt’s `virhostcpudata` Linux test corpus (`linux-test3`) used to validate host CPU topology parsing and normalization logic.
- **Risks**:  
  - If inconsistent with other per-CPU topology files, tests may model impossible hardware layouts.  
  - Semantics can be misunderstood if treated as globally unique rather than topology-scoped.
- **Study notes**: Track this value jointly with `cpu28/topology/physical_package_id` to reconstruct socket/core mapping for this logical CPU.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu28/topology/physical_package_id`

- **Purpose**: Test fixture value representing Linux sysfs topology attribute `physical_package_id` (socket/package) for logical CPU `cpu28`.
- **Important symbol/config**:  
  - Value: `0`  
  - Indicates CPU 28 is assigned to physical package/socket 0 in this fixture.
- **Dependencies**: Interpreted with `core_id` and other CPU topology entries across `linux-test3` to build full host topology expectations.
- **Integration role**: Provides socket-level placement input for libvirt topology detection tests in `virhostcpudata`.
- **Risks**:  
  - Wrong package IDs can skew NUMA/socket assumptions and invalidate higher-level CPU placement behavior under test.  
  - Fixture drift from real sysfs format/expectations could hide parser regressions.
- **Study notes**: Combined with `core_id=1`, this entry describes `cpu28` as core 1 on socket 0 (subject to sibling thread data elsewhere in the dataset).

