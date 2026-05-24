# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu5/topology/thread_siblings_list

Source group: `group-031222-dd8ae0196b1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu5/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs `core_id` of logical CPU 5 in libvirt host-CPU-data tests.
- **Important symbol/config:** `5` means CPU5 is mapped to core ID 5 (within its package).
- **Dependencies:** Interpreted together with `physical_package_id` and sibling lists under the same `cpu5/topology/` tree.
- **Integration role:** Helps libvirt test code reconstruct per-core topology from synthetic host data.
- **Risks:** If other CPUs’ `core_id`/sibling fixtures are inconsistent, topology derivation tests may pass/fail for the wrong reason.
- **Study notes:** Validate uniqueness/pattern of `core_id` across `cpu0..cpu7` for this dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu5/topology/core_siblings_list`
- **Purpose:** Fixture for sysfs `core_siblings_list` of CPU5.
- **Important symbol/config:** `0-7` indicates CPUs 0 through 7 share the same physical package.
- **Dependencies:** Must align with each CPU’s `physical_package_id` and package-wide topology files in this fixture set.
- **Integration role:** Used by tests verifying socket/package sibling parsing and CPU grouping.
- **Risks:** Range-format parsing bugs (`0-7`) can break topology expansion; mismatches with package IDs create ambiguous expected behavior.
- **Study notes:** Confirm all CPUs in `0-7` report package `0` and reciprocal sibling sets.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu5/topology/physical_package_id`
- **Purpose:** Fixture for sysfs `physical_package_id` of CPU5.
- **Important symbol/config:** `0` means CPU5 belongs to socket/package 0.
- **Dependencies:** Should match the `core_siblings_list` package membership (`0-7`) and other CPUs in this sample host profile.
- **Integration role:** Drives libvirt’s socket-level topology model in host capability tests.
- **Risks:** Incorrect package ID can mislead socket counting and vCPU pinning logic in derived test expectations.
- **Study notes:** Cross-check package IDs for all logical CPUs in this moonshot profile.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu5/topology/thread_siblings_list`
- **Purpose:** Fixture for sysfs `thread_siblings_list` of CPU5.
- **Important symbol/config:** `5` (singleton) implies no SMT sibling for CPU5 (effectively 1 thread per core in this dataset).
- **Dependencies:** Should be consistent with `core_id=5` and corresponding files for sibling CPUs.
- **Integration role:** Supports tests for hyperthread/thread-topology detection and thread-per-core calculations.
- **Risks:** If other CPUs show paired thread siblings while this is singleton, test semantics may shift from uniform to mixed-topology assumptions.
- **Study notes:** Compare all `thread_siblings_list` files in this host sample to confirm whether SMT is globally disabled or selectively absent.

