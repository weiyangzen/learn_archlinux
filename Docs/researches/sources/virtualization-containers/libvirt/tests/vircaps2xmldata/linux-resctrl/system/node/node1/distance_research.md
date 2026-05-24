# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node1/distance

Source group: `group-030971-a3bb89c0778a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node1/cpulist`

- **Purpose**: Test-fixture value representing CPUs assigned to NUMA `node1` in a mocked Linux `resctrl`/sysfs topology.
- **Important symbols/config**: `6-11` means logical CPUs 6 through 11 (inclusive).
- **Dependencies**: Parsed together with sibling topology files (`cpumap`, `distance`) by libvirt test code that emulates host capabilities discovery.
- **Integration role**: Feeds `vircaps2xmldata` expected capability generation; helps validate NUMA-to-CPU mapping logic.
- **Risks**: Off-by-one/range parsing mistakes; fixture drift if parser assumptions change (e.g., list format with commas/ranges).
- **Study notes**: Cross-check consistency with `cpumap` bitmask; this file implies a contiguous 6-core slice on node1.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node1/cpumap`

- **Purpose**: Bitmask form of CPU membership for `node1` in the same test topology.
- **Important symbols/config**: `fc0` (hex mask). Interpreted as bits set for CPUs 6–11, matching `cpulist` (`0b111111000000`).
- **Dependencies**: Consumed by code paths that read mask-style CPU topology instead of list-style topology.
- **Integration role**: Validates that libvirt can interpret hexadecimal CPU masks and keep them consistent with other topology inputs.
- **Risks**: Bit-order/endianness interpretation errors; width assumptions (leading zeros omitted in fixture).
- **Study notes**: Useful for testing normalization between textual range lists and compact mask representations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/node/node1/distance`

- **Purpose**: NUMA distance matrix row for `node1` in the fixture.
- **Important symbols/config**: `21 10` likely encodes distances from node1 to node0 and node1 respectively (remote=21, local=10), following common Linux NUMA conventions.
- **Dependencies**: Read alongside per-node topology data to build NUMA latency/affinity model in generated capabilities XML.
- **Integration role**: Exercises non-uniform memory distance handling in capability translation tests.
- **Risks**: Node-order assumptions in parser (position-to-node-id mapping); silent errors if test harness expects symmetric matrix and fixture rows are incomplete/inconsistent.
- **Study notes**: Verify matching `distance` row exists for other nodes in this fixture to confirm matrix coherence.

