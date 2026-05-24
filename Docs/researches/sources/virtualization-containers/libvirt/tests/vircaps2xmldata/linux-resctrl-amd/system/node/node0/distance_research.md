# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node0/distance

Source group: `group-030501-f21be42c744f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node0/cpulist`

- **Purpose**: Test fixture representing Linux sysfs `node0` CPU membership in list form.
- **Important symbols/configuration**: `0-15,32-47` (two CPU ranges assigned to NUMA node 0).
- **Dependencies**: Parsed alongside sibling NUMA-node fixture files (`cpumap`, `distance`) by libvirt test logic that emulates host topology discovery.
- **Integration role**: Provides the human-readable CPU set input for vircaps/host-capabilities conversion tests (`vircaps2xml` path).
- **Risks**:
  - Assumes CPU numbering/layout typical of a specific AMD topology; fragile if parser/test expectations change.
  - If `cpulist` and `cpumap` drift out of sync, tests may become misleading.
- **Study notes**: Compare with kernel sysfs semantics (`/sys/devices/system/node/node*/cpulist`) and verify consistency against `cpumap` bitmask interpretation.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node0/cpumap`

- **Purpose**: Bitmask-form CPU membership fixture for NUMA node 0.
- **Important symbols/configuration**: `0000ffff,0000ffff` (hex mask segments; intended to encode the same membership as `cpulist`).
- **Dependencies**: Consumed by topology parsing code that handles kernel-style node CPU masks.
- **Integration role**: Cross-check input versus `cpulist` so tests validate both textual range parsing and bitmask parsing paths.
- **Risks**:
  - Endianness/segment-order interpretation is easy to get wrong in parsers and tests.
  - Mask width assumptions (CPU count scaling) can break when reused for larger topologies.
- **Study notes**: Validate mapping rules between bit positions and CPU IDs used by libvirt test parser; confirm equivalence with `0-15,32-47`.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node0/distance`

- **Purpose**: Fixture for NUMA distance matrix row from node 0 to other nodes.
- **Important symbols/configuration**: `10 32` (local distance typically 10; remote node distance 32 in this scenario).
- **Dependencies**: Read with node topology fixtures to model NUMA latency relationships in capabilities output.
- **Integration role**: Ensures vircaps generation can ingest NUMA distance data, not only CPU placement.
- **Risks**:
  - Implies a 2-node matrix row; if surrounding fixture set changes node count/order, values may be misapplied.
  - Distance conventions are platform-dependent; overfitting tests to one AMD profile can limit coverage.
- **Study notes**: Confirm row ordering expectation in parser (node index order) and check companion node distance file for matrix symmetry/consistency.

