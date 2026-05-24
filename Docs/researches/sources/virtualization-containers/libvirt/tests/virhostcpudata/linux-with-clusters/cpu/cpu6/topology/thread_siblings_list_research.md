# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/thread_siblings_list

Source group: `group-032172-2631aeff0715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/cluster_cpus_list`
- **Purpose:** Test-fixture snapshot of Linux CPU topology for CPU 6, listing CPUs in the same cluster.
- **Important symbol/config:** Value `6-7` (cluster contains logical CPUs 6 and 7).
- **Dependencies:** Must align with `cluster_id` and related sibling/core list files in the same `cpu6/topology` directory.
- **Integration role:** Used by libvirt host-CPU parsing tests (`virhostcpudata`) to validate cluster-aware topology handling.
- **Risks:** Inconsistent ranges across topology files can cause false test failures or mask parser bugs.
- **Study notes:** Here cluster membership matches thread/core lists (`6-7`), suggesting a 2-thread unit in one cluster.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/cluster_id`
- **Purpose:** Provides cluster identifier for CPU 6 in the fixture.
- **Important symbol/config:** Value `257`.
- **Dependencies:** Should correspond with all CPUs listed in `cluster_cpus_list` sharing the same cluster ID.
- **Integration role:** Lets tests verify libvirt maps nontrivial cluster IDs (not small sequential IDs).
- **Risks:** If ID uniqueness/consistency is broken across fixture CPUs, cluster grouping logic may be tested incorrectly.
- **Study notes:** `257` equals `core_id` here, which may reflect architecture/kernel behavior in this dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/core_cpus_list`
- **Purpose:** Lists logical CPUs belonging to CPU 6’s core.
- **Important symbol/config:** Value `6-7`.
- **Dependencies:** Must be coherent with `core_id` and `thread_siblings_list`.
- **Integration role:** Validates core-to-thread mapping in libvirt’s topology ingestion.
- **Risks:** Divergence from `thread_siblings_list` in fixture data would create ambiguous expectations in tests.
- **Study notes:** Same range as thread siblings implies SMT pair on one core.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/core_id`
- **Purpose:** Core identifier for CPU 6 in the fixture.
- **Important symbol/config:** Value `257`.
- **Dependencies:** Should match ID used by CPU 7 if both are same core per `core_cpus_list`.
- **Integration role:** Supports assertions on core grouping independent of CPU numbering.
- **Risks:** Non-matching core IDs across listed core CPUs would invalidate fixture semantics.
- **Study notes:** Equal to `cluster_id` in this case; tests may intentionally capture platforms where these domains coincide.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/core_siblings_list`
- **Purpose:** Lists CPUs sharing higher-level core/package sibling domain with CPU 6.
- **Important symbol/config:** Value `4-7`.
- **Dependencies:** Should be consistent with `package_cpus_list` and `physical_package_id`.
- **Integration role:** Exercises libvirt parsing of broader sibling masks beyond immediate SMT pair.
- **Risks:** Misaligned sibling masks can mislead scheduler/topology logic in tests.
- **Study notes:** Domain is larger than thread/core pair (`6-7`), indicating a wider grouping (likely multiple cores in same package scope).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/package_cpus_list`
- **Purpose:** Enumerates logical CPUs in CPU 6’s physical package.
- **Important symbol/config:** Value `4-7`.
- **Dependencies:** Must correspond to CPUs sharing `physical_package_id`.
- **Integration role:** Confirms package-level topology parsing and mask handling in test pipeline.
- **Risks:** If package list and package ID mapping disagree, package topology tests become unreliable.
- **Study notes:** Same as `core_siblings_list` here, so this fixture models a small package subset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/physical_package_id`
- **Purpose:** Physical socket/package identifier for CPU 6.
- **Important symbol/config:** Value `3180`.
- **Dependencies:** Should match other CPUs listed in `package_cpus_list`.
- **Integration role:** Tests that libvirt handles large/non-contiguous package IDs from sysfs.
- **Risks:** Assumptions that package IDs are dense or small would fail against this fixture.
- **Study notes:** High numeric ID is useful for catching implicit normalization bugs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu6/topology/thread_siblings_list`
- **Purpose:** Lists SMT thread siblings for CPU 6.
- **Important symbol/config:** Value `6-7`.
- **Dependencies:** Should match `core_cpus_list` in this fixture and align with `core_id`.
- **Integration role:** Critical for validating thread sibling detection in libvirt CPU topology logic.
- **Risks:** Incorrect sibling masks can affect vCPU pinning/topology decisions under test.
- **Study notes:** Clear 2-thread sibling pair; useful baseline for cluster-aware plus SMT-aware parsing.

