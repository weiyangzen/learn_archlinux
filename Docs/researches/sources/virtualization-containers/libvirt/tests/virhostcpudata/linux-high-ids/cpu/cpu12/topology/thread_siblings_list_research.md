# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu12/topology/thread_siblings_list

Source group: `group-031182-cf33a37b8ba8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu12/topology/core_id`

- **Purpose**: Test-fixture value for Linux CPU topology (`sysfs`-style) representing logical CPU `cpu12`’s core ID.
- **Important symbol/configuration**: `core_id = 6143` (very high numeric ID).
- **Dependencies**: Consumed with sibling/package topology files in the same `cpu12/topology/` directory; meaningful only in combination with `thread_siblings_list`, `core_siblings_list`, and `physical_package_id`.
- **Integration role**: Supports libvirt `virhostcpudata` tests for parsing large topology IDs without truncation/overflow assumptions.
- **Risks**: Code paths that assume small/contiguous core IDs may mis-handle this value.
- **Study notes**: `6143` aligns with a “high-IDs” stress case rather than realistic small lab hardware numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu12/topology/core_siblings_list`

- **Purpose**: Defines all logical CPUs in the same package/socket domain as `cpu12`.
- **Important symbol/configuration**: `core_siblings_list = 12-15`.
- **Dependencies**: Interpreted alongside `physical_package_id` and per-CPU topology for CPUs 12–15.
- **Integration role**: Verifies parser handling of Linux range-list syntax (`N-M`) and package-level affinity grouping.
- **Risks**: Off-by-one/range parsing bugs could incorrectly expand or omit siblings.
- **Study notes**: This indicates a package-local group of four logical CPUs in this fixture slice.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu12/topology/physical_package_id`

- **Purpose**: Encodes the socket/package ID for `cpu12`.
- **Important symbol/configuration**: `physical_package_id = 8191` (high package number).
- **Dependencies**: Must be coherent with `core_siblings_list` membership and other CPUs in the same synthetic package.
- **Integration role**: Exercises libvirt topology ingestion with very large package IDs.
- **Risks**: Integer-size/sign assumptions or normalization logic may collapse/distort high package IDs.
- **Study notes**: Combined with `core_id=6143`, this fixture stresses decoupling between core IDs and package IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu12/topology/thread_siblings_list`

- **Purpose**: Represents SMT thread siblings for `cpu12` (same physical core threads).
- **Important symbol/configuration**: `thread_siblings_list = 12-13`.
- **Dependencies**: Should align with `core_id` for CPUs 12 and 13, and be a subset of `core_siblings_list`.
- **Integration role**: Validates parser behavior for thread-level affinity and range-list decoding under high-ID test scenarios.
- **Risks**: Misinterpreting sibling scope (thread vs core/package) can break vCPU pinning/topology modeling.
- **Study notes**: Implies 2-way SMT for this core in the fixture (`cpu12` paired with `cpu13`).

