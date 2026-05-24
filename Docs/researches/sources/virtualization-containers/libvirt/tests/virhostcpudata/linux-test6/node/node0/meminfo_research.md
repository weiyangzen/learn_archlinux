# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/node/node0/meminfo

Source group: `group-031977-56bffbe67e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test6/node/node0/meminfo`

**Purpose**
- Static test fixture representing NUMA **Node 0** memory stats in Linux `meminfo`-style format.
- Used to validate libvirt host CPU/data collection logic against realistic per-node memory telemetry.

**Important symbols / configuration**
- Capacity and usage baseline:
  - `MemTotal: 8379620 kB` (~8.0 GiB), `MemFree: 2971308 kB`, `MemUsed: 5408312 kB`.
- Activity split:
  - `Active/Inactive`, with anon/file breakdown (`Active(anon)`, `Inactive(file)`, etc.).
- Kernel/accounting detail:
  - `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`.
- Hugepage state:
  - `HugePages_Total/Free/Surp` all `0` (explicitly a non-hugepage scenario).
- Formatting expectations:
  - `Node 0 <Key>:` prefix and `kB` units for most fields, integer counters for HugePages.

**Dependencies**
- Indirect dependency on Linux NUMA meminfo conventions (field names, units, ordering style).
- Consumed by libvirt test code that parses node meminfo fixtures under `virhostcpudata/linux-test6/...`.

**Integration role**
- Part of a fixture set for `linux-test6`, specifically `node/node0`, likely paired with sibling node/system files to test multi-source host capability discovery.
- Supports deterministic parser tests without requiring live `/sys`/`/proc` reads.

**Risks**
- Parser brittleness if tests assume exact field order or fixed field set across kernel versions.
- Unit/label sensitivity (`kB`, spacing, `Node 0` prefix) can cause false negatives in strict parsers.
- Zero hugepages here may leave hugepage-handling paths under-tested unless other fixtures cover them.

**Study notes**
- Good sample for validating anon vs file memory accounting and slab reclaimability handling.
- Includes minor-but-real fields (`Dirty`, `WritebackTmp`, `NFS_Unstable`) that help catch ignored/unknown-key behavior.
- Useful baseline for “single NUMA node, moderate load, no hugepages” parser behavior.

