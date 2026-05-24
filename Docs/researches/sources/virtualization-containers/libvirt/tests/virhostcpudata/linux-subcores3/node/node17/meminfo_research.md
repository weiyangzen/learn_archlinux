# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/node17/meminfo

Source group: `group-031800-ac14b85697a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/node17/meminfo`

**Purpose**
- Test fixture data for libvirt host CPU/topology tests (`virhostcpudata`) representing NUMA **Node 17** memory statistics on Linux.
- Provides deterministic input for parsers that consume `node*/meminfo`-style per-node metrics.

**Important symbols / configuration**
- All keys are prefixed with `Node 17`, matching NUMA-node meminfo format.
- Core capacity/use fields:
  - `MemTotal: 67108864 kB`
  - `MemFree: 66329280 kB`
  - `MemUsed: 779584 kB` (internally consistent with `MemTotal - MemFree`)
- Activity/file/anon split fields: `Active`, `Inactive`, `Active(anon)`, `Inactive(anon)`, `Active(file)`, `Inactive(file)`.
- Kernel/memory-accounting fields: `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`.
- Hugepage counters are present and zeroed (`HugePages_Total/Free/Surp: 0`), useful for “feature present but unused” parsing paths.

**Dependencies**
- Depends on libvirt test code that reads and parses Linux NUMA meminfo fixtures from this directory layout.
- Implicit dependency on expected Linux textual format and `kB` units for most values.

**Integration role**
- One node-specific input among a larger multi-node dataset (`linux-subcores3`) used to validate host capability discovery and per-node accounting behavior.
- Likely participates in regression tests for parser correctness and stable handling of many meminfo keys, not runtime behavior.

**Risks**
- Format brittleness: parser may rely on exact label text, spacing, `Node <id>` prefix, and units.
- Kernel-version drift risk: real systems may add/remove fields; fixture may not cover future keys.
- Semantics risk in tests if logic assumes “realistic” distributions (this looks synthetic/minimal-load).

**Study notes**
- Good fixture for validating:
  - Prefix-aware key parsing (`Node 17 ...`).
  - Numeric extraction with mixed field types (kB vs plain counters).
  - Zero-value handling (`Dirty`, `Writeback`, hugepages).
- Cross-checking this file with sibling `node*/meminfo` files is important to understand whether tests assert per-node variation or only parser robustness.

