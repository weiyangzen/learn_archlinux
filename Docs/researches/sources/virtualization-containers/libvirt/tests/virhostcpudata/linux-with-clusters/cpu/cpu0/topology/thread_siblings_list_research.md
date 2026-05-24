# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/thread_siblings_list

Source group: `group-032166-fc28a93d5407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/cluster_cpus_list`
- **Purpose**: Test-fixture sysfs value for CPUs in `cpu0`’s cluster.
- **Important symbols/config**: `0-1` (Linux CPU-list range format).
- **Dependencies**: Must align with `cluster_id` and sibling topology files for the same fixture.
- **Integration role**: Exercises libvirt host CPU topology parsing for cluster-aware kernels.
- **Risks**: If parser mishandles range syntax (`N-M`), cluster membership will be wrong.
- **Study notes**: Compare with other `cpu*/topology/cluster_cpus_list` entries to confirm symmetric cluster mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/cluster_id`
- **Purpose**: Cluster identifier for logical CPU0 in fixture.
- **Important symbols/config**: `0`.
- **Dependencies**: Should be consistent with CPUs listed in `cluster_cpus_list`.
- **Integration role**: Lets tests validate cluster ID extraction, not just sibling masks.
- **Risks**: `0` is a common default; by itself it may not detect off-by-one ID bugs.
- **Study notes**: Validate that CPUs `0` and `1` share this ID while other CPUs differ (if intended by fixture).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/core_cpus_list`
- **Purpose**: CPUs belonging to CPU0’s core.
- **Important symbols/config**: `0-1`.
- **Dependencies**: Should align with `core_id` and likely `thread_siblings_list`.
- **Integration role**: Tests core-level grouping (especially SMT-aware interpretation).
- **Risks**: Here it matches thread siblings, which may reduce coverage for core-vs-thread distinction.
- **Study notes**: Check whether fixture intentionally models 2-thread SMT core.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/core_id`
- **Purpose**: Core identifier for CPU0.
- **Important symbols/config**: `0`.
- **Dependencies**: Must match expectations from `core_cpus_list`.
- **Integration role**: Validates extraction of per-CPU core IDs.
- **Risks**: Same numeric value as `cluster_id` may hide bugs that confuse these fields.
- **Study notes**: Confirm other cores use different `core_id` values within package.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/core_siblings_list`
- **Purpose**: Package-level sibling mask from CPU0 perspective.
- **Important symbols/config**: `0-3`.
- **Dependencies**: Should be compatible with `package_cpus_list` and `physical_package_id`.
- **Integration role**: Provides larger grouping than core/thread, used in socket/package topology logic.
- **Risks**: If code assumes `core_siblings_list` equals full package in all environments, portability issues can appear.
- **Study notes**: Verify whether all CPUs 0..3 report identical core siblings in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/package_cpus_list`
- **Purpose**: CPUs in the same physical package as CPU0.
- **Important symbols/config**: `0-3`.
- **Dependencies**: Tied to `physical_package_id`; should match package membership of peer CPUs.
- **Integration role**: Tests package/socket CPU-list parsing.
- **Risks**: Overlap with `core_siblings_list` may limit ability to catch semantic confusion between fields.
- **Study notes**: Useful fixture point for validating normalization of Linux CPU-list ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/physical_package_id`
- **Purpose**: Physical package (socket) ID for CPU0.
- **Important symbols/config**: `36` (non-zero, non-trivial ID).
- **Dependencies**: Must be consistent across CPUs in `package_cpus_list` (`0-3`).
- **Integration role**: Ensures parser handles arbitrary package IDs (not assuming 0-based contiguous IDs).
- **Risks**: Code that compresses/remaps IDs implicitly may break expected identity.
- **Study notes**: High-value test datum because unusual ID catches simplistic assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu0/topology/thread_siblings_list`
- **Purpose**: SMT thread sibling set for CPU0.
- **Important symbols/config**: `0-1`.
- **Dependencies**: Should align with `core_cpus_list` for SMT2 model.
- **Integration role**: Drives thread-topology detection in host capability probing tests.
- **Risks**: If parser conflates thread and core sibling files, this fixture may not expose it since both are `0-1`.
- **Study notes**: Cross-check with sibling data for CPU1 to confirm bidirectional thread pairing.

