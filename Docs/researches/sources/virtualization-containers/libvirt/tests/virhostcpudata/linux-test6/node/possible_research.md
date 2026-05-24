# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/node/possible

Source group: `group-031976-7e5d0a471864`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/node/online`
- **Purpose**: Test fixture representing `/sys/devices/system/node/online` content for `linux-test6`.
- **Observed content**: `0` (only NUMA node 0 is online).
- **Important symbols/configuration**: The literal node-list string format (`0`) is the key input; parser behavior for single-node topology is being exercised.
- **Dependencies**: Consumed by libvirt test logic that reads mocked `node/*` sysfs-like files in `virhostcpudata` tests.
- **Integration role**: Helps validate host CPU/NUMA discovery paths under a minimal NUMA environment where exactly one node is active.
- **Risks**: Very narrow coverage; does not test ranges (`0-3`), sparse lists (`0,2`), or malformed content handling.
- **Study notes**: Pairing with `possible` also set to `0` indicates a fully constrained 1-node mock system (no offline-but-possible nodes).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/node/possible`
- **Purpose**: Test fixture representing `/sys/devices/system/node/possible` content for `linux-test6`.
- **Observed content**: `0` (only NUMA node 0 is possible in the platform model).
- **Important symbols/configuration**: Same node-list syntax token (`0`), here interpreted as hardware-possible node set rather than currently online set.
- **Dependencies**: Read by the same NUMA/host capability parsing test path as `online`.
- **Integration role**: Confirms parser and capability assembly for a host model with no additional potential NUMA nodes beyond node 0.
- **Risks**: Cannot reveal bugs in reconciliation between `possible` and `online` when they differ (for example possible `0-1` with online `0`).
- **Study notes**: In this fixture, `possible == online`, so topology/state distinction is intentionally collapsed to the simplest case.

