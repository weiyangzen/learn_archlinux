# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu0/topology/thread_siblings_list

Source group: `group-031212-d933d2cd4de0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu0/topology/core_id`
- **Purpose:** Fixture value for `cpu0`’s core identifier in a captured Linux host CPU topology dataset used by libvirt tests.
- **Important symbol/config:** Value is `0` (CPU0 belongs to core ID 0).
- **Dependencies:** Mirrors Linux sysfs topology contract (`.../cpu*/topology/core_id`); consumed by libvirt host CPU data parsing logic in tests.
- **Integration role:** Helps test reconstruction of CPU→core mapping when building host topology models.
- **Risks:** Single scalar with no local context; incorrect assumptions can happen if readers treat this as globally meaningful beyond this fixture snapshot.
- **Study notes:** Cross-check with `thread_siblings_list` and sibling masks to confirm whether core ID is unique per physical core in this dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu0/topology/core_siblings_list`
- **Purpose:** Fixture describing CPUs that share the same physical package (socket) as `cpu0`.
- **Important symbol/config:** Value `0-7` indicates CPUs 0 through 7 are package siblings.
- **Dependencies:** Linux sysfs topology file format for CPU lists/ranges; parser must correctly handle range notation.
- **Integration role:** Used in test validation of socket/package grouping and cpuset parsing behavior.
- **Risks:** Range parsing bugs (e.g., inclusive bounds) can miscompute topology; fixture is platform-specific and may not generalize.
- **Study notes:** Compare with `physical_package_id=0` to verify consistency: all listed siblings should map to the same package ID.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu0/topology/physical_package_id`
- **Purpose:** Fixture for the socket/package ID of `cpu0`.
- **Important symbol/config:** Value `0` (CPU0 is in physical package/socket 0).
- **Dependencies:** Linux kernel topology export via sysfs; libvirt test readers that map package IDs across CPUs.
- **Integration role:** Anchor field for package-level topology calculations and consistency checks against sibling lists.
- **Risks:** By itself, cannot prove multi-socket layout; misuse can occur if tests infer more than this file encodes.
- **Study notes:** Validate against other CPUs in same dataset to determine whether additional package IDs exist.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu0/topology/thread_siblings_list`
- **Purpose:** Fixture listing SMT/hyperthread siblings for logical CPU0 within its core.
- **Important symbol/config:** Value `0` means no additional thread sibling is listed for CPU0 (single-threaded core view for this CPU in fixture).
- **Dependencies:** Linux sysfs thread sibling list format; libvirt parser behavior for SMT detection.
- **Integration role:** Influences how tests classify thread topology (SMT on/off per core) when assembling host CPU structure.
- **Risks:** Easy to overinterpret: this only states CPU0’s sibling list in this capture, not universal SMT state for all hosts.
- **Study notes:** Correlate with other `cpu*/topology/thread_siblings_list` files in the same fixture to confirm whether SMT is entirely absent or partially configured.

