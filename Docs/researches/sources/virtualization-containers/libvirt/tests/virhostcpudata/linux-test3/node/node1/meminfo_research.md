# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/node/node1/meminfo

Source group: `group-031912-ed36b73fdbc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/node/node1/meminfo`

### Purpose
Test fixture capturing NUMA **Node 1** memory stats in Linux `node*/meminfo` format. It is used as static input for libvirt test logic that parses host CPU/NUMA memory data.

### Important symbols / configuration
- Per-node key/value lines prefixed with `Node 1 ...`.
- Key memory fields:
  - `MemTotal: 67108864 kB` (64 GiB node capacity)
  - `MemFree: 65361692 kB`
  - `MemUsed: 1747172 kB`
- Activity/breakdown fields present: `Active`, `Inactive`, `AnonPages`, `FilePages`, `Slab`, `PageTables`, etc.
- Huge page counters are present and all zero:
  - `HugePages_Total`, `HugePages_Free`, `HugePages_Surp`
- Mixed value formats:
  - Most lines end with `kB`
  - HugePages lines are count-only (no `kB` suffix)

### Dependencies
- Depends on parser behavior matching Linux NUMA meminfo textual layout.
- Implicitly tied to kernel-exported field names and ordering conventions (though robust parsers should not require strict ordering).

### Integration role
- Part of `virhostcpudata/linux-test3/...` dataset, likely combined with sibling node/cpu topology fixtures to emulate a host for deterministic unit/integration tests.
- Provides a non-empty, realistic memory profile for node-level capability/accounting checks.

### Risks
- Parser fragility if code assumes:
  - all values have `kB` suffix (HugePages do not),
  - fixed field set/order across kernel versions.
- Fixture staleness if kernel field names evolve; tests may overfit this snapshot.
- Large numbers may expose integer-width assumptions in consumers.

### Study notes
- Internal consistency check: `MemFree + MemUsed = MemTotal` here, which is useful as a sanity baseline.
- Very low usage vs total memory gives a “mostly idle node” scenario.
- Good fixture for verifying optional/zero-value handling (`Dirty`, `Writeback`, hugepages all zero).

