# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu128/topology/thread_siblings_list

Source group: `group-031651-76df6d625195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu128/topology/core_id`
- **Purpose:** Test fixture value for Linux CPU topology (`core_id`) for logical CPU 128.
- **Important symbol/config:** `2216` (core identifier as exported by kernel sysfs).
- **Dependencies:** Interpreted with other per-CPU topology files (`physical_package_id`, sibling lists) and libvirt host CPU data parsing logic.
- **Integration role:** Helps libvirt tests verify it can ingest nontrivial/large core IDs and map logical CPUs to cores correctly.
- **Risks:** If tests assume compact/sequential core IDs, this high value may expose parser or normalization bugs.
- **Study notes:** Treat as opaque kernel-provided identifier; significance comes from consistency with sibling/package files, not numeric magnitude alone.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu128/topology/core_siblings_list`
- **Purpose:** Fixture for CPUs sharing the same physical core cluster/domain with CPU 128.
- **Important symbol/config:** `128,136,152-159` (mixed singletons + range syntax).
- **Dependencies:** Depends on Linux list-format parsing (`N,M-X`) in libvirt test path; cross-check with thread/package topology files.
- **Integration role:** Validates list/range parser behavior and sibling mask interpretation in host topology collection.
- **Risks:** Off-by-one or range-expansion bugs could miscompute sibling sets; ordering/compression format assumptions may fail.
- **Study notes:** This file is especially useful for testing parser robustness because it combines discrete IDs and a contiguous interval.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu128/topology/physical_package_id`
- **Purpose:** Fixture for socket/package assignment of logical CPU 128.
- **Important symbol/config:** `17` (package/socket ID).
- **Dependencies:** Correlates with `core_id` and sibling lists for full topology reconstruction.
- **Integration role:** Ensures libvirt groups CPUs under correct physical package during host capability probing tests.
- **Risks:** Any code that assumes low or contiguous package IDs could break with higher/non-zero-based IDs.
- **Study notes:** Package ID is another opaque kernel label; correctness is relational (same package across matching CPUs) rather than absolute.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu128/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT thread siblings of CPU 128.
- **Important symbol/config:** `128` (self-only sibling list).
- **Dependencies:** Parsed with same CPU-list logic as other topology lists; interpreted alongside core/package files.
- **Integration role:** Tests topology handling when a CPU appears to have no additional SMT sibling (single-thread presentation).
- **Risks:** Code that expects at least two SMT siblings may mis-handle this case; could hide assumptions about hyperthreading always enabled.
- **Study notes:** Self-only `thread_siblings_list` is a key edge case for distinguishing core-level grouping from SMT-level pairing.

