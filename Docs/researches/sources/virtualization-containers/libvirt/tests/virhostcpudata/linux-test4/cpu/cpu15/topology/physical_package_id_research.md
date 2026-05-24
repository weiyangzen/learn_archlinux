# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu15/topology/physical_package_id

Source group: `group-031934-7da2fa61f1d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu15/topology/core_id`

- **Purpose**: Test-fixture value representing Linux sysfs `core_id` for logical CPU `cpu15` in the `linux-test4` host CPU data snapshot.
- **Important symbol/config**: Raw value `25` (core identifier within a package).
- **Dependencies**: Interpreted together with other topology fixture files (`physical_package_id`, sibling/thread maps, etc.) by libvirt host-CPU topology parsing tests.
- **Integration role**: Helps validate that libvirt correctly reconstructs CPU core topology from sysfs-style inputs.
- **Risks**:  
  - Fixture drift from real kernel/sysfs behavior can cause misleading pass/fail results.  
  - Misalignment with related topology files for the same CPU can create inconsistent topology graphs in tests.
- **Study notes**: Verify this `core_id` against neighboring CPU entries in `linux-test4` to confirm expected core-sharing and numbering scheme.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu15/topology/physical_package_id`

- **Purpose**: Test-fixture value for Linux sysfs `physical_package_id` of logical CPU `cpu15`.
- **Important symbol/config**: Raw value `1` (socket/package identifier).
- **Dependencies**: Combined with `core_id` and other per-CPU topology fields to build socket/core/thread hierarchy during test parsing.
- **Integration role**: Anchors `cpu15` to package/socket `1`, enabling validation of multi-socket topology handling in libvirt tests.
- **Risks**:  
  - If package IDs across fixture CPUs are inconsistent, tests may validate an invalid topology model.  
  - Assumes kernel-style package ID semantics remain compatible with parser expectations.
- **Study notes**: Cross-check all `physical_package_id` files in `linux-test4` to map socket distribution and confirm expected NUMA/socket layout assumptions.

