# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/possible

Source group: `group-031796-c0fa52d66379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/online`

### Purpose
Test fixture representing Linux sysfs-style online CPU list for a host scenario (`linux-subcores3`) in libvirt CPU-host-data tests.

### Important symbols / configuration
- Content: `0-1,16-17`
- Uses Linux CPU range-list syntax:
  - `0-1` => CPUs 0 and 1 online
  - `16-17` => CPUs 16 and 17 online
- Implies sparse online CPUs (not a contiguous block from 0 upward).

### Dependencies
- Depends on parser logic that understands kernel CPU list format (comma-separated ranges).
- Interpreted together with sibling fixture files (especially `possible`) under the same node directory.

### Integration role
- Feeds `virhostcpudata` test inputs to validate host CPU topology/capacity handling when only a subset of possible CPUs is online.
- Likely exercises behavior for subcore/topology edge cases (based on `linux-subcores3` fixture name).

### Risks
- Parser bugs with disjoint ranges could miscount online CPUs.
- Assumptions that online CPUs are contiguous or low-index-only would fail on this fixture.

### Study notes
- Keep in mind distinction:
  - `online` = currently enabled CPUs
  - `possible` = CPU IDs kernel can potentially expose


## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/node/possible`

### Purpose
Companion test fixture for the full set of possible CPU IDs in the same host scenario.

### Important symbols / configuration
- Content: `0-255`
- Declares 256 possible CPUs (IDs 0 through 255) in Linux range-list syntax.

### Dependencies
- Parsed by the same CPU-list parsing path as `online`.
- Semantically paired with `online` to compute availability vs capacity.

### Integration role
- Establishes upper CPU ID space/capacity baseline for the test case.
- Combined with `online` (`0-1,16-17`) it creates a strong sparse-online scenario: many possible CPUs, very few active.

### Risks
- Off-by-one handling of end range (`255`) could under/over-count possible CPUs.
- Width assumptions (e.g., small CPU counts) may break with large possible ranges.

### Study notes
- This pair is useful for testing:
  - cardinality correctness (`possible` count vs `online` count),
  - bitmap/range conversion correctness,
  - behavior when online CPUs are non-contiguous and far apart.

