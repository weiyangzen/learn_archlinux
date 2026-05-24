# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/topology/thread_siblings_list

Source group: `group-030960-7c3fb0e701ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/topology/core_id`

- **Purpose**: Provides mock sysfs topology data for logical CPU `cpu8`, specifically its `core_id` value (`2`) in the libvirt `vircaps2xmldata` test dataset.
- **Important symbols/configuration**: Scalar numeric value `2` indicating the core index within a package/socket namespace used by Linux topology reporting.
- **Dependencies**: Interpreted together with sibling/package files under the same `cpu8/topology/` directory and the test harness that reads this fake sysfs tree.
- **Integration role**: Helps libvirt capability parsing validate correct CPU topology reconstruction (core mapping) when generating XML capabilities.
- **Risks**: If inconsistent with sibling/package fixtures, tests may either fail noisily or, worse, encode unrealistic topology assumptions.
- **Study notes**: Cross-check that `core_id=2` aligns with `core_siblings_list=6-11` and `thread_siblings_list=8` for a coherent non-SMT-per-core fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/topology/core_siblings_list`

- **Purpose**: Encodes the cpumask list of CPUs sharing the same physical package as `cpu8`; value is `6-11`.
- **Important symbols/configuration**: Range string `6-11` (Linux list format) implies socket-level sibling set includes six logical CPUs.
- **Dependencies**: Parsed by topology readers expecting Linux cpulist syntax; must match `physical_package_id` and other CPUs’ reciprocal sibling data in the fixture set.
- **Integration role**: Drives package/socket topology inference in libvirt capability XML generation tests.
- **Risks**: Misformatted cpulist or asymmetric sibling ranges across CPUs can create subtle parser or topology-model regressions.
- **Study notes**: Treat as package-level affinity, not thread-level; compare with `thread_siblings_list=8` to confirm single-thread core representation in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/topology/physical_package_id`

- **Purpose**: Declares package/socket ID for `cpu8`; value is `1`.
- **Important symbols/configuration**: Numeric package identifier `1`, typically zero-based across sockets in Linux topology.
- **Dependencies**: Must be logically consistent with `core_siblings_list` membership and peer CPU fixture files under package `1`.
- **Integration role**: Used by libvirt test parsing to map logical CPUs to sockets during capability XML composition.
- **Risks**: Package ID drift versus sibling masks can invalidate NUMA/socket assumptions in tests and hide real-world edge cases.
- **Study notes**: This value suggests at least two packages may be modeled in fixture data (`0` and `1`), worth verifying in adjacent CPU directories.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/topology/thread_siblings_list`

- **Purpose**: Provides thread-level sibling cpulist for `cpu8`; value is `8`.
- **Important symbols/configuration**: Singleton cpulist `8` means no SMT sibling is modeled for this logical CPU (or SMT disabled in fixture).
- **Dependencies**: Consumed with `core_id` to determine whether multiple logical threads share one core in the simulated topology.
- **Integration role**: Ensures libvirt tests cover topology parsing where thread sibling sets can be single-entry.
- **Risks**: If broader fixture intends SMT but this remains singleton, capability output may underrepresent threads-per-core.
- **Study notes**: Distinguish this from `core_siblings_list`; here the scope is core-thread relationship, not package membership.

