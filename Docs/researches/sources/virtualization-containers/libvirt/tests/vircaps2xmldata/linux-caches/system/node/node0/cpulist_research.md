# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/node/node0/cpulist

Source group: `group-029903-c9840cfa232a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/node/node0/cpulist`

- **Purpose**: Test fixture representing NUMA node 0 CPU membership in Linux `cpulist` format.
- **Important symbols/configuration**: Value `0-7` encodes a contiguous CPU range (8 logical CPUs) assigned to node 0.
- **Dependencies**: Consumed by libvirt test code that emulates/parses sysfs topology data for `vircaps2xml` conversion.
- **Integration role**: Provides deterministic node-to-CPU mapping input so generated capabilities XML can be compared against expected output.
- **Risks**:  
  - Parser assumptions about range syntax (e.g., only `start-end`, no commas/mixed lists).  
  - Topology fixture may become unrepresentative of newer heterogeneous CPU layouts.
- **Study notes**: Verify how this range is expanded in parser logic and where it appears in expected XML (CPU count, NUMA cell CPU mask/list).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/node/node0/meminfo`

- **Purpose**: Fixture for per-NUMA-node memory statistics, modeled after Linux node meminfo output.
- **Important symbols/configuration**:  
  - Core capacity fields: `MemTotal`, `MemFree`, `MemUsed` (kB).  
  - Activity split: `Active/Inactive`, anon vs file-backed variants.  
  - Kernel memory: `Slab`, `SReclaimable`, `SUnreclaim`, `KernelStack`, `PageTables`.  
  - Huge page state: `HugePages_Total/Free/Surp = 0`; `AnonHugePages` non-zero.  
- **Dependencies**: Parsed by libvirt test path that reads node-level memory info and feeds capability/cache/topology XML generation.
- **Integration role**: Supplies realistic numeric memory profile for node 0 in the `linux-caches` scenario, enabling stable regression checks of parsing/serialization behavior.
- **Risks**:  
  - Tight coupling to exact Linux field names/order; kernel output evolution can break strict parsers/tests.  
  - Unit handling risk (`kB` suffix) if parser normalizes sizes differently.  
  - Zero hugepage counts may under-test branches for configured hugepages.
- **Study notes**: Confirm which fields are actually consumed vs ignored by libvirt; cross-check parser expectations for optional fields and numeric conversions.

