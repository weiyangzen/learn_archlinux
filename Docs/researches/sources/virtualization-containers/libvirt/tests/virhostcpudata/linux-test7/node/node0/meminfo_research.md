# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/node/node0/meminfo

Source group: `group-032027-dd15f2a9d552`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/node/node0/meminfo`

### Purpose
Static NUMA-node memory fixture (`Node 0`) used by libvirt host CPU/memory data tests. It represents a captured `/sys/devices/system/node/node0/meminfo`-style snapshot for parser and regression validation.

### Important symbols / configuration
- Core capacity fields:
  - `MemTotal: 134215764 kB`
  - `MemFree: 4659184 kB`
  - `MemUsed: 129556580 kB` (matches `Total - Free`)
- Working set / cache mix:
  - `Active`, `Inactive`
  - `Active(anon)` / `Inactive(anon)`
  - `Active(file)` / `Inactive(file)`
- Memory classes:
  - `AnonPages`, `FilePages`, `Shmem`, `Mapped`
  - `Slab`, `SReclaimable`, `SUnreclaim`
  - `KernelStack`, `PageTables`
- Huge page signals:
  - `HugePages_Total: 8192`, `HugePages_Free: 4466`, `HugePages_Surp: 0`
  - `AnonHugePages: 9218048 kB`
- Writeback/IO-related lines present (`Dirty`, `Writeback`, `WritebackTmp`, etc.), including zero-value cases.

### Dependencies
- No code dependency by itself; this is test input data.
- Consumed by libvirt test logic that parses Linux NUMA-node meminfo and maps key/value metrics into internal host capability structures.

### Integration role
- Part of `virhostcpudata` Linux test corpus (`linux-test7`), likely paired with sibling files (`cpuinfo`, node topology data, etc.).
- Ensures parser handles:
  - Node-prefixed keys (`Node 0 ...`)
  - Mixed scalar and parenthesized key names
  - Large values and hugepage counters
  - Optional/zero-valued fields

### Risks / edge cases
- Kernel-version drift: field names/order may differ across distros/kernels; brittle parsers may overfit this fixture.
- Unit assumptions: values are `kB` except hugepage counters (unitless page counts).
- NUMA-node prefix parsing must be robust; whitespace and alignment are variable.
- Fixture is a high-memory, high-cache profile; may not cover low-memory or multi-node asymmetry behaviors alone.

### Study notes
- This dataset emphasizes file cache (`FilePages`) and significant THP/hugepage usage.
- Good candidate for validating invariant checks (`MemTotal = MemFree + MemUsed`) and key-presence tolerance.
- To deepen coverage, compare with fixtures that omit some keys or use different kernel-era meminfo labels.

