# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/node1/meminfo

Source group: `group-031429-0f4625f52056`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/node1/meminfo`

### Purpose
Static fixture capturing NUMA **Node 1** memory stats in a libvirt test dataset (`virhostcpudata/linux-subcores1`). It likely supports parser/host-capability tests that read node-scoped memory information in Linux `meminfo`-style format.

### Important Symbols / Configuration
- Prefix pattern: every metric starts with `Node 1 ...`, encoding NUMA node identity in-line.
- Capacity fields:
  - `MemTotal: 67108864 kB` (64 GiB)
  - `MemFree: 66559168 kB`
  - `MemUsed: 549696 kB`
- Activity/usage classes present: `Active`, `Inactive`, `Active(anon)`, `Inactive(file)`, `FilePages`, `AnonPages`, `Shmem`, `KernelStack`, `PageTables`, `Slab`, `SReclaimable`, `SUnreclaim`.
- Huge page counters are explicitly zeroed:
  - `HugePages_Total/Free/Surp: 0`
  - `AnonHugePages: 0 kB`
- Writeback/dirty and special transport counters (`NFS_Unstable`, `Bounce`, `WritebackTmp`) are all zero.

### Dependencies
- Depends on test code that parses Linux NUMA meminfo text with:
  - node-qualified keys (`Node 1`)
  - mixed units (mostly `kB`, hugepage counters unitless)
  - parenthesized keys (`Active(anon)`, `Inactive(file)`).

### Integration Role
- Acts as deterministic input for libvirt host CPU/data collection tests.
- Helps validate correct extraction of per-node memory attributes under a “large total memory, low active usage, no hugepages” profile.

### Risks
- Fixture realism drift: if parser expectations evolve with newer kernel fields, this snapshot may become incomplete.
- Tight coupling to exact key spelling/format; small textual changes can break fragile parsers.
- Arithmetic consistency is not guaranteed by fixture format itself; tests must define whether they require strict cross-field reconciliation.

### Study Notes
- Treat this as **node-local** memory telemetry, not global `/proc/meminfo`.
- Useful edge characteristics for parser coverage:
  - very high `MemFree` relative to `MemTotal`
  - nonzero slab split (`SReclaimable` vs `SUnreclaim`)
  - explicit zero hugepage and writeback-related counters.

