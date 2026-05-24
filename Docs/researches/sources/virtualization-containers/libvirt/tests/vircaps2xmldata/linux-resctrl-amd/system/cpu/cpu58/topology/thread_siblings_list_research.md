# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/thread_siblings_list

Source group: `group-030436-eb0babb6001a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in `cpu58`’s cluster.
- **Key data:** `04000000,04000000` (same shape as core/thread sibling mask here).
- **Dependencies:** Linux sysfs CPU topology export format; paired with `cluster_cpus_list`.
- **Integration role:** Fixture input for libvirt capability parsing (`vircaps2xml`) on AMD test data.
- **Risks/study notes:** Hex-mask endianness/chunk ordering is easy to misread; validate against list form (`26,58`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the cluster.
- **Key data:** `26,58` (2 logical CPUs grouped with cpu58 at cluster granularity).
- **Dependencies:** Must match `cluster_cpus` bitmask.
- **Integration role:** Cross-check target for parser consistency (mask vs list).
- **Risks/study notes:** Divergence from mask file would indicate fixture corruption or parser assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/cluster_id`
- **Purpose:** Cluster identifier for cpu58.
- **Key data:** `65535` (commonly used sentinel-like value for “no meaningful cluster ID” on some systems).
- **Dependencies:** Kernel topology reporting behavior.
- **Integration role:** Tests whether libvirt handles non-normal/placeholder cluster IDs.
- **Risks/study notes:** Treat as platform-/kernel-dependent; avoid assuming contiguous cluster numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/core_cpus`
- **Purpose:** Hex cpumask of CPUs in same core as cpu58.
- **Key data:** `04000000,04000000`.
- **Dependencies:** Paired with `core_cpus_list`; tied to SMT topology.
- **Integration role:** Used to derive core-level sibling relationships in capabilities.
- **Risks/study notes:** Here it matches thread siblings, implying 2-way SMT pair mapping for this core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs.
- **Key data:** `26,58`.
- **Dependencies:** Must align with `core_cpus`.
- **Integration role:** Readable fixture for parser validation and expected XML topology.
- **Risks/study notes:** Confirms cpu58’s sibling thread is cpu26.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/core_id`
- **Purpose:** Numeric core ID containing cpu58.
- **Key data:** `26`.
- **Dependencies:** Combined with package/die IDs to form full topology coordinates.
- **Integration role:** Feeds libvirt’s `<topology>`/CPU mapping logic.
- **Risks/study notes:** Core IDs are not guaranteed globally unique across sockets on all systems; test code should scope correctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/core_siblings`
- **Purpose:** Hex cpumask for CPUs sharing package-level sibling domain.
- **Key data:** `ffff0000,ffff0000`.
- **Dependencies:** Paired with `core_siblings_list`.
- **Integration role:** Encodes broader locality used in capability synthesis.
- **Risks/study notes:** Large mask suggests socket-level grouping; parser must handle multiword masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/core_siblings_list`
- **Purpose:** List form of package-level sibling domain.
- **Key data:** `16-31,48-63`.
- **Dependencies:** Should match `core_siblings` and package files below.
- **Integration role:** Expected readable topology span for this logical CPU.
- **Risks/study notes:** Non-zero-based range indicates this fixture is a subset of full machine CPU space.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/die_cpus`
- **Purpose:** Hex cpumask for CPUs in same die.
- **Key data:** `0f000000,0f000000`.
- **Dependencies:** Paired with `die_cpus_list`; depends on die reporting support.
- **Integration role:** Tests die-level topology extraction in libvirt capabilities.
- **Risks/study notes:** Die support varies by kernel/arch; parsers must handle missing/partial die data elsewhere.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/die_cpus_list`
- **Purpose:** List form for die-local CPUs.
- **Key data:** `24-27,56-59`.
- **Dependencies:** Must match `die_cpus`.
- **Integration role:** Anchors expected die partitioning in test expectations.
- **Risks/study notes:** Useful to verify die segmentation is narrower than package but wider than core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/die_id`
- **Purpose:** Die identifier for cpu58.
- **Key data:** `7`.
- **Dependencies:** Interpreted with `physical_package_id`.
- **Integration role:** Helps construct hierarchical CPU topology in generated capabilities XML.
- **Risks/study notes:** Die ID namespace may be per-package or global depending on kernel conventions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/package_cpus`
- **Purpose:** Hex cpumask for CPUs in same physical package/socket.
- **Key data:** `ffff0000,ffff0000`.
- **Dependencies:** Mirrors `core_siblings` in this fixture; paired with list file.
- **Integration role:** Socket-level grouping consumed by capability generation.
- **Risks/study notes:** Equality with `core_siblings` suggests kernel’s sibling domain here effectively package-wide.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/package_cpus_list`
- **Purpose:** List form of same-package CPUs.
- **Key data:** `16-31,48-63`.
- **Dependencies:** Must align with `package_cpus`.
- **Integration role:** Human-readable expected socket membership.
- **Risks/study notes:** Important for validating NUMA/socket inference in higher layers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for cpu58.
- **Key data:** `1`.
- **Dependencies:** Correlated with package masks and sibling ranges.
- **Integration role:** Core attribute for host topology serialization in libvirt.
- **Risks/study notes:** Package IDs need not start at 0 or be contiguous in all environments.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/ppin`
- **Purpose:** Processor-internal identifier value as exposed by sysfs.
- **Key data:** `0x2b63d75919c401b`.
- **Dependencies:** Hardware/firmware support and kernel exposure.
- **Integration role:** Presence/format handling test for optional topology-adjacent identifiers.
- **Risks/study notes:** Sensitive/stable hardware ID; portability and privacy considerations if surfaced beyond tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/thread_siblings`
- **Purpose:** Hex cpumask for SMT thread siblings of cpu58.
- **Key data:** `04000000,04000000`.
- **Dependencies:** Paired with `thread_siblings_list`; reflects SMT configuration.
- **Integration role:** Drives thread/core topology correctness in generated capabilities.
- **Risks/study notes:** Same mask as `core_cpus` here, consistent with Linux reporting for SMT siblings per core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings.
- **Key data:** `26,58`.
- **Dependencies:** Must match `thread_siblings`.
- **Integration role:** Verifies parser reads sibling lists correctly and preserves CPU pairing.
- **Risks/study notes:** Confirms 2-thread sibling set; good sanity check against `core_id=26` and shared masks.

