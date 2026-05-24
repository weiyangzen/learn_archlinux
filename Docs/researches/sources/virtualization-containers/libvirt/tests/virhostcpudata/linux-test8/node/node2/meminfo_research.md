# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node2/meminfo

Source group: `group-032159-86d71c78f297`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node2/meminfo`

### Purpose
Static NUMA-node memory fixture used by libvirt host CPU/data tests. It represents `/sys/devices/system/node/node2/meminfo`-style output for **Node 2**, letting tests validate parsing and normalization logic without depending on a live kernel.

### Important Symbols / Configuration
- Per-node keys include capacity and usage fields such as:
  - `MemTotal`, `MemFree`, `MemUsed`
  - Activity split: `Active`, `Inactive`, plus `(anon)` / `(file)` breakdown
  - VM/cache internals: `FilePages`, `AnonPages`, `Slab`, `SReclaimable`, `SUnreclaim`
  - Write state: `Dirty`, `Writeback`, `WritebackTmp`
  - Huge page counters: `HugePages_Total`, `HugePages_Free`, `HugePages_Surp`
- Units are mostly `kB`; hugepage counters are unitless integers.
- Prefix format is strict: every line starts with `Node 2 <Key>:`.

### Dependencies
- Consumed by test code that parses Linux NUMA meminfo text fixtures.
- Implicitly depends on kernel-style field naming and spacing conventions reflected in this snapshot.

### Integration Role
Part of the `linux-test8` fixture corpus, likely combined with sibling node/CPU topology fixtures to test host capability discovery across NUMA nodes. This file specifically provides memory-state input for **node2**.

### Risks
- Parser brittleness if tests assume exact spacing/ordering rather than token-based parsing.
- Kernel field evolution may add/remove keys; fixture can drift from modern systems.
- Numeric consistency checks may fail if code expects strict arithmetic identities (e.g., derived totals) across all kernels.

### Study Notes
- Values indicate a mostly free node (`MemFree` much larger than `MemUsed`).
- Hugepages are disabled (`0` across hugepage counters), useful for non-hugepage baseline behavior.
- Good fixture for verifying:
  - Node-index extraction (`Node 2`)
  - mixed typed values (kB vs integer counters)
  - handling of optional/zeroed metrics.

