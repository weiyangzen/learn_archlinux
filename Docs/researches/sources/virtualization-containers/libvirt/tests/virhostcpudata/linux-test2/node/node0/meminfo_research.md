# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/node/node0/meminfo

Source group: `group-031813-05ac3382fc52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/node/node0/meminfo`

**Purpose**
- Static test fixture representing NUMA node-local memory stats (`node0`) in Linux `meminfo`-style format.
- Used to validate libvirt host CPU/memory topology data collection/parsing for per-node memory accounting.

**Important symbols / configuration in this file**
- Capacity/accounting fields: `MemTotal`, `MemFree`, `MemUsed`.
- Activity split: `Active`, `Inactive`, with anon/file breakdown (`Active(anon)`, `Active(file)`, etc.).
- VM/kernel memory classes: `AnonPages`, `Shmem`, `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`.
- I/O/cache state: `Dirty`, `Writeback`, `WritebackTmp`, `FilePages`, `Mapped`.
- Huge page signals: `AnonHugePages` present; explicit hugepage pool disabled (`HugePages_Total/Free/Surp = 0`).
- Units are `kB` for most entries; hugepage counters are unitless counts.

**Dependencies**
- Depends on Linux kernel node meminfo field naming conventions.
- Consumed by libvirt test logic that reads fixture files under `tests/virhostcpudata/...` and parses key-value metrics.

**Integration role**
- Acts as deterministic input for a specific snapshot (`linux-test2`) of node memory state.
- Supports regression testing of parser behavior across realistic field combinations (anon/file splits, slab reclaimability, hugepage-related fields).

**Risks / fragility**
- Kernel versions may add/remove/rename fields; strict parsers can become brittle.
- Mixed unit semantics (`kB` vs count fields) can cause parsing mistakes.
- Overfitting tests to exact fixture values may hide real-world variability.

**Study notes**
- Useful invariants visible in sample:
  - `MemFree + MemUsed = MemTotal` (exact here).
  - `Active(anon) + Active(file) = Active`.
  - `Inactive(anon) + Inactive(file) = Inactive`.
- Presence of `AnonHugePages` with zero hugepage pool illustrates THP-like usage separate from configured hugepage pools.

