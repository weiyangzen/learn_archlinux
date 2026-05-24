# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu2/topology/physical_package_id

Source group: `group-032003-e499b14eb1c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu2/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, indicating `cpu2` belongs to core ID `2`.
- **Important symbols/configuration**: Single scalar sysfs-style value `2` (mirrors `/sys/devices/system/cpu/cpu2/topology/core_id` semantics).
- **Dependencies**: Consumed by libvirt `virhostcpudata` test logic that parses synthetic host CPU topology trees under `linux-test7`.
- **Integration role**: Helps validate libvirt’s CPU topology detection/mapping (thread/core/socket relationships) against known fixture data.
- **Risks**:  
  - Assumes kernel/sysfs topology semantics remain stable.  
  - Easy to create inconsistent fixtures if sibling topology files (`thread_siblings*`, `core_siblings*`, package IDs) are edited independently.
- **Study notes**: Interpret as a **core index within package/node context**, not globally unique across all sockets in every architecture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Test fixture value showing `cpu2` is in physical package/socket `0`.
- **Important symbols/configuration**: Single numeric value `0` representing socket/package ID.
- **Dependencies**: Parsed alongside `core_id` and other topology files by libvirt host CPU data collection tests.
- **Integration role**: Anchors socket-level placement so tests can verify libvirt groups CPUs correctly by package.
- **Risks**:  
  - Fixture drift if package IDs don’t align with other CPUs in `linux-test7`.  
  - Socket numbering conventions can vary by platform; test data must match expected parser behavior.
- **Study notes**: Combined with `core_id=2`, this implies topology tuple roughly `(package 0, core 2, cpu 2)` for this fixture entry.

