# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/thread_siblings_list

Source group: `group-032168-d18fb5e47dab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/cluster_cpus_list`
- **Purpose:** Test fixture for Linux CPU topology sysfs value representing CPUs in the same **cluster** as `cpu2`.
- **Value:** `2-3` (cluster contains CPUs 2 and 3).
- **Important symbols/config:** Range-list syntax (`N-M`) used by kernel cpulist format.
- **Dependencies:** Must align with `cluster_id`, `thread_siblings_list`, and other per-CPU topology files in this fixture tree.
- **Integration role:** Exercises libvirt host CPU topology parsing when cluster-level data exists.
- **Risks:** Off-by-one/range parsing bugs; inconsistency with sibling files can invalidate fixture semantics.
- **Study notes:** Compare with `cpu3` in same dataset to confirm bidirectional cluster membership expectations.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu2`.
- **Value:** `1`.
- **Important symbols/config:** Numeric cluster ID, expected to group CPUs sharing `cluster_cpus_list`.
- **Dependencies:** Should match IDs used by other CPUs in `2-3` set.
- **Integration role:** Validates that libvirt can ingest cluster IDs (not just socket/core/thread fields).
- **Risks:** Assuming cluster IDs are contiguous or start at 0 could break on real hardware.
- **Study notes:** Check whether test logic treats cluster ID as opaque token vs ordered index.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/core_cpus_list`
- **Purpose:** CPUs in the same core as `cpu2`.
- **Value:** `2-3`.
- **Important symbols/config:** cpulist range syntax.
- **Dependencies:** Should be consistent with `core_id=1` and `thread_siblings_list=2-3`.
- **Integration role:** Confirms core-level grouping, likely SMT siblings under one core.
- **Risks:** Misinterpreting `core_cpus_list` as all cores in package instead of this core’s CPUs.
- **Study notes:** In this fixture, core grouping and cluster grouping are identical for `cpu2`; useful edge case.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/core_id`
- **Purpose:** Core identifier for `cpu2`.
- **Value:** `1`.
- **Important symbols/config:** Numeric per-package core ID.
- **Dependencies:** Must align with `core_cpus_list`.
- **Integration role:** Used by topology builders to map thread->core hierarchy.
- **Risks:** Treating core IDs as globally unique across packages can cause merge errors.
- **Study notes:** Verify whether fixture includes duplicate `core_id` across different packages (common on multi-socket hosts).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/core_siblings_list`
- **Purpose:** CPUs sharing the same physical package as `cpu2` (Linux naming legacy).
- **Value:** `0-3`.
- **Important symbols/config:** Full package cpulist.
- **Dependencies:** Should match `package_cpus_list` in this dataset.
- **Integration role:** Backward-compatible source for socket membership in parsers.
- **Risks:** Confusion between `core_siblings_list` (package scope) and `thread_siblings_list` (core/thread scope).
- **Study notes:** Presence of both fields helps test parser precedence/normalization behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/package_cpus_list`
- **Purpose:** Explicit package-level CPU membership for `cpu2`.
- **Value:** `0-3`.
- **Important symbols/config:** cpulist format for socket/package set.
- **Dependencies:** Should be coherent with `physical_package_id=36` and `core_siblings_list`.
- **Integration role:** Tests modern topology attribute handling for socket grouping.
- **Risks:** Parsers assuming package IDs imply dense CPU numbering may fail on sparse systems.
- **Study notes:** Compare with other CPUs to ensure all in package 36 report same list.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/physical_package_id`
- **Purpose:** Socket/package identifier for `cpu2`.
- **Value:** `36`.
- **Important symbols/config:** Non-trivial package ID (not 0/1), likely intentional.
- **Dependencies:** Must pair with package-wide lists (`0-3`) and other CPUs in same socket.
- **Integration role:** Guards against code that assumes low/contiguous package IDs.
- **Risks:** Integer parsing assumptions, accidental normalization to index order.
- **Study notes:** This value is a strong fixture signal that IDs are opaque hardware-provided labels.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu2/topology/thread_siblings_list`
- **Purpose:** SMT thread siblings for `cpu2`.
- **Value:** `2-3`.
- **Important symbols/config:** cpulist syntax for logical CPUs sharing one core.
- **Dependencies:** Must stay consistent with `core_cpus_list` for this fixture.
- **Integration role:** Validates thread topology extraction and vCPU pinning-relevant metadata.
- **Risks:** Incorrectly treating sibling list as ordered priority instead of membership set.
- **Study notes:** Here thread siblings equal core CPUs, indicating 2-way SMT on core ID 1.

