# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/node/possible

Source group: `group-032201-4251ee0e6a1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/node/online`

- **Purpose**: Test fixture mirroring Linux sysfs `node/online` content for the `linux-with-die` host CPU topology dataset.
- **Important symbols/configuration**: Single value `0` (node list format), meaning only NUMA node `0` is online.
- **Dependencies**: Consumed by libvirt host CPU data parsing tests that read sysfs-like node masks/lists; semantically paired with `node/possible`.
- **Integration role**: Constrains expected NUMA topology to a single online node; aligns with sibling fixture data where CPUs map to `node0` (`node/node0/cpulist` is `0-11`).
- **Risks**:
  - Parser regressions in list/mask handling may misread single-value lists.
  - Inconsistency risk if this file diverges from `node/possible` or `node0/cpulist`.
- **Study notes**: This is a minimal edge of the node-list grammar (`"0"` vs ranges like `"0-1"` seen in other fixtures), useful for validating simplest NUMA-node parsing path.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/node/possible`

- **Purpose**: Test fixture for sysfs `node/possible` in the same topology snapshot.
- **Important symbols/configuration**: Single value `0`, indicating only NUMA node `0` is possible on this simulated host.
- **Dependencies**: Read by the same host CPU topology test logic that ingests node capability/availability lists.
- **Integration role**: Establishes node-capability baseline; matching `online=0` indicates no offline-but-possible extra nodes in this scenario.
- **Risks**:
  - If future fixture updates add nodes without updating this file, tests may encode incorrect topology assumptions.
  - Silent false confidence if tests only compare `possible` and not cross-check with CPU-to-node mapping.
- **Study notes**: Together with `node/online`, this fixture models a single-node NUMA environment; good control case before multi-node fixtures (e.g., datasets with `0-1`).

