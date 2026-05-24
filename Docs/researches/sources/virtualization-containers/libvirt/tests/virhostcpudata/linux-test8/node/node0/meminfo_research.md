# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node0/meminfo

Source group: `group-032157-1f6347130c1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node0/meminfo`

**Purpose**
- Static test fixture capturing Linux NUMA node memory stats for `Node 0`.
- Used to validate parsing/host data collection behavior in libvirt test data (`linux-test8` scenario).

**Important symbols / configuration**
- Per-node keys mirror Linux meminfo-style fields prefixed with `Node 0`:
  - Capacity/use: `MemTotal`, `MemFree`, `MemUsed`
  - Activity: `Active`, `Inactive`, `Active(anon)`, `Inactive(anon)`, `Active(file)`, `Inactive(file)`
  - Kernel/cache/accounting: `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`, `FilePages`, `AnonPages`, `Mapped`, `Shmem`
  - Write state: `Dirty`, `Writeback`, `WritebackTmp`
  - Huge pages: `HugePages_Total`, `HugePages_Free`, `HugePages_Surp` (all zero here)
- Units are `kB` for most numeric fields; hugepage counters are unitless integers.

**Dependencies**
- Depends on Linux kernel textual meminfo format for NUMA nodes (field names and spacing conventions).
- Consumed by libvirt test logic that parses node memory metrics from fixture files.

**Integration role**
- Provides deterministic input for NUMA memory parsing in test runs, especially validating:
  - Per-node total/free/used memory extraction
  - Handling of zero-value counters (e.g., hugepages, writeback-related fields)
  - Mixed field types (kB values vs integer counters)

**Risks**
- Parser brittleness if code assumes exact field set/order/spacing from this snapshot.
- Kernel format drift (new/renamed fields) may not be represented.
- `MemUsed` consistency assumptions could be risky if parser recomputes vs trusts fixture values.

**Study notes**
- Treat this as snapshot data, not normative semantics.
- When reviewing related parser code, verify:
  - Robust tokenization around `Node <id> <key>: <value> [kB]`
  - Unknown-field tolerance
  - Correct unit handling and node ID association.

