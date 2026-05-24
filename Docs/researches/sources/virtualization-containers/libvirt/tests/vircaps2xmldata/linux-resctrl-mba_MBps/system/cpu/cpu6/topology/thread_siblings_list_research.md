# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/thread_siblings_list

Source group: `group-030841-9ec0af542d06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/cluster_cpus`
- **Purpose:** Mock sysfs cpumask for CPUs in `cpu6`’s cluster.
- **Important symbols/config:** `0000,40000040` (bitmask form) matches CPUs `6` and `30`.
- **Dependencies:** Must align with `cluster_cpus_list` and `cluster_id`.
- **Integration role:** Used by libvirt test parsing to derive cluster-level topology in generated capabilities XML.
- **Risks/study notes:** Mask/list mismatch would create false topology interpretation in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership for `cpu6`.
- **Important symbols/config:** `6,30` indicates two logical CPUs in the same cluster.
- **Dependencies:** Should be equivalent to `cluster_cpus` mask.
- **Integration role:** Cross-checkable input for topology parser behavior.
- **Risks/study notes:** List format is easier to validate than raw mask; useful when debugging fixture correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu6`.
- **Important symbols/config:** `20` (numeric topology ID, local to this mocked machine view).
- **Dependencies:** Interpreted together with `cluster_cpus*`.
- **Integration role:** Drives grouping of CPUs into cluster objects in capability output.
- **Risks/study notes:** ID uniqueness/scope assumptions are parser-sensitive.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/core_cpus`
- **Purpose:** Core-level cpumask for `cpu6`.
- **Important symbols/config:** `0000,40000040` -> CPUs `6` and `30`.
- **Dependencies:** Must match `core_cpus_list`, consistent with `thread_siblings*`.
- **Integration role:** Encodes SMT siblings for core modeling.
- **Risks/study notes:** Here core mask equals thread siblings mask, which is expected on SMT systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important symbols/config:** `6,30`.
- **Dependencies:** Bitwise-equivalent to `core_cpus`.
- **Integration role:** Supports parser paths that consume list-based topology files.
- **Risks/study notes:** Any divergence from mask would invalidate fixture realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/core_id`
- **Purpose:** Core ID of `cpu6`.
- **Important symbols/config:** `10`.
- **Dependencies:** Combined with package/die IDs and core masks.
- **Integration role:** Used to place CPU threads under the correct core node in capabilities.
- **Risks/study notes:** Core ID semantics are per-package context in many kernels; tests rely on parser assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/core_siblings`
- **Purpose:** Package-level sibling cpumask visible from `cpu6`.
- **Important symbols/config:** `5555,55555555` (even CPUs set: `0..46` step `2`).
- **Dependencies:** Must match `core_siblings_list`, and generally align with `package_cpus*` / `die_cpus*` in this fixture.
- **Integration role:** Indicates socket-wide sibling domain for topology hierarchy.
- **Risks/study notes:** Nontrivial mask; easy source of manual encoding errors.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/core_siblings_list`
- **Purpose:** Explicit sibling CPU list corresponding to `core_siblings`.
- **Important symbols/config:** `0,2,4,...,46` (24 logical CPUs).
- **Dependencies:** Must be mask-equivalent to `core_siblings`.
- **Integration role:** Verifies parser handling of wide sibling domains.
- **Risks/study notes:** Strong indicator that only even-numbered logical CPUs are represented in this mocked topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/die_cpus`
- **Purpose:** Die-level cpumask containing `cpu6`.
- **Important symbols/config:** `5555,55555555` (same domain as core/package siblings in this fixture).
- **Dependencies:** Should align with `die_cpus_list` and `die_id`.
- **Integration role:** Tests die topology extraction paths.
- **Risks/study notes:** Equality with package mask implies single-die package model here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/die_cpus_list`
- **Purpose:** List form of die membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Must correspond to `die_cpus`.
- **Integration role:** Provides readable die-domain fixture data.
- **Risks/study notes:** Shared values across `die/package/core_siblings` simplify fixture but reduce diversity of edge cases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/die_id`
- **Purpose:** Die identifier for `cpu6`.
- **Important symbols/config:** `0`.
- **Dependencies:** Interpreted with `die_cpus*`.
- **Integration role:** Confirms parser behavior for single-die numbering.
- **Risks/study notes:** Zero-based ID is typical; tests should avoid assuming nonzero dies exist.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/package_cpus`
- **Purpose:** Socket/package cpumask for `cpu6`.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must match `package_cpus_list` and `physical_package_id`.
- **Integration role:** Defines NUMA/socket grouping input for capabilities XML.
- **Risks/study notes:** Same mask as die/core_siblings suggests flattened topology in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Validates list-based package parsing.
- **Risks/study notes:** If parser prioritizes one file over another, inconsistency here would change output deterministically.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/physical_package_id`
- **Purpose:** Physical socket ID for `cpu6`.
- **Important symbols/config:** `0`.
- **Dependencies:** Paired with `package_cpus*`.
- **Integration role:** Maps logical CPUs to host package in capability generation.
- **Risks/study notes:** Single-socket fixture; does not exercise multi-socket disambiguation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for `cpu6`.
- **Important symbols/config:** `0000,40000040` -> CPUs `6` and `30`.
- **Dependencies:** Must match `thread_siblings_list`; consistent with `core_cpus*`.
- **Integration role:** Key input for threads-per-core detection.
- **Risks/study notes:** Critical for correct `threads` count in topology output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings.
- **Important symbols/config:** `6,30`.
- **Dependencies:** Equivalent to `thread_siblings`.
- **Integration role:** Human-readable confirmation of two-thread core model for this CPU.
- **Risks/study notes:** Useful anchor when validating all other `{cluster,core,thread}` relationships for `cpu6`.

