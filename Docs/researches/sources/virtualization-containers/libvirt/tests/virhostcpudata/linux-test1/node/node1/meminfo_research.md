# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/node/node1/meminfo

Source group: `group-031807-005a206b79c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/node/node1/meminfo`

### Purpose
Static NUMA-node memory snapshot fixture for libvirt test data (`linux-test1`), modeling Linux node-local meminfo for **Node 1**. It is likely consumed by host capability/topology parsing tests to validate deterministic behavior.

### Important symbols / configuration
- Capacity and usage:
  - `MemTotal: 33554432 kB`
  - `MemFree: 11934016 kB`
  - `MemUsed: 21620416 kB`
- Activity breakdown:
  - `Active`, `Inactive`, plus `Active(anon/file)` and `Inactive(anon/file)`
- Cache / VM accounting:
  - `FilePages`, `Mapped`, `AnonPages`, `Shmem`, `Slab`, `SReclaimable`, `SUnreclaim`
- Write state:
  - `Dirty`, `Writeback`, `WritebackTmp`
- Kernel memory:
  - `KernelStack`, `PageTables`
- Huge pages:
  - `HugePages_Total: 1024`, `HugePages_Free: 1024`, `HugePages_Surp: 0`
- All memory units are `kB` except HugePages counters (unitless counts).

### Dependencies
- Depends on Linux NUMA meminfo field naming/format conventions (node-prefixed keys like `Node 1 MemTotal`).
- Depends on libvirt test parsers expecting this exact textual schema and tokenization.

### Integration role
- Acts as an input fixture in `virhostcpudata` tests to emulate one NUMA node’s memory state.
- Supports regression testing of parsing logic and host-memory reporting without reading live host files.

### Risks
- Parser brittleness if kernel field names/order/spacing evolve.
- Unit handling risk: mixed `kB` metrics vs raw HugePages counts.
- Synthetic snapshot staleness: may not cover newer kernel fields or edge cases (missing keys, nonzero writeback/surplus hugepages, etc.).

### Study notes
- Internal consistency check passes for headline values: `MemFree + MemUsed = MemTotal`.
- Snapshot represents significant hugepage reservation with none consumed (`Total == Free`), useful for testing hugetlb reporting paths.
- Good candidate to pair with negative/variant fixtures (missing fields, reordered lines, different node IDs) when assessing parser robustness.

