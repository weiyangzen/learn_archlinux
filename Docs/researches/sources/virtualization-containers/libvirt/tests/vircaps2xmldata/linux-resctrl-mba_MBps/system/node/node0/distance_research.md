# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node0/distance

Source group: `group-030864-937ffe05e948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node0/cpulist`

- **Purpose**: Test-fixture CPU membership list for NUMA `node0` in a synthetic `sysfs`-like tree used by `vircaps2xmldata` tests.
- **Important symbols/config**:
  - `0,2,4,...,46` indicates only even logical CPU IDs are assigned to this node.
  - Range covers 24 CPUs total.
- **Dependencies**:
  - Must stay consistent with sibling topology files, especially [`cpumap`](#/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node0/cpumap) and any global CPU count fixtures in the same test dataset.
- **Integration role**:
  - Parsed by capability/topology probing code during test execution to validate NUMA/CPU mapping emitted into XML.
- **Risks**:
  - Mismatch with `cpumap` bitmask or expected CPU totals can cause subtle topology assertion failures.
  - Sparse/even-only layout may expose parser assumptions (good for robustness, risky if parser incorrectly expects contiguous IDs).
- **Study notes**:
  - Verify parser behavior for comma-separated explicit IDs (vs ranged forms like `0-46`).
  - Confirm expected node CPU cardinality in test expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node0/cpumap`

- **Purpose**: Bitmask-style CPU map fixture for `node0`, complementing `cpulist`.
- **Important symbols/config**:
  - Value: `5555,55555555` (hex nibble pattern `0101` repeated), which aligns with alternating CPUs set.
- **Dependencies**:
  - Should encode the same CPU membership as [`cpulist`](#/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node0/cpulist).
  - Interpretation depends on libvirt test parser’s expected endian/nibble ordering for sysfs node `cpumap`.
- **Integration role**:
  - Provides an alternate kernel-style representation for NUMA node CPU affinity; tests may cross-check both representations.
- **Risks**:
  - Bit-order misunderstandings are a common failure source (LSB/MSB and chunk ordering).
  - Formatting differences (commas, segment width) can break strict parsers.
- **Study notes**:
  - Cross-derive set bits from `cpumap` and compare against `cpulist` to ensure fixture integrity.
  - Check whether parser normalizes case/width and comma-separated chunks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/node/node0/distance`

- **Purpose**: NUMA distance matrix row fixture for `node0`.
- **Important symbols/config**:
  - `10 21` likely means:
    - Local distance to node0: `10`
    - Remote distance to another node (likely node1): `21`
- **Dependencies**:
  - Requires corresponding node count and peer-node distance rows elsewhere in the same fixture tree.
- **Integration role**:
  - Used by topology/capabilities parsing to construct NUMA latency relationships in generated XML.
- **Risks**:
  - If peer rows are inconsistent/asymmetric beyond expected policy, tests may fail or mask real parser issues.
  - Wrong column count vs node count can invalidate fixture semantics.
- **Study notes**:
  - Validate matrix dimensionality across all `node*/distance` files in this dataset.
  - Confirm expected handling of non-uniform distances (local vs remote).

