# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/node/possible

Source group: `group-029902-d6e47501c3d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/node/online`

- **Purpose**: Test-fixture sysfs value for online NUMA nodes in the `linux-caches` vircaps2xml scenario.
- **Content semantics**: `0` means only NUMA node 0 is online (single-node topology).
- **Important symbols/configuration**:
  - Consumed by mocked NUMA code in `tests/virnumamock.c` via `virFileReadValueBitmap("%s/node/online", SYSFS_SYSTEM_PATH)`.
  - Drives `virNumaGetMaxNode()` and `virNumaNodeIsAvailable()`.
  - Fixture is mounted into tests by `virFileWrapperAddPrefix("/sys/devices/system", .../linux-caches/system)` in `tests/vircaps2xmltest.c`.
- **Dependencies**:
  - Requires matching `node0/` subtree (`node0/cpulist`, `node0/meminfo`) and CPU fixture (`cpu/online`, `cpu/present`) for coherent topology.
- **Integration role**:
  - Helps produce the expected single-cell host topology in `vircaps-x86_64-caches.xml` (`<cells num='1'><cell id='0'>...`).
- **Risks**:
  - Invalid bitmap format or mismatch with `node0` data can break NUMA discovery, causing fallback behavior or XML mismatch in tests.
- **Study notes**:
  - In this test family, `node/online` is the decisive NUMA-node bitmap input; changing it is a high-impact fixture change.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/node/possible`

- **Purpose**: Completeness/realism sysfs fixture for possible NUMA nodes in the same synthetic `/sys/devices/system/node` tree.
- **Content semantics**: `0` indicates only node 0 is possible.
- **Important symbols/configuration**:
  - No direct reader for `node/possible` was found in the scanned `vircaps2xml`/`virnumamock` paths; current mock logic uses `node/online`.
- **Dependencies**:
  - Should stay consistent with `node/online` and existing `node0/` fixture structure to avoid future semantic drift.
- **Integration role**:
  - Currently passive in this test case, but documents intended single-node topology in sysfs-like form.
- **Risks**:
  - If future code starts reading `node/possible`, divergence from `node/online` could introduce subtle topology inconsistencies and test fragility.
- **Study notes**:
  - Treat as a forward-compatibility fixture: low current runtime impact, potentially high future impact if NUMA parsing broadens.

