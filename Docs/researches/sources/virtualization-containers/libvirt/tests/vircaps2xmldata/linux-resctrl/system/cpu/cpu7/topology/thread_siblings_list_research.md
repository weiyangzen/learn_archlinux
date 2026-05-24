# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/topology/thread_siblings_list

Source group: `group-030954-f64e4c325ecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu7/topology/core_id`
- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for logical CPU 7 in libvirt `vircaps2xmldata` test data.
- **Important symbol/config**: `1` means CPU7 is mapped to core ID 1 (within its package namespace).
- **Dependencies**: Consumed by topology-parsing logic that reads sysfs-like files in tests.
- **Integration role**: Helps libvirt test capability-to-XML conversion preserve core-level placement metadata.
- **Risks**: If mismatched with sibling files, generated topology XML may be inconsistent or tests may validate unrealistic layouts.
- **Study notes**: Correlate with `thread_siblings_list` and `physical_package_id` to confirm expected SMT/package model.

### FILE: `.../cpu7/topology/core_siblings_list`
- **Purpose**: Fixture for package-level sibling mask/list for CPU7.
- **Important symbol/config**: `6-11` indicates CPUs 6 through 11 share the same physical package.
- **Dependencies**: Parsed together with `physical_package_id` and per-CPU topology data.
- **Integration role**: Drives socket/package grouping in capability synthesis and downstream XML assertions.
- **Risks**: Range encoding errors (`6-11`) can shift package boundaries and break NUMA/package expectations in tests.
- **Study notes**: Validate that all CPUs in 6-11 also report matching `physical_package_id`.

### FILE: `.../cpu7/topology/physical_package_id`
- **Purpose**: Fixture for socket/package ID for logical CPU7.
- **Important symbol/config**: `1` assigns CPU7 to physical package 1.
- **Dependencies**: Interpreted with `core_siblings_list` and other CPUs’ package IDs.
- **Integration role**: Confirms package identity used by libvirt when exporting host CPU topology to XML.
- **Risks**: Divergence from sibling masks causes ambiguous package mapping in tests.
- **Study notes**: Cross-check package 1 coverage against CPUs listed in `core_siblings_list`.

### FILE: `.../cpu7/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT thread siblings of logical CPU7.
- **Important symbol/config**: `7` indicates CPU7 has no additional thread sibling listed (single-threaded core view for this CPU in fixture).
- **Dependencies**: Evaluated with `core_id` and global CPU topology fixture set.
- **Integration role**: Influences whether libvirt models SMT pairing for this logical CPU in generated capabilities XML.
- **Risks**: If other CPUs imply SMT while this entry is singleton, topology may appear asymmetric (could be intentional test coverage).
- **Study notes**: Check corresponding CPU entries (especially same `core_id`) to determine whether singleton is deliberate edge-case data.

