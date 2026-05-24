# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu25/topology/thread_siblings_list

Source group: `group-030184-012cf2236502`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus` — `.../cpu25/topology/cluster_cpus`
- **Purpose:** Hex CPU mask for CPUs in the same cluster as logical CPU 25.
- **Key value:** `02000000,02000000` encodes CPUs `25` and `57` (one bit in each 32-bit word).
- **Dependencies/integration:** Should match `cluster_cpus_list`; consumed by libvirt fixture readers used by `vircaps2xml`/`virresctrl` tests.
- **Risks/study notes:** Here it is identical to core/thread masks, so this dataset models no extra cluster granularity.

### `cluster_cpus_list` — `.../cpu25/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list.
- **Key value:** `25,57` (SMT pair for this logical CPU in this fixture).
- **Dependencies/integration:** Cross-check target for `cluster_cpus` bitmask parsing.
- **Risks/study notes:** Parser bugs often show up as mask/list mismatches; this file helps catch that.

### `cluster_id` — `.../cpu25/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for this CPU.
- **Key value:** `65535` (appears consistently in nearby CPUs in this fixture set).
- **Dependencies/integration:** Used with `cluster_*` files to derive cluster topology.
- **Risks/study notes:** Likely sentinel/non-applicable value in this synthetic environment; code must not over-interpret it as a real dense cluster index.

### `core_cpus` — `.../cpu25/topology/core_cpus`
- **Purpose:** Hex mask of CPUs in the same core.
- **Key value:** `02000000,02000000` -> CPUs `25,57`.
- **Dependencies/integration:** Must align with `core_cpus_list`, `thread_siblings*` for SMT topology checks.
- **Risks/study notes:** Equality with thread siblings is expected on SMT systems; divergence would indicate unusual topology.

### `core_cpus_list` — `.../cpu25/topology/core_cpus_list`
- **Purpose:** Readable list of same-core logical CPUs.
- **Key value:** `25,57`.
- **Dependencies/integration:** Validation counterpart of `core_cpus`.
- **Risks/study notes:** Strong signal that CPU57 is sibling thread of CPU25.

### `core_id` — `.../cpu25/topology/core_id`
- **Purpose:** Core identifier within package/die context.
- **Key value:** `25` (and CPU57 in this fixture shares this core_id).
- **Dependencies/integration:** Combines with `thread_siblings*` to model SMT pairing.
- **Risks/study notes:** Core IDs are not guaranteed globally unique across packages on real systems; tests should scope correctly.

### `core_siblings` — `.../cpu25/topology/core_siblings`
- **Purpose:** Hex mask of CPUs in the same package-level sibling domain.
- **Key value:** `ffff0000,ffff0000` -> CPUs `16-31,48-63`.
- **Dependencies/integration:** Should match `core_siblings_list`; in this fixture equals `package_cpus`.
- **Risks/study notes:** Name can be confused with “same core”; here it represents a broader scheduling/socket domain.

### `core_siblings_list` — `.../cpu25/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings` domain.
- **Key value:** `16-31,48-63`.
- **Dependencies/integration:** Consistency check for mask decode logic.
- **Risks/study notes:** Range compression parsing (`16-31`) is a common edge case in topology parsers.

### `die_cpus` — `.../cpu25/topology/die_cpus`
- **Purpose:** Hex mask of CPUs in same die.
- **Key value:** `0f000000,0f000000` -> CPUs `24-27,56-59`.
- **Dependencies/integration:** Must align with `die_cpus_list` and `die_id`.
- **Risks/study notes:** Models a 4-core (8-thread) die slice in this package partition.

### `die_cpus_list` — `.../cpu25/topology/die_cpus_list`
- **Purpose:** Readable same-die CPU set.
- **Key value:** `24-27,56-59`.
- **Dependencies/integration:** Validation companion for `die_cpus`.
- **Risks/study notes:** Useful to verify libvirt preserves die boundaries, not just package boundaries.

### `die_id` — `.../cpu25/topology/die_id`
- **Purpose:** Die identifier for the CPU.
- **Key value:** `7`.
- **Dependencies/integration:** Interpreted with `die_cpus*` to group CPUs by die.
- **Risks/study notes:** IDs can be sparse/non-zero-based; code should not assume contiguous numbering.

### `package_cpus` — `.../cpu25/topology/package_cpus`
- **Purpose:** Hex mask of CPUs in same physical package.
- **Key value:** `ffff0000,ffff0000` -> `16-31,48-63`.
- **Dependencies/integration:** Should match `package_cpus_list`; compared with `physical_package_id`.
- **Risks/study notes:** In this fixture it equals `core_siblings`, which may not hold universally.

### `package_cpus_list` — `.../cpu25/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Key value:** `16-31,48-63`.
- **Dependencies/integration:** Human-readable cross-check for `package_cpus`.
- **Risks/study notes:** Confirms package split across two 32-CPU bitmask words.

### `physical_package_id` — `.../cpu25/topology/physical_package_id`
- **Purpose:** Socket/package index for this CPU.
- **Key value:** `1`.
- **Dependencies/integration:** Works with `package_cpus*` to map socket topology.
- **Risks/study notes:** Multi-socket assumptions in higher layers should rely on this plus masks, not either alone.

### `ppin` — `.../cpu25/topology/ppin`
- **Purpose:** Processor package identifier value exposed by kernel/sysfs.
- **Key value:** `0x2b63d75919c401b`.
- **Dependencies/integration:** Mostly identity/diagnostic data; not required for basic topology grouping.
- **Risks/study notes:** Potentially sensitive hardware identifier; avoid leaking in logs outside test fixtures.

### `thread_siblings` — `.../cpu25/topology/thread_siblings`
- **Purpose:** Hex mask of SMT thread siblings for this logical CPU.
- **Key value:** `02000000,02000000` -> `25,57`.
- **Dependencies/integration:** Should match `thread_siblings_list` and align with `core_cpus*`.
- **Risks/study notes:** Critical for validating hyperthread-awareness in CPU pinning/capability translation.

### `thread_siblings_list` — `.../cpu25/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list.
- **Key value:** `25,57`.
- **Dependencies/integration:** Used as a straightforward assertion target in fixture-driven parsing tests.
- **Risks/study notes:** Symmetry check is important: CPU57 should list `25,57` as well (it does in adjacent fixture data).

