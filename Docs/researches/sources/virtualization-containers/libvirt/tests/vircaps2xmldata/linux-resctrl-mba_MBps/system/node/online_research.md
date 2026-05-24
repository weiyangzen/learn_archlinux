# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/online

Source group: `group-030863-248041a4b4b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/online`

**Purpose**
- Fixture input for a libvirt test dataset (`vircaps2xmldata`) emulating `/sys/devices/system/node/online` style content.
- Encodes which NUMA nodes are online for this synthetic host.

**Important symbols / configuration**
- Content: `0-1`
- This is a Linux CPU/node-list range format meaning nodes `0` and `1` are online.

**Dependencies**
- Consumed by test logic that parses sysfs-like topology files in the `linux-resctrl-mba_MBps` scenario.
- Semantics depend on Linux list/range parsing conventions (`N-M`, comma-separated lists, etc.).

**Integration role**
- Contributes NUMA topology context used when generating/validating capability XML in libvirt tests.
- Likely affects whether capability output reflects a dual-node system and how resource-control (resctrl/MBA in MBps mode) is represented relative to NUMA layout.

**Risks**
- Parser fragility if code mishandles range notation (`0-1`) versus single values/lists.
- Test brittleness if expected XML assumes exact node-count/topology and this fixture is changed.
- Minimal fixture (only two nodes) may not exercise edge cases like sparse ranges (`0,2-3`) or offline gaps.

**Study notes**
- Cross-check with sibling fixture files in the same test case (CPU topology, resctrl info) to see how NUMA-node online state influences final XML.
- Good candidate for additional negative/edge tests: empty, malformed, sparse, and high-index node lists.

