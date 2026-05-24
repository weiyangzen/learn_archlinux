# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu16/topology/thread_siblings_list

Source group: `group-031054-3f4b9b769394`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu16/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs CPU topology: per-logical-CPU core identifier.
- **Key symbol/value:** `48` (core ID seen by `cpu16`).
- **Dependencies:** Consumed by libvirt host CPU topology parsing tests (`virhostcpudata` fixtures).
- **Integration role:** Helps verify libvirt handles non-trivial/sparse core numbering in deconfigured-CPU scenarios.
- **Risks:** Assuming core IDs are dense or start near logical CPU index can break mapping logic.
- **Study note:** Compare with `thread_siblings_list` to confirm whether this core has SMT siblings in this fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu16/topology/core_siblings_list`
- **Purpose:** Fixture for package-level sibling set (Linux `core_siblings_list` sysfs topology field).
- **Key symbol/value:** `16,24`.
- **Dependencies:** Parsed using Linux CPU-list grammar (comma/range semantics).
- **Integration role:** Validates libvirt cpulist parsing and package/topology reconstruction for `cpu16`.
- **Risks:** Misparsing comma-separated CPU lists or treating this as thread/core siblings instead of package siblings.
- **Study note:** Cross-check with `physical_package_id` to ensure sibling-set/package consistency in test expectations.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu16/topology/physical_package_id`
- **Purpose:** Fixture for socket/package assignment of `cpu16`.
- **Key symbol/value:** `0` (package/socket ID).
- **Dependencies:** Combined with sibling lists and core IDs in topology assembly.
- **Integration role:** Anchors `cpu16` to package 0 during host topology model construction in tests.
- **Risks:** Treating package IDs as globally stable/contiguous across systems; they are platform-provided identifiers.
- **Study note:** Use alongside `core_siblings_list` to verify package-scoped CPU grouping behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu16/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling set of `cpu16`.
- **Key symbol/value:** `16` (singleton list).
- **Dependencies:** Parsed as cpulist; correlated with `core_id` for core/thread topology inference.
- **Integration role:** Tests that libvirt accepts/handles cores with no additional SMT sibling entries.
- **Risks:** Code that assumes multi-entry SMT lists may incorrectly infer hyperthreading.
- **Study note:** Singleton `thread_siblings_list` is a useful edge case for deconfigured or SMT-disabled layouts.

