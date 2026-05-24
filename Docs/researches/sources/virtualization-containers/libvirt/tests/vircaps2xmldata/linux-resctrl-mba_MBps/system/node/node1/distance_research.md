# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node1/distance

Source group: `group-030867-b7af50f057c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node1/cpulist`

- **Purpose**: Test-fixture snapshot of NUMA `node1` CPU membership in Linux sysfs-style `cpulist` format.
- **Important symbols/config**: `1,3,5,...,47` lists odd-numbered logical CPUs only (24 CPUs total).
- **Dependencies**: Must align with sibling fixture files `cpumap` and `distance`, and with libvirt parsing logic for NUMA topology.
- **Integration role**: Feeds `vircaps2xml` test coverage for capability conversion when node CPU affinity is sparse/non-contiguous (every other CPU).
- **Risks**: If `cpulist` and `cpumap` disagree, tests may fail for the wrong reason (fixture inconsistency rather than parser behavior).
- **Study notes**: Good fixture for validating normalization between list form and bitmap form of CPU sets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node1/cpumap`

- **Purpose**: Bitmap representation of the same NUMA-node CPU assignment as `cpulist`.
- **Important symbols/config**: `aaaa,aaaaaaaa` is a hex mask pattern (`1010...`) consistent with odd-CPU selection across two bitmap segments.
- **Dependencies**: Interpreted via Linux/sysfs cpumap conventions; correctness depends on bit ordering expected by libvirt test parser.
- **Integration role**: Cross-check input for parser paths that consume bitmap masks instead of CPU ranges/lists.
- **Risks**: Bit-endianness/segment-order misunderstandings can produce subtle off-by-many topology errors in tests.
- **Study notes**: Useful for verifying that libvirt treats `cpulist` and `cpumap` as equivalent views of one CPU set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node1/distance`

- **Purpose**: NUMA distance matrix row for `node1`.
- **Important symbols/config**: `21 10` likely indicates distance from `node1` to two nodes (remote cost `21`, local cost `10`), matching common Linux NUMA conventions.
- **Dependencies**: Assumes node ordering defined by the broader fixture tree (not shown here); parser must map positions to node IDs consistently.
- **Integration role**: Exercises capability export/import of NUMA locality costs, affecting guest placement and topology reporting.
- **Risks**: Without full node-set context, order interpretation can be wrong; tests relying on exact node index mapping are sensitive here.
- **Study notes**: Local distance baseline `10` plus higher remote value is canonical NUMA behavior, so this is a realistic fixture row.

