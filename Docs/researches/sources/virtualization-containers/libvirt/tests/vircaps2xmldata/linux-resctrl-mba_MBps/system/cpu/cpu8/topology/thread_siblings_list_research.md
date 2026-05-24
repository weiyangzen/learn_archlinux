# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/thread_siblings_list

Source group: `group-030855-cdfc0c182dc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/cluster_cpus`
- **Purpose:** Sysfs snapshot field for CPUs in the same cluster as `cpu8`.
- **Important value:** `0001,00000100` (hex cpumask format) aligns with list form `8,32`.
- **Dependencies/Integration:** Consumed with `cluster_cpus_list` by libvirt test fixtures for topology parsing consistency.
- **Risks/Study notes:** Bitmask encoding is easy to misread; always validate against `*_list` files.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for cluster peers of `cpu8`.
- **Important value:** `8,32` indicates a 2-thread cluster grouping in this fixture.
- **Dependencies/Integration:** Cross-check target for `cluster_cpus` mask decoding.
- **Risks/Study notes:** Parser must support comma-separated sparse IDs, not only ranges.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu8`.
- **Important value:** `4`.
- **Dependencies/Integration:** Used with cluster CPU set fields to build per-cluster topology in capabilities XML.
- **Risks/Study notes:** IDs are local topology labels, not guaranteed globally stable across hosts/kernels.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/core_cpus`
- **Purpose:** cpumask for CPUs in the same core as `cpu8`.
- **Important value:** `0001,00000100` (same set as cluster/thread siblings here).
- **Dependencies/Integration:** Validates that core-level grouping matches SMT pairing in this dataset.
- **Risks/Study notes:** Do not assume core mask always equals cluster/thread mask on other platforms.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs.
- **Important value:** `8,32`.
- **Dependencies/Integration:** Paired with `core_cpus` for parser round-trip checks.
- **Risks/Study notes:** Important for tests that compare normalized list vs bitmask representations.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/core_id`
- **Purpose:** Core index containing `cpu8`.
- **Important value:** `2`.
- **Dependencies/Integration:** Combined with package/die IDs to place core in socket topology.
- **Risks/Study notes:** Core numbering can be non-contiguous in real systems; tests should not overfit.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/core_siblings`
- **Purpose:** cpumask of all CPUs sharing the same package (legacy naming in Linux topology files).
- **Important value:** `5555,55555555` corresponds to many even-numbered CPUs.
- **Dependencies/Integration:** Should match `core_siblings_list`, `die_cpus`, and `package_cpus` in this fixture.
- **Risks/Study notes:** Name can mislead; this is broader than “same core” in Linux sysfs conventions.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/core_siblings_list`
- **Purpose:** List form of package-level sibling set for `cpu8`.
- **Important value:** `0,2,4,...,46` (even CPUs only).
- **Dependencies/Integration:** Confirms decoded `5555,55555555` mask.
- **Risks/Study notes:** Pattern suggests fixture models one NUMA/package subset, not all host CPUs.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/die_cpus`
- **Purpose:** cpumask of CPUs in same die as `cpu8`.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Should be coherent with `die_id` and list form; here identical to package/core_siblings scope.
- **Risks/Study notes:** On other hardware, die and package scopes may differ; parser must not conflate by assumption.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/die_cpus_list`
- **Purpose:** List form for die-local CPUs.
- **Important value:** `0,2,4,...,46`.
- **Dependencies/Integration:** Decoding check for `die_cpus`.
- **Risks/Study notes:** Even-only membership hints SMT layout where paired threads are offset (e.g., +24).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/die_id`
- **Purpose:** Die identifier for `cpu8`.
- **Important value:** `0`.
- **Dependencies/Integration:** Used with `die_cpus*` and package fields in topology graph generation.
- **Risks/Study notes:** Single die ID in fixture may hide multi-die edge cases.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/package_cpus`
- **Purpose:** cpumask of CPUs in same physical package/socket.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Expected to align with `physical_package_id=0` and `package_cpus_list`.
- **Risks/Study notes:** Equality with die mask is fixture-specific, not universal.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/package_cpus_list`
- **Purpose:** List representation of package-local CPUs.
- **Important value:** `0,2,4,...,46`.
- **Dependencies/Integration:** Validates package cpumask parsing in vircaps2xml test path.
- **Risks/Study notes:** Consumers must handle long explicit lists efficiently.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu8`.
- **Important value:** `0`.
- **Dependencies/Integration:** Anchor key for package grouping in exported capabilities.
- **Risks/Study notes:** Test data with only package 0 may not exercise multi-socket sorting/labeling bugs.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for `cpu8`.
- **Important value:** `0001,00000100` -> same-thread group `{8,32}`.
- **Dependencies/Integration:** Must match `thread_siblings_list`; also consistent with `core_cpus*` here.
- **Risks/Study notes:** Critical for vCPU pinning/topology exposure correctness; misdecode causes wrong sibling mapping.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings for `cpu8`.
- **Important value:** `8,32`.
- **Dependencies/Integration:** Reference value for verifying thread sibling mask parsing.
- **Risks/Study notes:** Confirms 2-way SMT in this fixture; code should still handle non-SMT and >2-way cases.

