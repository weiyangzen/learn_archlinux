# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node1/meminfo

Source group: `group-032158-3cfbc72a9740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/node/node1/meminfo`

### Purpose
Static NUMA-node memory fixture (Node 1) used by libvirt test data (`virhostcpudata/linux-test8`) to emulate Linux node-level `meminfo` input for parser/host-capability tests.

### Important symbols / configuration
- Field format: `Node 1 <Key>: <value> kB` (or integer for hugepage counters).
- Capacity profile:
  - `MemTotal: 16777216 kB` (exactly 16 GiB)
  - `MemFree: 16315188 kB`
  - `MemUsed: 462028 kB`
- Activity/cache indicators:
  - `Active`, `Inactive`, `Active(anon)`, `Active(file)`, `FilePages`, `AnonPages`, `Slab`, `SReclaimable`, `SUnreclaim`.
- Hugepage state:
  - `HugePages_Total/Free/Surp: 0` (no hugepages configured in this fixture).

### Dependencies
- Depends on Linux kernel-style NUMA meminfo text layout and key names.
- Consumed by libvirt test parsing logic (not defined in this file), likely alongside sibling node/cpu fixtures in `linux-test8`.

### Integration role
Provides deterministic node-memory input so tests can validate extraction/normalization of per-node memory metrics without relying on live host state.

### Risks
- Parser brittleness if kernel formatting/field set changes (spacing, renamed keys, unit assumptions).
- Test overfitting to zero/non-zero pattern here (e.g., hugepages always zero, many counters near zero).
- Implied arithmetic assumptions may break if parser expects exact relationships not guaranteed on all systems.

### Study notes
- Internal consistency check in fixture: `MemFree + MemUsed = MemTotal`.
- Good sample for “mostly idle node” behavior (very high free memory, low active/inactive anon usage).
- Useful baseline to compare with other node fixtures in same test set for NUMA variation coverage.

