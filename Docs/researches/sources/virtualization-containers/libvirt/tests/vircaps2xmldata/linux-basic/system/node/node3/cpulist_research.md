# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/node/node3/cpulist

Source group: `group-029860-ba8ef5ececa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/node/node3/cpulist`

- **Purpose**
  - Sysfs-fixture input for NUMA node 3 CPU membership in libvirt tests.
  - Contains `12-15`, representing CPUs assigned to `node3` in range syntax.

- **Important symbols/configuration**
  - Value format is Linux-style CPU list text (`N-M` ranges), here exactly `12-15`.
  - This aligns with sibling fixtures:
    - `node0/cpulist = 0-3`
    - `node1/cpulist = 4-7`
    - `node2/cpulist = 8-11`
    - `node3/cpulist = 12-15`
  - Directory also includes `cpu12`, `cpu13`, `cpu14`, `cpu15` entries, matching the cpulist.

- **Dependencies**
  - Read by NUMA mock path logic in tests via `virFileReadValueString(... "%s/node/node%u/cpulist" ...)`.
  - Parsed through `virBitmapParseUnlimited(cpulist)` in `virNumaGetNodeCPUs` (`tests/virnumamock.c`).

- **Integration role**
  - Feeds mocked host NUMA topology for `vircaps2xmldata/linux-basic/system` capability-generation tests.
  - Contributes to deterministic host capability XML output by defining node-to-CPU bitmap mapping.

- **Risks**
  - Any mismatch between `cpulist` and `cpu*` fixture entries can create inconsistent topology behavior.
  - Malformed list syntax would fail bitmap parsing and can break NUMA-related test paths.
  - Off-by-one or overlap with other node cpulists would distort expected NUMA partitioning.

- **Study notes**
  - Empty `cpulist` is a distinct case in mock code (creates empty bitmap sized by max CPUs); this file intentionally exercises non-empty parse path.
  - This fixture is minimal by design: a single range string that validates range parsing and node CPU assignment integrity.

