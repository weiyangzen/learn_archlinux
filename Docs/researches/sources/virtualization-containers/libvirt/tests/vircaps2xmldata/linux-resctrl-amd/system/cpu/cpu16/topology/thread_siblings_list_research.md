# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/thread_siblings_list

Source group: `group-030114-35c4473971de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/cluster_cpus`
- **Purpose:** Hex cpumask snapshot for `cpu16`’s cluster membership in the mocked Linux sysfs topology tree.
- **Important value:** `00010000,00010000` (matches list-form file as CPUs `16,48`).
- **Dependencies/Integration:** Parsed together with `cluster_cpus_list` by libvirt test input readers; consistency across mask/list forms is important.
- **Risks/Study notes:** `cluster_id` is unset-style (`65535`), so this mask may behave like a fallback/per-core grouping rather than a real hardware cluster model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list equivalent of `cluster_cpus`.
- **Important value:** `16,48`.
- **Dependencies/Integration:** Cross-validates cpumask decoding logic in topology ingestion tests.
- **Risks/Study notes:** If mask and list diverge, tests can pass/fail for the wrong reason depending on which representation parser prefers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu16`.
- **Important value:** `65535` (commonly used as “no valid cluster id” sentinel).
- **Dependencies/Integration:** Affects whether higher-level capability XML emits/uses cluster topology.
- **Risks/Study notes:** Sentinel handling is a key edge case; code must avoid treating `65535` as a normal cluster index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/core_cpus`
- **Purpose:** Hex cpumask for CPUs sharing the same core context as `cpu16`.
- **Important value:** `00010000,00010000` (same pair as thread/cluster list).
- **Dependencies/Integration:** Should align with `core_cpus_list`, `thread_siblings`, and `thread_siblings_list` in this SMT layout.
- **Risks/Study notes:** Equal core/thread masks imply 2-way SMT pairing model in fixture; parser assumptions about distinct files should still hold.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/core_cpus_list`
- **Purpose:** List-form core cpuset for `cpu16`.
- **Important value:** `16,48`.
- **Dependencies/Integration:** Used in tests validating list parsing and CPU set serialization into capabilities XML.
- **Risks/Study notes:** Useful checkpoint when debugging logical CPU numbering across sockets/NUMA domains.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/core_id`
- **Purpose:** Core index within package/die scope.
- **Important value:** `0`.
- **Dependencies/Integration:** Combined with `physical_package_id` and sibling masks to reconstruct hierarchical topology.
- **Risks/Study notes:** `core_id` is local, not globally unique; consumers must scope it correctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/core_siblings`
- **Purpose:** Hex cpumask of CPUs in the same package/socket domain as `cpu16`.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/Integration:** Should match `package_cpus`; drives socket-level topology in generated capability data.
- **Risks/Study notes:** Broad sibling mask is easy to misread if bit ordering assumptions are wrong; list form is authoritative cross-check.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/core_siblings_list`
- **Purpose:** List-form package/socket sibling set.
- **Important value:** `16-31,48-63`.
- **Dependencies/Integration:** Aligns with `core_siblings` and `package_cpus_list`; verifies parser handling of ranges + discontiguous segments.
- **Risks/Study notes:** Discontinuous ranges suggest multi-node numbering; good fixture for non-contiguous cpuset serialization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/die_cpus`
- **Purpose:** Hex cpumask for same die as `cpu16`.
- **Important value:** `000f0000,000f0000`.
- **Dependencies/Integration:** Must correspond to `die_cpus_list`; used to validate die-level topology support.
- **Risks/Study notes:** Die granularity introduces another hierarchy layer; easy place for off-by-one or mask-width bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important value:** `16-19,48-51`.
- **Dependencies/Integration:** Combined with `die_id` to map CPU-to-die relationships in mock host capabilities.
- **Risks/Study notes:** Smaller subset than package siblings is expected; helps detect accidental collapse of die vs socket scopes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/die_id`
- **Purpose:** Die identifier for `cpu16`.
- **Important value:** `4`.
- **Dependencies/Integration:** Used with `die_cpus*` to test stable die indexing in output XML.
- **Risks/Study notes:** Die ID semantics can vary by kernel/arch; fixture pins one concrete AMD layout for regression coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/package_cpus`
- **Purpose:** Hex cpumask for all CPUs in the same physical package.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/Integration:** Mirrors `core_siblings`; supports package-level capability derivation.
- **Risks/Study notes:** Redundancy with `core_siblings` is intentional in Linux topology files; readers should not assume unique information per file.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/package_cpus_list`
- **Purpose:** List-form package cpuset.
- **Important value:** `16-31,48-63`.
- **Dependencies/Integration:** Cross-check for `package_cpus` decoding and range handling.
- **Risks/Study notes:** Important for verifying that generated XML preserves discontinuous package CPU numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/physical_package_id`
- **Purpose:** Socket/package index for `cpu16`.
- **Important value:** `1`.
- **Dependencies/Integration:** Primary key for socket grouping in libvirt capability conversion.
- **Risks/Study notes:** Must be interpreted with sibling masks; ID alone cannot define package extent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/ppin`
- **Purpose:** Processor package identifier value from sysfs fixture.
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies/Integration:** May be consumed conditionally (feature/permission dependent in real systems); included here as stable test data.
- **Risks/Study notes:** PPIN can be absent or privileged on real hosts; parser should treat it as optional metadata, not required topology structure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/thread_siblings`
- **Purpose:** Hex cpumask for SMT thread siblings of `cpu16`.
- **Important value:** `00010000,00010000`.
- **Dependencies/Integration:** Should match `thread_siblings_list` and core-level pairing expectations.
- **Risks/Study notes:** Confirms 2-thread sibling relationship (`16` with `48`) in this fixture; useful for SMT parsing regressions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu16/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important value:** `16,48`.
- **Dependencies/Integration:** Used by list-based parsers and compared against hex-mask interpretation.
- **Risks/Study notes:** This is a critical sanity anchor: if SMT interpretation changes, this file will expose mismatch quickly.

