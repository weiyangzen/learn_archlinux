# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/node/node0/cpulist

Source group: `group-032175-ecf9c4db625b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/node/node0/cpulist`

**Purpose**  
Represents the Linux node CPU list fixture for `node0` in libvirt host CPU data tests. The content `0-3` indicates CPUs 0 through 3 are assigned/visible for this node.

**Important symbols / configuration**  
- Raw value: `0-3`
- Semantics: standard Linux cpulist range notation (inclusive range).
- Implied CPU set: `{0,1,2,3}`

**Dependencies**  
- Consumed by test logic that parses Linux cpulist-style files.
- Depends on parser support for range expressions (not just comma-separated single IDs).

**Integration role**  
- Acts as ground-truth input in the `linux-with-clusters` test dataset.
- Likely paired with sibling topology fixtures to validate NUMA/cluster-aware CPU mapping behavior.

**Risks / edge cases**  
- Off-by-one parsing bugs (treating range end as exclusive).
- Parser regressions if code assumes comma-delimited lists only.
- Fixture is minimal; does not exercise mixed formats like `0-1,4,6-7`.

**Study notes**  
- Use this fixture to verify canonical range expansion behavior first.
- Compare with other cpulist fixtures (if present) to understand cluster/node distribution expectations across the full test matrix.

