# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/thread_siblings_list

Source group: `group-030694-d9c7fc218d96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/cluster_cpus`
- **Purpose:** Test-fixture cpumap for CPUs in `cpu3`’s cluster.
- **Important value:** `0000,08000008` (bitmap form).
- **Dependencies / Integration:** Should match `cluster_cpus_list`; consumed by libvirt topology parsing in `vircaps2xmldata` tests.
- **Risks / Study notes:** Bitmap/list drift will break topology expectations; verify cpumap bit ordering assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership for `cpu3`.
- **Important value:** `3,27` (two logical CPUs in cluster view).
- **Dependencies / Integration:** Paired with `cluster_cpus` mask; parser consistency check point.
- **Risks / Study notes:** If list and mask diverge, tests may pass/fail depending on which representation code trusts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu3`.
- **Important value:** `150`.
- **Dependencies / Integration:** Used with cluster membership files to form complete cluster topology node.
- **Risks / Study notes:** Large nontrivial ID helps catch code that incorrectly assumes small/contiguous cluster IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/core_cpus`
- **Purpose:** Core-level cpumap for `cpu3`.
- **Important value:** `0000,08000008`.
- **Dependencies / Integration:** Should align with `core_cpus_list` and `thread_siblings`; models SMT siblings at core granularity.
- **Risks / Study notes:** Redundancy across files means accidental partial edits can silently desync fixture semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/core_cpus_list`
- **Purpose:** List form of CPUs sharing `cpu3`’s core.
- **Important value:** `3,27`.
- **Dependencies / Integration:** Companion to `core_cpus`; expected to match `thread_siblings_list` for this CPU.
- **Risks / Study notes:** Good place to validate how test harness maps thread siblings vs core siblings concepts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/core_id`
- **Purpose:** Numeric core ID for `cpu3`.
- **Important value:** `11`.
- **Dependencies / Integration:** Combined with package/die IDs when generating normalized CPU topology in capability XML.
- **Risks / Study notes:** Nonzero/nontrivial ID helps test that code does not assume CPU index == core ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/core_siblings`
- **Purpose:** Cpumap for CPUs considered siblings at higher topology level (package scope in Linux semantics).
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies / Integration:** Must match `core_siblings_list`; aligns with `die_cpus`/`package_cpus` in this fixture.
- **Risks / Study notes:** Pattern implies every odd CPU (`1..47`); useful for catching parser bugs with multiword masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings` set.
- **Important value:** `1,3,5,...,47` (odd CPUs only).
- **Dependencies / Integration:** Should correspond exactly to `aaaa,aaaaaaaa`; reflects socket/package partitioning.
- **Risks / Study notes:** Long explicit list is sensitive to formatting/edit mistakes; keep in strict ascending order.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/die_cpus`
- **Purpose:** Cpumap for CPUs in `cpu3`’s die.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies / Integration:** Expected to equal `die_cpus_list`; also mirrors package-level set in this synthetic topology.
- **Risks / Study notes:** Equality with package map suggests one die per package in fixture; code must still treat concepts separately.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/die_cpus_list`
- **Purpose:** List form for die membership.
- **Important value:** odd CPUs `1..47`.
- **Dependencies / Integration:** Companion to `die_cpus`; used by topology discovery tests for die-aware hosts.
- **Risks / Study notes:** If future fixtures model multiple dies, this file shape will change and may expose hidden assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/die_id`
- **Purpose:** Die ID for `cpu3`.
- **Important value:** `1`.
- **Dependencies / Integration:** Interpreted with `physical_package_id`; helps test die-level tagging in generated capabilities.
- **Risks / Study notes:** Distinct die ID with matching package ID can be confusing; check parser field mapping carefully.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/package_cpus`
- **Purpose:** Cpumap for package/socket containing `cpu3`.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies / Integration:** Must align with `package_cpus_list`; forms socket boundary used by scheduler/capability logic.
- **Risks / Study notes:** Same value as die/core-sibling maps here; tests may not detect swapped field usage unless other fixtures differ.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important value:** odd CPUs `1..47`.
- **Dependencies / Integration:** Paired with `package_cpus`; one of the key inputs for socket topology in vircaps conversion.
- **Risks / Study notes:** Large static list can hide off-by-one errors; verify count parity against expected package CPU count.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for `cpu3`.
- **Important value:** `1`.
- **Dependencies / Integration:** Joined with package maps and core IDs during topology assembly.
- **Risks / Study notes:** Must remain coherent with sibling/package maps; mismatches create hard-to-debug topology regressions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/thread_siblings`
- **Purpose:** Cpumap of SMT thread siblings for `cpu3`.
- **Important value:** `0000,08000008`.
- **Dependencies / Integration:** Should match `thread_siblings_list` and generally `core_cpus` in SMT systems.
- **Risks / Study notes:** Critical for validating hyperthread pairing logic; bit-order misread flips sibling CPU identity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu3/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important value:** `3,27`.
- **Dependencies / Integration:** Companion to `thread_siblings`; direct signal for thread pairing in capability output.
- **Risks / Study notes:** Sparse pairing (nonadjacent IDs) is useful to catch code that assumes sibling IDs are contiguous.

