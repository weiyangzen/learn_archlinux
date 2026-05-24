# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/node1/meminfo

Source group: `group-031798-a61b288f827d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/node1/meminfo`

**Purpose**
- Static NUMA-node memory snapshot fixture for libvirt test data (`node1` in `linux-subcores3` scenario).
- Emulates Linux per-node meminfo format (`Node 1 <Key>: <value> kB`) used by host CPU/memory topology parsing tests.

**Important symbols / configuration in this fixture**
- Capacity and utilization:
  - `MemTotal: 67108864 kB` (64 GiB)
  - `MemFree: 66551040 kB`
  - `MemUsed: 557824 kB` (very lightly used node)
- Activity split:
  - `Active/Inactive`, plus anon/file splits (`Active(anon)`, `Inactive(file)`, etc.)
- Kernel/accounting fields present:
  - `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`, `AnonPages`, `Shmem`
- Hugepage state explicitly disabled:
  - `HugePages_Total/Free/Surp: 0`
  - `AnonHugePages: 0`

**Dependencies**
- Depends on libvirt test parsers that read Linux node meminfo text fixtures from the `tests/virhostcpudata/.../node/...` tree.
- Implicitly tied to Linux meminfo field naming/format expectations (units in `kB`, `Node 1` prefix).

**Integration role**
- Contributes node-local memory characteristics for a multi-node host test corpus.
- Helps validate that parser logic handles:
  - node-prefixed keys,
  - mixed metric types (kB fields + count fields),
  - low-usage/high-free-memory node profiles,
  - zero hugepage configurations.

**Risks / caveats**
- Fixture is highly synthetic/point-in-time; if parser assumptions evolve with newer kernel fields, this data may under-cover newer cases.
- Internal consistency checks are parser-dependent; if tests assume strict arithmetic relationships, any manual edit can silently break expectations.
- Zero hugepages means this fixture does not exercise hugepage-enabled branches.

**Study notes**
- Treat this as a parser contract sample, not a performance profile.
- For broader confidence, compare with sibling node fixtures in the same scenario to understand cross-node variance and expected topology behavior.

