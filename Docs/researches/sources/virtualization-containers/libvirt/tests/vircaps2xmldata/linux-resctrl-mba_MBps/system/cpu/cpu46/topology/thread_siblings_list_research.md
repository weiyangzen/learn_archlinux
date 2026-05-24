# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/thread_siblings_list

Source group: `group-030820-7a4818e66322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in `cpu46`’s cluster.
- **Important symbols/config:** `4000,00400000` (Linux cpumask format; inferred CPUs 22 and 46).
- **Dependencies:** Must align with `cluster_cpus_list` and `cluster_id`.
- **Integration role:** Input fixture for libvirt topology parsing in `vircaps2xml` tests.
- **Risks:** Mask/list mismatch would cause wrong cluster modeling.
- **Study notes:** Comma-separated mask chunks map higher/lower CPU bit ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster.
- **Important symbols/config:** `22,46`.
- **Dependencies:** Should be equivalent to `cluster_cpus` bitmask.
- **Integration role:** Cross-check path for parsers preferring `_list` files.
- **Risks:** Ordering/format assumptions in parsers.
- **Study notes:** Confirms 2-CPU cluster membership for `cpu46`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/cluster_id`
- **Purpose:** Numeric cluster identifier.
- **Important symbols/config:** `6`.
- **Dependencies:** Semantically tied to cluster membership files.
- **Integration role:** Used to group logical CPUs into cluster topology domains.
- **Risks:** ID collisions across CPUs would distort grouping.
- **Study notes:** ID meaning is platform-defined; fixture only captures kernel view.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/core_cpus`
- **Purpose:** Hex cpumask of CPUs in same core domain as `cpu46`.
- **Important symbols/config:** `4000,00400000` (same pair as thread siblings here).
- **Dependencies:** Must match `core_cpus_list` and likely `thread_siblings*`.
- **Integration role:** Drives core/thread topology extraction in capabilities XML.
- **Risks:** If interpreted differently per kernel version, tests may become brittle.
- **Study notes:** In this fixture, core domain is 2 logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important symbols/config:** `22,46`.
- **Dependencies:** Equivalent to `core_cpus` mask.
- **Integration role:** Alternate parser input path for same semantic data.
- **Risks:** Divergence from mask can hide parser bugs if only one file is consumed.
- **Study notes:** Indicates SMT/hyperthread pairing at core level in this snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/core_id`
- **Purpose:** Core index containing `cpu46`.
- **Important symbols/config:** `3`.
- **Dependencies:** Related to `thread_siblings`/`core_cpus` membership.
- **Integration role:** Helps map CPU to core numbering in generated host capabilities.
- **Risks:** Core ID reuse across dies/packages can be misread as global uniqueness.
- **Study notes:** Treat as local topology label, not necessarily globally unique.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/core_siblings`
- **Purpose:** Package-level sibling cpumask (Linux `core_siblings` naming).
- **Important symbols/config:** `5555,55555555` (even CPUs 0..46).
- **Dependencies:** Must match `core_siblings_list`, `package_*`, and package IDs.
- **Integration role:** Defines CPU set sharing the same physical package/socket.
- **Risks:** Wide masks can be parsed incorrectly if chunk width handling is wrong.
- **Study notes:** Pattern implies this fixture includes only even-numbered logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/core_siblings_list`
- **Purpose:** List form of package-level siblings.
- **Important symbols/config:** `0,2,4,...,46` (all evens).
- **Dependencies:** Equivalent to `core_siblings` mask.
- **Integration role:** Readable validation target for cpuset parsing logic.
- **Risks:** Parser assumptions about contiguous ranges may fail on sparse lists.
- **Study notes:** Sparse-even layout is good for catching bitset/list conversion bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/die_cpus`
- **Purpose:** Cpumask for CPUs in same die as `cpu46`.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Should align with `die_cpus_list` and `die_id`.
- **Integration role:** Feeds die topology in capability generation when supported.
- **Risks:** If die and package masks are identical here, tests may not detect die/package distinction bugs.
- **Study notes:** This fixture models a die equal to the package CPU set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/die_cpus_list`
- **Purpose:** List form of die membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `die_cpus`.
- **Integration role:** Supports list-based topology parsing path.
- **Risks:** Same values as package/core siblings reduce topology diversity in this single CPU fixture.
- **Study notes:** Confirms one die scope spanning all visible even CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/die_id`
- **Purpose:** Die identifier for `cpu46`.
- **Important symbols/config:** `0`.
- **Dependencies:** Interpreted alongside `die_cpus*`.
- **Integration role:** Used when emitting die-aware CPU topology.
- **Risks:** Hardcoded zero in many fixtures can under-test multi-die logic.
- **Study notes:** Indicates single-die view for this package in snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/package_cpus`
- **Purpose:** Cpumask for same physical package/socket CPUs.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must match `package_cpus_list` and `physical_package_id`.
- **Integration role:** Critical for socket grouping in libvirt capabilities XML.
- **Risks:** Incorrect package mask can break NUMA/socket placement policies downstream.
- **Study notes:** Same set as `core_siblings`/`die_cpus` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Alternate parse path and readability for fixture audits.
- **Risks:** Non-canonical formatting differences across kernels can affect strict parsers.
- **Study notes:** Sparse list emphasizes non-contiguous CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/physical_package_id`
- **Purpose:** Physical package/socket ID for `cpu46`.
- **Important symbols/config:** `0`.
- **Dependencies:** Coherent with `package_cpus*`.
- **Integration role:** Socket index in generated host capabilities.
- **Risks:** Assuming global uniqueness without cpuset context can misgroup CPUs in heterogeneous systems.
- **Study notes:** Single-package fixture for this CPU snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/thread_siblings`
- **Purpose:** Cpumask of SMT siblings for `cpu46`.
- **Important symbols/config:** `4000,00400000` (CPUs 22 and 46).
- **Dependencies:** Must match `thread_siblings_list`, `core_cpus*`.
- **Integration role:** Establishes thread-per-core relationship for topology export.
- **Risks:** Wrong sibling sets directly impact vCPU pinning/topology fidelity.
- **Study notes:** Suggests 2-way SMT for this core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu46/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important symbols/config:** `22,46`.
- **Dependencies:** Equivalent to `thread_siblings`.
- **Integration role:** Validation-friendly representation for parser behavior.
- **Risks:** If parser trusts only one representation, inconsistency bugs may slip through.
- **Study notes:** Matches `core_cpus_list`, reinforcing core/thread equivalence in this fixture.

