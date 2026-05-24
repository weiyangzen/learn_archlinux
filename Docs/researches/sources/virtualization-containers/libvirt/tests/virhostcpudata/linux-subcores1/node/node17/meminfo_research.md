# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/node17/meminfo

Source group: `group-031431-68b084b0497e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/node17/meminfo`

### Purpose
Test fixture capturing NUMA **node-local memory stats** in Linux `meminfo`-style format (prefixed with `Node 17 ...`). It is likely used to validate libvirt host CPU/NUMA data parsing in the `virhostcpudata` test suite.

### Important symbols / configuration
- Node identifier is embedded in every line: `Node 17`.
- Capacity and usage:
  - `MemTotal: 67108864 kB` (64 GiB)
  - `MemFree: 66328320 kB`
  - `MemUsed: 780544 kB`
- Activity breakdown fields present: `Active`, `Inactive`, `Active(anon)`, `Inactive(file)`, etc.
- VM-relevant memory fields included:
  - `AnonPages`, `Shmem`, `KernelStack`, `PageTables`, `Slab`, `SReclaimable`, `SUnreclaim`
- Hugepage counters present with integer (non-`kB`) values:
  - `HugePages_Total`, `HugePages_Free`, `HugePages_Surp` all `0`.

### Dependencies
- Consumed by libvirt test code that reads fixture files from the `tests/virhostcpudata/.../node/node17/` tree.
- Depends on parser behavior for:
  - fixed key naming,
  - `Node <id>` prefixes,
  - mixed unit conventions (`kB` vs unitless hugepage counters).

### Integration role
Represents one NUMA node snapshot within a larger synthetic topology (`linux-subcores1`). It helps ensure per-node memory extraction works alongside CPU/subcore topology discovery.

### Risks
- Parser fragility to spacing/prefix formatting (`Node 17 ...`).
- Unit handling bugs (`kB` lines vs unitless hugepage lines).
- Potential overfitting to this exact key set/order if parser isn’t robust to kernel-version variance.

### Study notes
- Internal consistency check passes: `MemFree + MemUsed = MemTotal`.
- Values indicate a mostly idle node (very high free memory, low active/inactive pages).

