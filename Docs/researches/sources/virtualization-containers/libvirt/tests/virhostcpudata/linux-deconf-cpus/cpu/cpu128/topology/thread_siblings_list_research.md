# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu128/topology/thread_siblings_list

Source group: `group-031017-b4bd756cc548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu128/topology/core_id`
- **Purpose:** Test fixture datum for CPU 128’s Linux topology `core_id`.
- **Important symbol/config:** `2216` is the logical core identifier exported by sysfs for this CPU.
- **Dependencies:** Meaning depends on Linux kernel sysfs topology semantics (`.../cpu*/topology/core_id`) and libvirt test parsers consuming this fixture tree.
- **Integration role:** Used with `physical_package_id`, `core_siblings_list`, and `thread_siblings_list` to reconstruct host CPU layout in `virhostcpudata` tests.
- **Risks:** High/non-contiguous core IDs can break code that incorrectly assumes small or dense numbering.
- **Study notes:** Validate parser behavior for large core IDs and ensure comparisons are identity-based, not ordinal.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu128/topology/core_siblings_list`
- **Purpose:** Encodes the socket/package sibling mask (list form) for CPU 128.
- **Important symbol/config:** `120,128,136` indicates CPUs considered core siblings for this topology scope.
- **Dependencies:** Linux sysfs list formatting and libvirt code that parses comma/range CPU list strings.
- **Integration role:** Contributes to determining package-level affinity/placement relationships in host CPU modeling tests.
- **Risks:** Parser bugs around list/range handling or assumptions that sibling groups are contiguous.
- **Study notes:** Cross-check against corresponding files for CPUs 120 and 136 to confirm reciprocal sibling relationships.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu128/topology/physical_package_id`
- **Purpose:** Fixture value for CPU 128’s physical package (socket) identifier.
- **Important symbol/config:** `17` is the socket/package ID.
- **Dependencies:** Kernel-exported sysfs contract for `physical_package_id`; consumed by libvirt host CPU data test logic.
- **Integration role:** Primary key for grouping CPUs by package during topology reconstruction.
- **Risks:** Code that assumes package IDs start at 0 or are tightly packed may mis-handle this.
- **Study notes:** Confirm consistency with `core_siblings_list` membership and other CPUs tagged with package `17`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu128/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling set of CPU 128.
- **Important symbol/config:** `128` alone implies no additional SMT sibling is exposed for this CPU in this dataset.
- **Dependencies:** Linux thread sibling semantics (`thread_siblings_list`) and parser handling of single-value lists.
- **Integration role:** Distinguishes core-sharing threads vs standalone logical CPUs in libvirt topology interpretation tests.
- **Risks:** Incorrect assumptions that every CPU has at least one distinct sibling can cause false pairing logic.
- **Study notes:** Useful edge case for validating “single-thread-per-core” handling even when package sibling sets are larger.

