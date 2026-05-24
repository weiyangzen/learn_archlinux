# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu46/topology/physical_package_id

Source group: `group-031897-ad2d3b0ceb9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu46/topology/core_id`

- **Purpose**: Encodes the Linux sysfs `core_id` for logical CPU `46` in a libvirt host CPU data test fixture.
- **Important symbols / configuration**: Value is `5`, meaning CPU 46 is mapped to core index 5 (within its package’s numbering scheme).
- **Dependencies**: Interpreted together with sibling topology files in the same CPU directory (`physical_package_id`, possibly `thread_siblings*`, etc.) and by libvirt test code that reads mock sysfs trees.
- **Integration role**: Contributes one field of synthetic host-topology input used to validate libvirt CPU/topology discovery logic on `linux-test3`.
- **Risks**:  
  - If inconsistent with other per-CPU topology files, tests may pass/fail for the wrong reason.  
  - `core_id` is not globally unique across sockets; misuse as a global identifier can cause topology bugs.
- **Study notes**: Treat this as raw kernel-style fixture data, not a standalone semantic truth. Verify against package/thread context before drawing conclusions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu46/topology/physical_package_id`

- **Purpose**: Encodes the Linux sysfs `physical_package_id` for logical CPU `46` in the same libvirt test fixture.
- **Important symbols / configuration**: Value is `2`, meaning CPU 46 belongs to physical CPU package/socket 2.
- **Dependencies**: Must align with `core_id` and other CPUs’ topology entries to form a coherent multi-socket test topology.
- **Integration role**: Supplies socket-level placement data used by libvirt tests that reconstruct NUMA/socket/core/thread relationships from sysfs-like inputs.
- **Risks**:  
  - Socket numbering assumptions (0-based vs environment-specific expectations) can create subtle interpretation errors.  
  - Mismatch with NUMA/package-related fixture files can invalidate topology assertions.
- **Study notes**: Read jointly with all `cpu*/topology/*` records in `linux-test3` to understand intended socket/core distribution; single-file interpretation is inherently partial.

