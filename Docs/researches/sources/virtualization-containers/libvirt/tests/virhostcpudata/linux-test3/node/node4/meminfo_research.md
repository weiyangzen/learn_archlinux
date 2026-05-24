# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/node/node4/meminfo

Source group: `group-031915-956746f8d69f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/node/node4/meminfo`

**Purpose**
- Static test fixture representing `/sys/devices/system/node/node4/meminfo`-style NUMA memory stats for **Node 4**.
- Used by libvirt `virhostcpudata` tests to validate parsing/normalization of per-node memory metrics on Linux.

**Important symbols / configuration signals**
- Capacity and usage core fields:
  - `MemTotal: 67108864 kB` (64 GiB node capacity)
  - `MemFree: 64730416 kB`
  - `MemUsed: 2378448 kB`
- Activity split:
  - `Active` / `Inactive`
  - `Active(anon)` vs `Active(file)`, `Inactive(anon)` vs `Inactive(file)`
- Reclaim/cache/kernel accounting:
  - `Slab`, `SReclaimable`, `SUnreclaim`, `FilePages`, `AnonPages`, `PageTables`, `KernelStack`
- Writeback/dirty and lock state:
  - `Dirty`, `Writeback`, `Unevictable`, `Mlocked` all `0`
- Hugepage counters present with zero values:
  - `HugePages_Total`, `HugePages_Free`, `HugePages_Surp`

**Dependencies**
- Depends on Linux NUMA meminfo field naming/format conventions (`Node <id> <Key>: <value> kB` and hugepage lines without `kB`).
- Consumed by libvirt test code that parses host CPU/memory topology fixtures (exact parser not shown in this item).

**Integration role in test suite**
- Acts as one node-specific input within `linux-test3/node/node4/`, likely combined with sibling node/cpu fixtures to emulate a multi-node host.
- Verifies parser correctness for:
  - Node prefix handling (`Node 4 ...`)
  - Mixed unit formatting (`kB` vs unitless hugepage counts)
  - Presence of optional/zero-valued counters.

**Risks / fragility**
- Tight coupling to exact kernel field labels/order; parser changes or kernel format drift can break fixture-based tests.
- Contains derived-like field `MemUsed`; if parser recomputes from other fields, inconsistent assumptions may cause false failures.
- All hugepage and dirty/writeback values are zero, so non-zero-path behavior is not exercised by this file alone.

**Study notes**
- Numeric profile indicates a mostly idle 64 GiB NUMA node with low anonymous/file activity.
- Good fixture for “normal/clean state” parsing; pair with other fixtures containing pressure, hugepages, or writeback to cover edge cases.

