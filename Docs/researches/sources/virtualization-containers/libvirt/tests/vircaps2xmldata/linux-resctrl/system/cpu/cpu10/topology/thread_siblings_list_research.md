# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/topology/thread_siblings_list

Source group: `group-030912-d203694df335`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/topology/core_id`

- **Purpose:** Test-fixture sysfs value for CPU10’s `core_id`.
- **Important symbol/config:** Value is `4`, meaning logical CPU 10 is mapped to core ID 4 (within its package numbering scheme).
- **Dependencies:** Interpreted together with `physical_package_id`, `thread_siblings_list`, and `core_siblings_list` for consistent topology reconstruction.
- **Integration role:** Feeds libvirt `vircaps2xml` test parsing logic that derives host CPU topology from mocked `/sys/devices/system/cpu/...` data.
- **Risks:** Core IDs are not globally unique across packages; parsers/tests must pair with package ID to avoid false grouping.
- **Study notes:** Treat `core_id` as a local identifier, not a standalone CPU key.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/topology/core_siblings_list`

- **Purpose:** Fixture for package-level sibling mask/list of CPU10.
- **Important symbol/config:** Value `6-11` indicates CPUs 6 through 11 share the same physical package/socket.
- **Dependencies:** Must align with `physical_package_id=1` and per-CPU topology files for CPUs 6–11 in this fixture set.
- **Integration role:** Used by topology/capabilities parsing to infer socket membership and validate package boundaries in generated XML.
- **Risks:** Range parsing (`N-M`) is easy to mishandle; off-by-one or string-split bugs can break socket detection.
- **Study notes:** This is broader than thread siblings; it represents package peers, not same-core SMT peers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/topology/physical_package_id`

- **Purpose:** Fixture socket/package ID for CPU10.
- **Important symbol/config:** Value `1` marks CPU10 as belonging to package/socket 1.
- **Dependencies:** Should be consistent with `core_siblings_list=6-11` and other CPUs’ package IDs in the dataset.
- **Integration role:** Critical input for libvirt host topology assembly (socket grouping) in `vircaps2xml` test flows.
- **Risks:** If package IDs and sibling lists diverge, tests may pass/fail for the wrong reason depending on parser precedence.
- **Study notes:** Package IDs are platform-specific indices; tests should validate relationships, not assume absolute numbering semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/topology/thread_siblings_list`

- **Purpose:** Fixture for same-core thread sibling list of CPU10.
- **Important symbol/config:** Value `10` means CPU10 has no additional SMT sibling in this mock topology (single listed thread).
- **Dependencies:** Should correlate with `core_id=4` and neighboring CPU files to reflect whether SMT is enabled/disabled per core.
- **Integration role:** Drives parser behavior for threads-per-core detection in generated capabilities XML.
- **Risks:** Some code assumes at least two entries for SMT systems; singleton lists can expose hidden assumptions.
- **Study notes:** Distinguish clearly from `core_siblings_list`; this one is per-core thread set, not whole-package set.

