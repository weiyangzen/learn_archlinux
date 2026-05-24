# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/node16/meminfo

Source group: `group-031612-21134bb69c7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/node16/meminfo`

### Purpose
Static NUMA-node memory snapshot fixture for libvirt test data (`node16`), likely modeling Linux per-node meminfo output used by `virhostcpudata` parsing/validation tests.

### Important symbols / configuration
- Prefix pattern: `Node 16 <Field>: <value>` (node-scoped keys, not global `/proc/meminfo`).
- Capacity fields:
  - `MemTotal: 67108864 kB` (64 GiB)
  - `MemFree: 66470528 kB`
  - `MemUsed: 638336 kB`
- Activity/state split:
  - `Active`, `Inactive`, plus anon/file splits (`Active(anon)`, `Inactive(file)`, etc.)
- Kernel/accounting fields:
  - `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`
- Hugepage fields present but zeroed:
  - `HugePages_Total/Free/Surp: 0`
  - `AnonHugePages: 0`

### Dependencies
- Depends on Linux meminfo field naming/format conventions for NUMA nodes.
- Consumed by libvirt test code that parses node memory stats from fixture files under `tests/virhostcpudata/...`.

### Integration role
- Part of the `linux-subcores2` dataset, contributing node-level memory characteristics for a larger host topology test scenario.
- Helps verify parser correctness for:
  - node ID extraction (`Node 16`)
  - mixed units/counters (kB vs unitless hugepage counts)
  - optional/zero-value fields.

### Risks
- Kernel field set/order can evolve; fixture may drift from newer real-world outputs.
- Tests may overfit exact text layout instead of robust key-based parsing.
- Zero hugepage values do not exercise non-zero hugepage parsing paths.

### Study notes
- Internal consistency check: `MemFree + MemUsed = MemTotal` holds in this fixture.
- Very high free memory and low active usage suggest intentionally “quiet” node state for deterministic tests.
- Good fixture for baseline parsing; complement with fixtures containing non-zero hugepages/dirty/writeback for broader coverage.

