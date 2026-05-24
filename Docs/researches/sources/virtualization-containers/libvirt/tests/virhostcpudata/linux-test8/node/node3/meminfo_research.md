# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node3/meminfo

Source group: `group-032160-d3f7e5f44eea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node3/meminfo`

**Purpose**
- Static test fixture representing Linux NUMA node-local memory stats (`Node 3 ...`) for libvirt host CPU/data parsing tests.
- Provides deterministic input to validate parser behavior without depending on live `/sys` data.

**Important symbols / configuration signals**
- Per-node memory counters in `kB`: `MemTotal`, `MemFree`, `MemUsed`, `Active`, `Inactive`, `FilePages`, `AnonPages`, `Slab`, etc.
- Split activity fields with parentheses: `Active(anon)`, `Active(file)`, `Inactive(anon)`, `Inactive(file)`.
- Huge page counters are unitless integers: `HugePages_Total`, `HugePages_Free`, `HugePages_Surp` (all `0` here).
- Internal consistency check present in fixture: `MemFree + MemUsed = MemTotal` (16,226,124 + 551,092 = 16,777,216 kB).

**Dependencies**
- Implicitly tied to Linux node meminfo text format conventions (line prefixes like `Node 3`, colon-separated key/value, `kB` suffix on most fields).
- Consumed by libvirt test code in the `virhostcpudata` test suite (exact parser implementation is outside this file).

**Integration role**
- Acts as one node-specific sample (`node3`) within a multi-node test dataset (`linux-test8/node/...`).
- Helps verify that per-node stats are parsed correctly, including mixed key naming styles and zero-value fields.

**Risks / fragility**
- Parser brittleness if kernel output format changes (field additions, spacing shifts, key renames).
- Potential assumptions around unit handling (`kB` vs unitless HugePages fields).
- Could miss regressions if newer kernels expose extra fields not represented in this fixture.

**Study notes**
- Good fixture for validating:
  - key extraction with `Node <id>` prefixes,
  - parentheses in metric names,
  - zero-heavy sections (`Dirty`, `Writeback`, HugePages),
  - NUMA-node identity binding (`Node 3` on every line).

