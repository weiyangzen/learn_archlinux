# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/thread_siblings_list

Source group: `group-030492-5fc9bf5df496`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/cluster_cpus`

- **Purpose:** Fixture for sysfs `cluster_cpus` of `cpu8` in a libvirt host-capabilities test dataset.
- **Important value:** `00000100,00000100` (cpumask form), matching CPUs `8` and `40`.
- **Dependencies/Integration:** Must stay consistent with `cluster_cpus_list`, `thread_siblings*`, and parser logic that accepts hex-mask-with-comma formatting.
- **Risks/Study notes:** `cluster_id` is `65535` (no cluster), so this mask behaves cluster-like but may effectively mirror SMT pairing on this AMD fixture.

### `cluster_cpus_list`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/cluster_cpus_list`

- **Purpose:** Human-readable list form of `cluster_cpus`.
- **Important value:** `8,40`.
- **Dependencies/Integration:** Should exactly correspond to `cluster_cpus` bitmask.
- **Risks/Study notes:** Any mismatch with mask form can cause test-fixture incoherence or parser edge-case failures.

### `cluster_id`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/cluster_id`

- **Purpose:** Topology cluster identifier for `cpu8`.
- **Important value:** `65535` (commonly used sentinel for “no valid cluster id”).
- **Dependencies/Integration:** Interpreted together with `cluster_cpus*`; affects whether libvirt exposes cluster topology.
- **Risks/Study notes:** Sentinel handling is parser-sensitive; tests should ensure this is treated as “absent/unsupported,” not a real cluster index.

### `core_cpus`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/core_cpus`

- **Purpose:** Cpumask for logical CPUs belonging to the same core as `cpu8`.
- **Important value:** `00000100,00000100` -> CPUs `8,40`.
- **Dependencies/Integration:** Must match `core_cpus_list`, `thread_siblings*` for SMT representation.
- **Risks/Study notes:** Encodes 2-thread SMT core; useful for validating libvirt’s thread/core extraction.

### `core_cpus_list`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/core_cpus_list`

- **Purpose:** List form of `core_cpus`.
- **Important value:** `8,40`.
- **Dependencies/Integration:** Mirrors mask file and supports parsers that prefer list syntax.
- **Risks/Study notes:** Good cross-check point for mask/list normalization in tests.

### `core_id`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/core_id`

- **Purpose:** Core identifier within package/topology namespace.
- **Important value:** `24`.
- **Dependencies/Integration:** Used with siblings/die/package files to reconstruct socket/core/thread hierarchy.
- **Risks/Study notes:** ID is not expected to equal CPU number; parsers must not assume contiguity or local indexing.

### `core_siblings`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/core_siblings`

- **Purpose:** Cpumask for CPUs in same package/socket as `cpu8` (Linux naming convention).
- **Important value:** `0000ffff,0000ffff` -> CPUs `0-15,32-47`.
- **Dependencies/Integration:** Must align with `core_siblings_list` and `package_cpus*`.
- **Risks/Study notes:** Highlights package-level scope, not core-level despite name; easy place for interpretation bugs.

### `core_siblings_list`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/core_siblings_list`

- **Purpose:** List form of package-level sibling mask.
- **Important value:** `0-15,32-47`.
- **Dependencies/Integration:** Equivalent to `core_siblings`; should match `package_cpus_list`.
- **Risks/Study notes:** Confirms a 32-thread package subset in this fixture.

### `die_cpus`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/die_cpus`

- **Purpose:** Cpumask for CPUs on same die as `cpu8`.
- **Important value:** `00000f00,00000f00` -> CPUs `8-11,40-43`.
- **Dependencies/Integration:** Coupled with `die_cpus_list` and `die_id`.
- **Risks/Study notes:** Encodes intermediate granularity (between core and package), useful for die-aware capability generation tests.

### `die_cpus_list`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/die_cpus_list`

- **Purpose:** List form of `die_cpus`.
- **Important value:** `8-11,40-43`.
- **Dependencies/Integration:** Must map 1:1 to `die_cpus`.
- **Risks/Study notes:** Range syntax tests parser handling of compact intervals.

### `die_id`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/die_id`

- **Purpose:** Die identifier for `cpu8`.
- **Important value:** `3`.
- **Dependencies/Integration:** Interpreted with `die_cpus*` and package membership.
- **Risks/Study notes:** Non-zero die ID validates that code does not hardcode single-die assumptions.

### `package_cpus`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/package_cpus`

- **Purpose:** Cpumask for CPUs in same physical package as `cpu8`.
- **Important value:** `0000ffff,0000ffff` -> `0-15,32-47`.
- **Dependencies/Integration:** Should match `package_cpus_list` and (in this fixture) `core_siblings*`.
- **Risks/Study notes:** Redundancy with `core_siblings` reflects Linux topology semantics; good consistency checkpoint.

### `package_cpus_list`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/package_cpus_list`

- **Purpose:** List form of package CPU membership.
- **Important value:** `0-15,32-47`.
- **Dependencies/Integration:** Equivalent to `package_cpus`.
- **Risks/Study notes:** Used by parsers/tests that avoid bitmask decoding.

### `physical_package_id`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/physical_package_id`

- **Purpose:** Socket/package numeric ID.
- **Important value:** `0`.
- **Dependencies/Integration:** Anchors package-level grouping across all CPUs in fixture.
- **Risks/Study notes:** Single-package ID may hide multi-socket edge cases; this file alone cannot test those.

### `ppin`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/ppin`

- **Purpose:** Processor/package identifier string from sysfs.
- **Important value:** `0x2b63d75919c4014`.
- **Dependencies/Integration:** May be ignored or passed through depending on libvirt capability path.
- **Risks/Study notes:** Potentially sensitive/host-specific in real systems; in fixtures it should remain stable to keep deterministic outputs.

### `thread_siblings`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/thread_siblings`

- **Purpose:** Cpumask for SMT thread siblings of `cpu8`.
- **Important value:** `00000100,00000100` -> `8,40`.
- **Dependencies/Integration:** Must align with `thread_siblings_list` and `core_cpus*`.
- **Risks/Study notes:** Critical for validating vCPU thread topology in generated capabilities.

### `thread_siblings_list`
File: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu8/topology/thread_siblings_list`

- **Purpose:** List form of SMT siblings.
- **Important value:** `8,40`.
- **Dependencies/Integration:** Text equivalent of `thread_siblings`.
- **Risks/Study notes:** Confirms 2-way SMT pairing; together with `core_id` helps test thread-to-core mapping logic.

