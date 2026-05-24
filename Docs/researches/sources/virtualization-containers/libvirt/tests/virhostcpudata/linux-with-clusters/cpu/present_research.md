# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/present

Source group: `group-032165-8c6ac9d88ceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/online`

### Purpose
Fixture data representing Linux sysfs CPU *online* mask for a clustered host test case.  
Content `0-223` means CPUs 0 through 223 are online.

### Important symbols / configuration
- Value format: Linux CPU list/range syntax (`start-end`).
- Effective configuration encoded: full contiguous online set of 224 logical CPUs.

### Dependencies
- Consumed by libvirt test logic that parses host CPU masks from sysfs-like files.
- Semantics depend on Linux sysfs conventions for `/sys/devices/system/cpu/online`.

### Integration role
- Works with sibling fixture files (notably `present`) to model host CPU state.
- In this case, `online == present`, so test baseline is “no offline CPUs”.

### Risks
- Assumes stable numbering and contiguous CPU IDs; may miss parser bugs for sparse/non-contiguous masks.
- Large range may hide edge cases like hotplug gaps or partially online sockets/clusters.

### Study notes
- Useful as a “fully online” control case.
- Compare against fixtures with disjoint ranges to validate parser robustness.

---

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/present`

### Purpose
Fixture data representing Linux sysfs CPU *present* mask for the same clustered host scenario.  
Content `0-223` means CPUs 0 through 223 are physically/logically present to the kernel.

### Important symbols / configuration
- Same CPU list grammar (`0-223`).
- Encodes 224 present CPUs with contiguous IDs.

### Dependencies
- Consumed by host CPU discovery/parsing tests that read sysfs-style topology state.
- Semantics align with `/sys/devices/system/cpu/present` behavior on Linux.

### Integration role
- Paired with `online` to test consistency of host CPU dataset.
- Since both are identical here, fixture represents a non-degraded host state.

### Risks
- Does not exercise divergence between `present` and `online` (common in CPU hotplug scenarios).
- Limited coverage for irregular CPU ID maps.

### Study notes
- Treat as baseline fixture; derive differential test value by contrasting with cases where `present` is larger than `online`.


