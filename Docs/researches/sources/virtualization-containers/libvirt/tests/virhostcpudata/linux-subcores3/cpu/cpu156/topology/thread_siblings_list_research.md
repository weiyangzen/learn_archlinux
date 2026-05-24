# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/thread_siblings_list

Source group: `group-031688-4f6616a15e36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/core_id)
- **Purpose:** Fixture value for Linux CPU topology (`core_id`) of logical CPU 156 in a libvirt host-CPU-data test snapshot.
- **Important symbols/config:** `2288` is the core identifier used by topology reconstruction logic.
- **Dependencies:** Interpreted together with `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` from the same CPU directory.
- **Integration role:** Helps libvirt tests verify parsing/normalization of high, non-trivial core IDs in `virhostcpudata` inputs.
- **Risks:** If this ID is inconsistent with sibling masks, tests may encode contradictory topology and hide parser bugs.
- **Study notes:** Large `core_id` suggests non-dense/global numbering; compare with adjacent `cpu/*/topology/core_id` values to confirm expected mapping behavior.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/core_siblings_list)
- **Purpose:** Encodes CPUs considered “core siblings” for CPU 156 in kernel list format.
- **Important symbols/config:** `128,136,152-159` (mixed singletons + range syntax).
- **Dependencies:** Must align with `physical_package_id` (same package scope) and be a superset context relative to `thread_siblings_list`.
- **Integration role:** Exercises list parser handling of sparse/non-contiguous sibling sets in libvirt topology tests.
- **Risks:** Misparsed comma/range expressions could produce wrong affinity/topology decisions in higher layers.
- **Study notes:** Non-contiguous membership is a useful edge case; verify whether other CPUs in this set reciprocally include CPU 156.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/physical_package_id)
- **Purpose:** Declares socket/package membership for CPU 156.
- **Important symbols/config:** `17` (package index).
- **Dependencies:** Should be consistent with all CPUs listed in `core_siblings_list`.
- **Integration role:** Provides package-level boundary data for libvirt CPU topology assembly and validation tests.
- **Risks:** Cross-file mismatch (e.g., siblings mapped to different package IDs) can invalidate fixture realism.
- **Study notes:** Check package distribution across `linux-subcores3/cpu/*/topology/physical_package_id` to understand test host shape.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu156/topology/thread_siblings_list)
- **Purpose:** Lists logical CPUs sharing the same physical core (SMT thread siblings) with CPU 156.
- **Important symbols/config:** `152-159` (contiguous 8-CPU sibling group).
- **Dependencies:** Should map coherently to `core_id=2288` and be contained within package relationships inferred from `core_siblings_list`.
- **Integration role:** Critical fixture input for validating libvirt’s handling of SMT width and per-core grouping.
- **Risks:** Incorrect thread sibling sets can cause wrong vCPU pinning/topology exposure in downstream logic.
- **Study notes:** Apparent 8-way SMT-like grouping is an edge-case topology; useful for testing assumptions that SMT is only 2-way.

