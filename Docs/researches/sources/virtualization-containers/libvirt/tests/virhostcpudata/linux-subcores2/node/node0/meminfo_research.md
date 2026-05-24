# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/node0/meminfo

Source group: `group-031610-590b99c22cdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/node0/meminfo`

### Purpose
NUMA node-local memory snapshot fixture for libvirt test data (`virhostcpudata`), likely mirroring `/sys/devices/system/node/node0/meminfo` parsing behavior on Linux. It provides deterministic input for host CPU/memory topology tests.

### Important symbols / configuration
Key node-scoped counters present in this fixture:
- Capacity and utilization: `MemTotal`, `MemFree`, `MemUsed`
- Working-set activity: `Active`, `Inactive`, plus anon/file splits
- VM/page-cache-related fields: `FilePages`, `Mapped`, `AnonPages`, `Shmem`
- Write state: `Dirty`, `Writeback`, `WritebackTmp`
- Kernel memory: `KernelStack`, `PageTables`, `Slab`, `SReclaimable`, `SUnreclaim`
- Hugepage state: `HugePages_Total`, `HugePages_Free`, `HugePages_Surp`, `AnonHugePages`

Notable fixture values:
- Very large total memory (`67108864 kB`, ~64 GiB) with low used memory.
- Huge pages disabled (`HugePages_* = 0`, `AnonHugePages = 0`).
- Non-zero `Dirty` pages (`92992 kB`) may exercise parser handling of transient writeback-related stats.

### Dependencies
- Depends on Linux NUMA meminfo text format conventions (field names, spacing, units).
- Consumed by libvirt test code that parses host/node memory stats (exact parser file not shown in this work item).

### Integration role
Acts as a golden input in repository test fixtures for validating:
- Correct tokenization of `Node <id> <Field>:` lines
- Handling of mixed units/counters (kB vs count-only hugepage lines)
- Mapping per-node memory stats into libvirt internal host capability data

### Risks
- Format brittleness: parser tests may fail if kernel field names/order evolve.
- Synthetic consistency: `MemTotal`, `MemFree`, `MemUsed` are internally coherent here, but future manual edits could break arithmetic assumptions in tests.
- Coverage gap risk: fixture has no hugepages; code paths for non-zero hugepages may be untested by this specific file.

### Study notes
- This is fixture data, not executable logic; value is in understanding expected Linux meminfo schema.
- For parser robustness review, compare with other node fixtures (different nodes/kernel versions) and ensure optional/missing-field handling is tested.

