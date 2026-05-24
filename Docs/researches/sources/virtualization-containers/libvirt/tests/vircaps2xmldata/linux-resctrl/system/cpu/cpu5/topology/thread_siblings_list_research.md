# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/topology/thread_siblings_list

Source group: `group-030942-29dc82c7d538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs `core_id` of logical CPU 5 in libvirt `vircaps2xml` test data.
- **Important symbols/configuration**: Contains `5`, indicating this logical CPU is mapped to core ID 5 (within its package/NUMA topology model).
- **Dependencies**: Consumed with sibling/package topology files in the same fixture tree (`core_siblings_list`, `thread_siblings_list`, `physical_package_id`).
- **Integration role**: Helps libvirt tests validate host CPU topology parsing and capability XML generation under the `linux-resctrl` scenario.
- **Risks**: If inconsistent with sibling/package fixtures, tests may validate unrealistic topology or mask parser regressions.
- **Study notes**: Here, `core_id == logical CPU index` for cpu5, suggesting a 1-thread-per-core layout in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/topology/core_siblings_list`

- **Purpose**: Fixture for sysfs core-sibling mask/list for logical CPU 5.
- **Important symbols/configuration**: `0-5` means CPU 5 shares package-level core sibling set with CPUs 0 through 5.
- **Dependencies**: Interpreted alongside `physical_package_id` and per-CPU sibling files across CPUs 0..5.
- **Integration role**: Drives expected socket/package topology in generated capabilities XML.
- **Risks**: Range-style encoding must stay consistent with all CPUs in the same package; mismatch can create contradictory socket topology in tests.
- **Study notes**: Indicates a single package containing at least six logical CPUs in this fixture snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/topology/physical_package_id`

- **Purpose**: Fixture for sysfs physical socket/package ID of logical CPU 5.
- **Important symbols/configuration**: `0` places cpu5 in package/socket 0.
- **Dependencies**: Must align with `core_siblings_list` (`0-5`) and equivalent files for other CPUs in this test dataset.
- **Integration role**: Supports socket grouping logic used by libvirt capability discovery and XML serialization tests.
- **Risks**: Wrong package ID can silently alter expected NUMA/socket interpretation and invalidate fixture realism.
- **Study notes**: Combined with sibling list, this appears to model a single-socket test host.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread sibling list of logical CPU 5.
- **Important symbols/configuration**: `5` means no paired hyperthread sibling; cpu5 is alone in its thread-sibling set.
- **Dependencies**: Must be coherent with `core_id` and other CPUs’ `thread_siblings_list` values.
- **Integration role**: Encodes SMT topology expectations for libvirt parsing tests, affecting whether threads-per-core is interpreted as 1 or >1.
- **Risks**: If other fixture files imply SMT but this remains singleton, tests may capture an impossible hybrid topology.
- **Study notes**: Strong signal this fixture represents SMT disabled (or single-thread cores) for cpu5.

