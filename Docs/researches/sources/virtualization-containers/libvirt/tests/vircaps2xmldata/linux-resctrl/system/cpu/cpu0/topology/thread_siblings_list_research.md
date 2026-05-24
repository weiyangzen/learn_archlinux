# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/topology/thread_siblings_list

Source group: `group-030900-9c7fc176b72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs `core_id` of `cpu0` in a libvirt `vircaps2xml` test dataset.
- **Important symbols/config**: Value is `0`, meaning logical CPU 0 maps to core index 0 (within the package’s numbering scheme).
- **Dependencies**: Consumed by libvirt test code that parses mocked `/sys/devices/system/cpu/.../topology/*` files.
- **Integration role**: Helps validate CPU topology detection and XML capability generation under the `linux-resctrl` test scenario.
- **Risks**: `core_id` semantics are kernel/platform-dependent; if parser assumptions require globally unique core IDs, this minimal fixture may not expose edge cases.
- **Study notes**: Compare with sibling-list fixtures to ensure `core_id` interpretation matches thread/core/package grouping logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/topology/core_siblings_list`

- **Purpose**: Fixture for sysfs `core_siblings_list` for `cpu0`.
- **Important symbols/config**: Value `0-5` indicates CPUs 0 through 5 are in the same physical package/socket as CPU 0.
- **Dependencies**: Parsed alongside `physical_package_id` and other sibling files by topology-building code in tests.
- **Integration role**: Provides package-level affinity data used when generating/validating host CPU topology in capabilities XML.
- **Risks**: Range format parsing (`0-5`) must be handled correctly; tests with only simple contiguous ranges may miss parser bugs for sparse lists.
- **Study notes**: This value is consistent with a single-socket, 6-logical-CPU mock environment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Fixture for sysfs `physical_package_id` for logical CPU 0.
- **Important symbols/config**: Value `0` identifies socket/package 0.
- **Dependencies**: Used with sibling/core/thread files to build full CPU hierarchy in test parsing.
- **Integration role**: Anchors socket assignment in the mocked topology used by `vircaps2xml` regression tests.
- **Risks**: Single-value single-socket fixture does not stress multi-socket numbering or non-zero package IDs.
- **Study notes**: Cross-check with `core_siblings_list` (`0-5`) for internal consistency of package membership.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/topology/thread_siblings_list`

- **Purpose**: Fixture for sysfs `thread_siblings_list` of `cpu0`.
- **Important symbols/config**: Value `0` indicates no SMT sibling is present for CPU 0 in this mock (single thread per core for this CPU).
- **Dependencies**: Parsed with `core_id` to infer whether SMT/hyperthreading is represented in the test topology.
- **Integration role**: Validates parser behavior when thread sibling set is a singleton.
- **Risks**: Does not cover multi-thread sibling formats (e.g., `0,6` or ranges), so SMT parsing edge cases may remain untested.
- **Study notes**: Together with `core_id=0`, this models CPU0 as a standalone thread on core 0.

