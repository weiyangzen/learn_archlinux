# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/distance

Source group: `group-030026-427a3a83df6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/cpulist`

- **Purpose**
  - Encodes the CPU affinity membership for NUMA `node0` in test fixture data; `0-23` means CPUs 0 through 23 belong to this node.

- **Important symbols/configuration**
  - Value format: Linux-style CPU range list (`0-23`), typically parsed as an inclusive range.
  - Implies a 24-CPU set for this NUMA node in the mocked topology.

- **Dependencies**
  - Depends on parser logic that understands kernel/sysfs cpulist syntax.
  - Semantically tied to sibling node files (e.g., `distance`) under the same mocked `system/node/node0` tree.

- **Integration role**
  - Feeds libvirt test input for capability/topology conversion (`vircaps2xmldata`), affecting generated NUMA/cpu topology XML expectations.

- **Risks**
  - Off-by-one or parser bugs if range parsing is incorrect.
  - Fixture drift risk if other node data (other nodes’ cpulists or distances) is changed without updating expectations.

- **Study notes**
  - Verify how libvirt test code normalizes cpulist ranges and whether ordering/canonicalization is enforced in expected XML.
  - Cross-check this node’s CPU count against any sibling node fixtures to ensure complete non-overlapping coverage.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/distance`

- **Purpose**
  - Provides NUMA distance matrix row data for `node0`; `10 20` indicates local distance `10` and remote distance `20` (likely for a 2-node setup).

- **Important symbols/configuration**
  - Two integer latency-cost values in one row.
  - Conventional NUMA semantics: lower is “closer”; local node distance commonly `10`.

- **Dependencies**
  - Depends on consistent node indexing/order across the mock tree.
  - Interacts with NUMA/HMAT parsing logic used during capability extraction in tests.

- **Integration role**
  - Influences generated topology/NUMA distance representation in conversion tests; validates that libvirt preserves distance relationships from sysfs-like input.

- **Risks**
  - Misinterpreting row/column node order can silently produce wrong topology semantics.
  - Incomplete fixture context (missing other nodes’ `distance` rows) can hide asymmetry or consistency issues.

- **Study notes**
  - Confirm parser expectation: full matrix vs per-node row files.
  - Check whether tests assert symmetry (`d(i,j) == d(j,i)`) or only consume provided values verbatim.

