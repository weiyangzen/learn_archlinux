# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/thread_siblings_list

Source group: `group-030729-0fb32b0d5437`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask for CPUs in the same cluster as logical CPU 34.
- **Important symbols/config:** `0004,00000400` encodes CPUs `{10,34}` (mask form of the corresponding list file).
- **Dependencies/integration:** Paired with `cluster_cpus_list`; consumed by libvirt capability-parsing test fixtures.
- **Risks/study notes:** Mask/list consistency is critical; wrong bit ordering interpretation can map to wrong CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for cluster peers of CPU 34.
- **Important symbols/config:** `10,34` indicates a 2-CPU cluster scope in this fixture.
- **Dependencies/integration:** Should be equivalent to `cluster_cpus` bitmask.
- **Risks/study notes:** Any divergence from mask file can cause false negatives/positives in topology tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 34.
- **Important symbols/config:** `16` is the cluster ID value.
- **Dependencies/integration:** Interpreted alongside `cluster_cpus*` membership data.
- **Risks/study notes:** ID semantics are platform/kernel-dependent; tests should avoid over-assuming global uniqueness beyond fixture scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/core_cpus`
- **Purpose:** cpumask of CPUs sharing the same core as CPU 34.
- **Important symbols/config:** `0004,00000400` => CPUs `{10,34}`.
- **Dependencies/integration:** Must align with `core_cpus_list`, `core_id`, and `thread_siblings*`.
- **Risks/study notes:** This implies SMT pairing; parsers that assume 1 thread/core would mis-handle it.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs for CPU 34.
- **Important symbols/config:** `10,34` indicates two logical CPUs per core in this sample.
- **Dependencies/integration:** Redundant representation of `core_cpus` for parser validation.
- **Risks/study notes:** Ordering/format normalization matters if compared as raw strings.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/core_id`
- **Purpose:** Core index for CPU 34 within package/die context.
- **Important symbols/config:** `8`.
- **Dependencies/integration:** Used with `core_cpus*` to build CPU topology tree in tests.
- **Risks/study notes:** `core_id` alone is not enough to infer uniqueness across packages/dies.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/core_siblings`
- **Purpose:** cpumask of CPUs in same physical package as CPU 34 (Linux `core_siblings` semantics).
- **Important symbols/config:** `5555,55555555` encodes even CPUs from 0 through 46.
- **Dependencies/integration:** Must match `core_siblings_list`, and generally mirror package scope in this fixture.
- **Risks/study notes:** Bitmask has nontrivial pattern; parser bugs around chunk boundaries are common.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/core_siblings_list`
- **Purpose:** List form of same-package CPUs for CPU 34.
- **Important symbols/config:** `0,2,4,...,46` (even-only set).
- **Dependencies/integration:** Canonical readable equivalent of `core_siblings`.
- **Risks/study notes:** Even-only topology may represent synthetic/filtered fixture data; avoid generalizing to real hardware assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/die_cpus`
- **Purpose:** cpumask of CPUs in same die as CPU 34.
- **Important symbols/config:** `5555,55555555` (same set as package/core_siblings in this fixture).
- **Dependencies/integration:** Compared with `die_cpus_list` and `die_id`; indicates die==package scope here.
- **Risks/study notes:** Equality with package scope is topology-specific; code must still support multi-die divergence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/die_cpus_list`
- **Purpose:** Readable die membership list for CPU 34.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies/integration:** Redundant with `die_cpus` for parser cross-checking.
- **Risks/study notes:** Parsing should tolerate large lists and preserve exact membership.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/die_id`
- **Purpose:** Die identifier for CPU 34.
- **Important symbols/config:** `0`.
- **Dependencies/integration:** Used with `die_cpus*`; helps place core/package hierarchy in capabilities XML generation.
- **Risks/study notes:** `die_id=0` is common default; tests should ensure nonzero/multi-die cases exist elsewhere.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/package_cpus`
- **Purpose:** cpumask of CPUs in same physical package/socket as CPU 34.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies/integration:** Should align with `package_cpus_list` and `physical_package_id`.
- **Risks/study notes:** Here package scope matches die/core_siblings scope; topology code must not hardcode that equivalence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/package_cpus_list`
- **Purpose:** List representation of package-level CPU membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies/integration:** Human-readable pair of `package_cpus`.
- **Risks/study notes:** Large comma-separated lists are easy to mishandle with naive split/trim logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/physical_package_id`
- **Purpose:** Socket/package ID containing CPU 34.
- **Important symbols/config:** `0`.
- **Dependencies/integration:** Anchors package grouping with `package_cpus*`.
- **Risks/study notes:** ID value is local to system topology; portable tests should validate relationships, not absolute IDs alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for CPU 34.
- **Important symbols/config:** `0004,00000400` => `{10,34}`.
- **Dependencies/integration:** Must match `thread_siblings_list`; also coherent with `core_cpus*`.
- **Risks/study notes:** Distinguishing thread/core/package masks is essential; accidental reuse of wrong attribute breaks CPU pinning logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list for CPU 34.
- **Important symbols/config:** `10,34`.
- **Dependencies/integration:** Companion to `thread_siblings`; used in fixture realism and parser validation.
- **Risks/study notes:** Confirms 2-way SMT in fixture; useful checkpoint when debugging topology-to-capabilities XML mismatches.

