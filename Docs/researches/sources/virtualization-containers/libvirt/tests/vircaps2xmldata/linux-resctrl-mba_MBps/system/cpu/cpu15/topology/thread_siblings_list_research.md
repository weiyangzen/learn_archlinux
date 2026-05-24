# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/thread_siblings_list

Source group: `group-030582-2507c927509d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/cluster_cpus`
- **Purpose:** Sysfs fixture for CPU15’s cluster-level CPU mask in libvirt capability parsing tests.
- **Important data:** `0080,00008000` encodes CPUs `{15,39}` (same set as list form).
- **Dependencies:** Linux topology mask format (`/sys/devices/system/cpu/.../topology/*`) and libvirt cpumap parser.
- **Integration role:** Cross-check target for `cluster_cpus_list`; validates mask parsing and topology normalization.
- **Risks/study notes:** Mask chunk ordering and bit interpretation are easy to mis-handle; must stay consistent with list fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/cluster_cpus_list`
- **Purpose:** Human-readable companion to `cluster_cpus`.
- **Important data:** `15,39` indicates two logical CPUs in the same cluster.
- **Dependencies:** Kernel list-format parser in libvirt tests.
- **Integration role:** Used to verify list-vs-mask equivalence.
- **Risks/study notes:** Any drift from `cluster_cpus` breaks fixture coherence.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/cluster_id`
- **Purpose:** Cluster identifier fixture for CPU15.
- **Important data:** `132`.
- **Dependencies:** Linux kernel’s cluster topology export.
- **Integration role:** Distinguishes grouping boundaries beyond core/thread.
- **Risks/study notes:** ID is opaque and platform-specific; tests should treat as value, not derive semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/core_cpus`
- **Purpose:** Core-level CPU mask for CPU15.
- **Important data:** `0080,00008000` => CPUs `{15,39}`.
- **Dependencies:** Sysfs core topology contract and bitmask parsing.
- **Integration role:** Confirms CPU15 shares a core with CPU39 (SMT siblings).
- **Risks/study notes:** Must match `core_cpus_list` and `thread_siblings*` to avoid contradictory topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/core_cpus_list`
- **Purpose:** List-form core peer set.
- **Important data:** `15,39`.
- **Dependencies:** List parser.
- **Integration role:** Readability and parser cross-validation against `core_cpus`.
- **Risks/study notes:** Inconsistency with mask file indicates fixture corruption.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/core_id`
- **Purpose:** Numeric core ID for CPU15.
- **Important data:** `2`.
- **Dependencies:** Kernel core numbering policy.
- **Integration role:** Used when constructing CPU topology objects (socket/die/core/thread relations).
- **Risks/study notes:** Core IDs are not guaranteed globally unique across packages/dies.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/core_siblings`
- **Purpose:** Socket/package sibling mask for CPU15.
- **Important data:** `aaaa,aaaaaaaa` (matches odd CPUs in list companion).
- **Dependencies:** Cpumask decoding logic.
- **Integration role:** Establishes the larger sibling domain containing CPU15.
- **Risks/study notes:** Hex pattern is compact but non-obvious; parser must handle multiword masks reliably.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/core_siblings_list`
- **Purpose:** List-form package sibling set.
- **Important data:** `1,3,5,...,47` (odd logical CPUs).
- **Dependencies:** List parsing and topology reconciliation logic.
- **Integration role:** Verifies `core_siblings` mask decode.
- **Risks/study notes:** Odd-only domain may reflect platform layout or fixture scoping; avoid assumptions beyond provided data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/die_cpus`
- **Purpose:** Die-level CPU mask for CPU15.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies:** Die topology support in kernel + libvirt parser.
- **Integration role:** Indicates die domain equals the same odd-CPU set here.
- **Risks/study notes:** Equality with package/core_siblings is topology-specific; code must not assume this always holds.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important data:** `1,3,5,...,47`.
- **Dependencies:** List parser.
- **Integration role:** Consistency check against `die_cpus`.
- **Risks/study notes:** Must stay synchronized with mask to prevent false-negative tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/die_id`
- **Purpose:** Die ID for CPU15.
- **Important data:** `1`.
- **Dependencies:** Kernel die ID exposure.
- **Integration role:** Supports hierarchical placement (package/die/core/thread).
- **Risks/study notes:** Like other IDs, numeric meaning is host-specific.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/package_cpus`
- **Purpose:** Package-level CPU mask.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies:** Package cpumask parser.
- **Integration role:** Defines socket membership for CPU15.
- **Risks/study notes:** Same mask as die/core_siblings in this fixture; parser should allow but not require this equivalence.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important data:** `1,3,5,...,47`.
- **Dependencies:** List parsing.
- **Integration role:** Sanity pair with `package_cpus`.
- **Risks/study notes:** Long comma lists are error-prone in manual fixture edits.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU15.
- **Important data:** `1`.
- **Dependencies:** Kernel physical package ID export.
- **Integration role:** Top-level CPU placement in generated capabilities.
- **Risks/study notes:** Should be treated as categorical label, not ordering guarantee.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU15.
- **Important data:** `0080,00008000` => `{15,39}`.
- **Dependencies:** Thread sibling parsing.
- **Integration role:** Confirms 2-thread SMT pairing in this core.
- **Risks/study notes:** Must align with `core_cpus`; mismatch would indicate inconsistent topology fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu15/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important data:** `15,39`.
- **Dependencies:** List parser.
- **Integration role:** Readable verification of `thread_siblings` mask decode.
- **Risks/study notes:** This file is a key quick check for whether parser handles both representations identically.

