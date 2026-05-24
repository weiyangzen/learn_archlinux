# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/node16/meminfo

Source group: `group-031799-fd0949dcf7b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/node16/meminfo`

**Purpose**
- Test fixture capturing NUMA-node-local memory statistics for **Node 16** in a Linux host snapshot used by libvirt `virhostcpudata` tests.
- Validates parsing/normalization of per-node meminfo rather than global `/proc/meminfo`.

**Important symbols / configuration in this file**
- Node-scoped keys with fixed prefix: `Node 16 <Metric>: <value> [kB]`.
- Capacity and utilization:
  - `MemTotal: 67108864 kB` (64 GiB)
  - `MemFree: 66472768 kB`
  - `MemUsed: 636096 kB`
- Activity split:
  - `Active/Inactive`, plus `Active(anon|file)` and `Inactive(anon|file)`.
- Kernel/internal memory tracking:
  - `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`.
- Huge page state:
  - `HugePages_Total/Free/Surp: 0`, `AnonHugePages: 0`.

**Dependencies**
- Depends on Linux NUMA meminfo text format conventions (line syntax, units, metric names).
- Consumed by libvirt test code that reads fixture files under `virhostcpudata/.../node/*/meminfo`.

**Integration role**
- Part of a multi-file topology fixture (`linux-subcores3`) representing per-node host data.
- Likely combined with sibling node data to verify host capability reporting and NUMA-aware calculations.

**Risks / fragility**
- Parser may be brittle to spacing, ordering, or optional fields.
- Kernel format drift (new/renamed keys) can make fixture coverage incomplete.
- All hugepage values are zero, so this fixture does not exercise hugepage parsing paths.

**Study notes**
- Use this fixture to confirm:
  - Node ID extraction (`16`) from each line.
  - Correct unit handling (`kB` vs unitless hugepage counters).
  - Derived checks: `MemTotal - MemFree ≈ MemUsed` consistency expectations in parser/tests.
- Compare with other node fixture files in the same scenario to understand aggregation behavior.

