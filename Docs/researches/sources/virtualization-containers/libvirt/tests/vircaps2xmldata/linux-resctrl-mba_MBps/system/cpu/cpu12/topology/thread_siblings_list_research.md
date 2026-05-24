# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/topology/thread_siblings_list

Source group: `group-030561-05c7aac7fbde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Test fixture for `/sys/devices/system/cpu/cpu12/topology/cluster_cpus` in libvirt `vircaps2xml` input data.
- **Important data:** `0010,00001000` (hex CPU mask) indicates CPU12’s cluster peer set.
- **Dependencies/integration:** Should match `cluster_cpus_list` for parser cross-checks.
- **Risks/study notes:** Hex-mask bit ordering is easy to misread; treat as kernel cpumask format, not decimal tokens.

### `cluster_cpus_list`
- **Purpose:** Human-readable companion to `cluster_cpus`.
- **Important data:** `12,36` indicates two logical CPUs in the same cluster scope for cpu12.
- **Dependencies/integration:** Must stay consistent with `cluster_cpus` and likely `thread_siblings_list`/`core_cpus_list` in this fixture.
- **Risks/study notes:** Sparse numbering pattern suggests synthetic or constrained test topology; avoid assuming contiguous CPU IDs.

### `cluster_id`
- **Purpose:** Cluster identifier for cpu12 topology.
- **Important data:** `22`.
- **Dependencies/integration:** Used with cluster masks/lists to reconstruct higher-level CPU grouping in capability conversion.
- **Risks/study notes:** ID is local topology metadata; do not assume global uniqueness across packages unless parser explicitly does so.

### `core_cpus`
- **Purpose:** cpumask of CPUs sharing the same core as cpu12.
- **Important data:** `0010,00001000`.
- **Dependencies/integration:** Expected to align with `core_cpus_list` and `thread_siblings`.
- **Risks/study notes:** Same value as cluster/thread masks here implies cluster granularity equals core+SMT pair in this dataset.

### `core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important data:** `12,36`.
- **Dependencies/integration:** Parsed alongside `core_id` to model per-core threading in vircaps conversion tests.
- **Risks/study notes:** Confirms two-thread sibling relationship for this logical CPU entry.

### `core_id`
- **Purpose:** Core index for cpu12.
- **Important data:** `11`.
- **Dependencies/integration:** Combined with `physical_package_id`/`die_id` to build socket/core/thread topology output.
- **Risks/study notes:** Core IDs may be non-zero-based per package in some systems; avoid hard-coded assumptions.

### `core_siblings`
- **Purpose:** cpumask for CPUs in the same physical package/socket as cpu12.
- **Important data:** `5555,55555555`.
- **Dependencies/integration:** Must correspond to `core_siblings_list`; compared by topology parsers.
- **Risks/study notes:** Nontrivial hex pattern indicates many CPUs; mask/list mismatch is a common fixture regression source.

### `core_siblings_list`
- **Purpose:** List form of package-level sibling set.
- **Important data:** `0,2,4,...,46` (24 CPUs, even IDs only).
- **Dependencies/integration:** Should match `core_siblings`, `die_cpus_list`, and `package_cpus_list` in this fixture.
- **Risks/study notes:** Even-only IDs imply sparse logical numbering; consumers must not require contiguous ranges.

### `die_cpus`
- **Purpose:** cpumask of CPUs in the same die as cpu12.
- **Important data:** `5555,55555555`.
- **Dependencies/integration:** Mirrors package/core-sibling scope in this test case.
- **Risks/study notes:** Equality with package mask implies 1-die-per-package model here; parser should still support multi-die systems elsewhere.

### `die_cpus_list`
- **Purpose:** List form of `die_cpus`.
- **Important data:** `0,2,4,...,46`.
- **Dependencies/integration:** Consistency check target against `die_cpus` and package/core sibling lists.
- **Risks/study notes:** Duplicate scope across files is intentional test signal, not necessarily real hardware diversity.

### `die_id`
- **Purpose:** Die index for cpu12.
- **Important data:** `0`.
- **Dependencies/integration:** Used in hierarchy assembly (package -> die -> core -> thread).
- **Risks/study notes:** Single-die value simplifies this fixture; code paths for non-zero dies need coverage elsewhere.

### `package_cpus`
- **Purpose:** cpumask of CPUs in cpu12’s physical package.
- **Important data:** `5555,55555555`.
- **Dependencies/integration:** Should match `package_cpus_list`; in this dataset also equals `die_cpus`/`core_siblings`.
- **Risks/study notes:** Reused mask across scopes can hide bugs if parser incorrectly conflates semantic layers.

### `package_cpus_list`
- **Purpose:** List representation of package-level cpus.
- **Important data:** `0,2,4,...,46`.
- **Dependencies/integration:** Cross-validates `package_cpus` and socket-level topology interpretation.
- **Risks/study notes:** Keep list/mask synchronized; stale edits in one file can silently break expected XML output.

### `physical_package_id`
- **Purpose:** Socket/package ID for cpu12.
- **Important data:** `0`.
- **Dependencies/integration:** Key anchor for grouping all sibling/core/die entries in caps generation.
- **Risks/study notes:** Single-socket fixture may not expose multi-socket parsing edge cases.

### `thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for cpu12.
- **Important data:** `0010,00001000`.
- **Dependencies/integration:** Should match `thread_siblings_list`; also aligns with `core_cpus` in this case.
- **Risks/study notes:** If SMT is disabled in other fixtures, this field behavior differs; do not generalize from this one sample.

### `thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important data:** `12,36`.
- **Dependencies/integration:** Used to validate thread topology extraction and XML serialization for cpu12.
- **Risks/study notes:** The two-entry set is critical for verifying hyperthread pairing logic in parser tests.

