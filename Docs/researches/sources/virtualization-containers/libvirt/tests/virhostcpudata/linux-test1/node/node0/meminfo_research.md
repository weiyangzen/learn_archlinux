# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/node/node0/meminfo

Source group: `group-031806-66d0a5b5853b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/node/node0/meminfo`

**Purpose**
- Static NUMA-node memory fixture for libvirt test data (`linux-test1`), modeling Linux per-node `meminfo` output for **Node 0**.
- Used to validate parsing/accounting logic without relying on live host state.

**Important symbols / configuration**
- Capacity/accounting fields: `MemTotal`, `MemFree`, `MemUsed`.
- Activity breakdown: `Active`, `Inactive`, `Active(anon|file)`, `Inactive(anon|file)`.
- Memory composition: `FilePages`, `AnonPages`, `Shmem`, `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`.
- Huge pages: `HugePages_Total=1024`, `HugePages_Free=768`, `HugePages_Surp=0`.
- Units are mostly `kB`; hugepage counters are unitless counts.

**Dependencies**
- Depends on Linux kernel-style node meminfo text format (field names/order conventions).
- Consumed by libvirt test code under `virhostcpudata` that parses per-node memory and hugepage state.

**Integration role**
- Provides deterministic input for NUMA memory discovery tests.
- Helps verify that parser extracts node-level totals and hugepage availability from fixture trees like `node/node0/meminfo`.

**Risks / edge cases**
- Parser fragility if tests overfit exact spacing or fixed field set/order.
- Kernel/version differences may add/remove fields; fixture may not cover all variants.
- Mixed units (kB vs counters) can cause incorrect normalization if assumptions are hardcoded.
- `HugePages_*` values imply reservation state but not page size in this file; code must source size elsewhere.

**Study notes**
- Internal consistency check passes: `MemFree + MemUsed = MemTotal` (`12351744 + 21202688 = 33554432` kB).
- Snapshot represents a 32 GiB node (`33554432 kB`) with nonzero file cache/slab and partially free hugepages, useful for testing nontrivial memory composition.

