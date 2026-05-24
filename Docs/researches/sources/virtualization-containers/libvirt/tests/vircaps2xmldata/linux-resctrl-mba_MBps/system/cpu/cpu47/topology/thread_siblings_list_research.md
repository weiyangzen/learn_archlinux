# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/thread_siblings_list

Source group: `group-030827-7e9494fbd3f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/cluster_cpus`
- **Purpose:** Sysfs-style CPU mask for CPUs in `cpu47`’s cluster.
- **Important symbols/configuration:** `8000,00800000` (hex cpumask), matching CPUs 23 and 47.
- **Dependencies:** Linux topology mask semantics; test parser that reads cpumask strings.
- **Integration role:** Input fixture for `vircaps2xmldata` topology synthesis.
- **Risks / study notes:** Comma-separated mask formatting can be misparsed if word order/bit indexing is handled incorrectly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the cluster containing `cpu47`.
- **Important symbols/configuration:** `23,47`.
- **Dependencies:** Must remain consistent with `cluster_cpus`.
- **Integration role:** Cross-check path for parsers preferring `*_list` over raw masks.
- **Risks / study notes:** Good consistency anchor for validating cpumask-to-list conversion logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/cluster_id`
- **Purpose:** Cluster numeric identifier for `cpu47`.
- **Important symbols/configuration:** `140`.
- **Dependencies:** Kernel-exported topology IDs (or fixture emulation thereof).
- **Integration role:** Distinguishes cluster boundaries in capability XML generation.
- **Risks / study notes:** ID values are opaque; consumers must not assume sequential/local numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/core_cpus`
- **Purpose:** cpumask of CPUs sharing `cpu47`’s core.
- **Important symbols/configuration:** `8000,00800000` (same pair: 23,47).
- **Dependencies:** SMT/core topology conventions in sysfs.
- **Integration role:** Drives core/thread relationship detection.
- **Risks / study notes:** Non-adjacent sibling IDs (23 and 47) test that code avoids “adjacent CPU” assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/core_cpus_list`
- **Purpose:** List-form core sibling CPUs.
- **Important symbols/configuration:** `23,47`.
- **Dependencies:** Must match `core_cpus` bitmask.
- **Integration role:** Alternate parsing surface for core sibling extraction.
- **Risks / study notes:** Useful for regression checks when refactoring topology parsers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/core_id`
- **Purpose:** Core index for `cpu47` within its package/die.
- **Important symbols/configuration:** `6`.
- **Dependencies:** Kernel topology ID export behavior.
- **Integration role:** Enables grouping logical CPUs into cores.
- **Risks / study notes:** ID is not enough alone; must combine with package/die context for uniqueness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/core_siblings`
- **Purpose:** cpumask of CPUs sharing higher-level core-sibling domain (typically package-level SMT domain in Linux naming).
- **Important symbols/configuration:** `aaaa,aaaaaaaa`.
- **Dependencies:** cpumask parsing; relationship with `core_siblings_list`.
- **Integration role:** Tests larger-domain sibling set handling.
- **Risks / study notes:** Patterned mask (`aaaa...`) is synthetic-looking and catches parsers that only expect dense/contiguous masks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/core_siblings_list`
- **Purpose:** List-form sibling domain membership.
- **Important symbols/configuration:** `1,3,5,...,47` (all odd CPUs up to 47).
- **Dependencies:** Must align with `core_siblings` bitmask.
- **Integration role:** Confirms parser correctness on long, sparse-like lists.
- **Risks / study notes:** Odd-only topology can expose hidden assumptions that CPU IDs are contiguous or start at 0 in-domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/die_cpus`
- **Purpose:** cpumask of CPUs in same die as `cpu47`.
- **Important symbols/configuration:** `aaaa,aaaaaaaa`.
- **Dependencies:** Die topology support in kernel/sysfs and in libvirt test parser.
- **Integration role:** Provides die-scoped grouping input.
- **Risks / study notes:** Same mask as core/package domains in this fixture; consumers should not assume these scopes always differ.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important symbols/configuration:** `1,3,5,...,47`.
- **Dependencies:** Pair consistency with `die_cpus`.
- **Integration role:** Enables die grouping verification in list-based parsers.
- **Risks / study notes:** Large repeated list across files is easy to drift during fixture edits; consistency checks matter.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/die_id`
- **Purpose:** Die identifier for `cpu47`.
- **Important symbols/configuration:** `1`.
- **Dependencies:** Kernel die ID exposure.
- **Integration role:** Key used with package/core IDs to build hierarchical topology.
- **Risks / study notes:** Small numeric IDs should be treated as labels, not stable ordering guarantees.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/package_cpus`
- **Purpose:** cpumask of CPUs in same physical package/socket as `cpu47`.
- **Important symbols/configuration:** `aaaa,aaaaaaaa`.
- **Dependencies:** Package topology export semantics.
- **Integration role:** Socket-level grouping input for capability XML.
- **Risks / study notes:** Equal to die/core-sibling masks here; fixture likely models a simplified topology slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important symbols/configuration:** `1,3,5,...,47`.
- **Dependencies:** Consistency with `package_cpus`.
- **Integration role:** Secondary parsing path for package domain.
- **Risks / study notes:** Important for validating that package discovery handles non-even CPU numbering patterns.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu47`.
- **Important symbols/configuration:** `1`.
- **Dependencies:** Kernel physical package ID reporting.
- **Integration role:** Primary socket identifier in topology mapping.
- **Risks / study notes:** Should be correlated with `package_cpus(_list)`; mismatches can indicate fixture corruption or parser bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for `cpu47`.
- **Important symbols/configuration:** `8000,00800000`.
- **Dependencies:** SMT/thread topology reporting.
- **Integration role:** Critical for deriving threads-per-core in libvirt capabilities.
- **Risks / study notes:** Same as `core_cpus`, as expected on SMT systems; divergence would indicate unusual kernel export or fixture issue.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/topology/thread_siblings_list`
- **Purpose:** List-form SMT siblings.
- **Important symbols/configuration:** `23,47`.
- **Dependencies:** Must match `thread_siblings` mask.
- **Integration role:** Validation path for thread sibling extraction logic.
- **Risks / study notes:** High-value regression datum for handling sparse CPU IDs in thread pairing.

