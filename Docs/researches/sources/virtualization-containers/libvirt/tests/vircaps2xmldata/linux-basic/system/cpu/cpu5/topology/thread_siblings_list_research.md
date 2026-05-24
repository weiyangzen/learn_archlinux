# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu5/topology/thread_siblings_list

Source group: `group-029851-603b659ff647`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu5/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology sysfs field `core_id` for logical CPU `cpu5`.
- **Observed value**: `5`.
- **Important symbols/config**: `core_id` identifies the core index within a package/socket (kernel topology export).
- **Dependencies**: Interpreted alongside sibling/package files in the same `cpu5/topology/` directory.
- **Integration role**: Input to `vircaps2xmldata` test data path; helps validate libvirt’s host CPU topology parsing/serialization.
- **Risks**: If inconsistent with sibling/package fixtures, tests may validate impossible topology or hide parser bugs.
- **Study notes**: Compare with nearby CPUs (`cpu4`, `cpu6`, etc.) to confirm whether IDs are per-core unique or patterned across sockets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu5/topology/core_siblings_list`

- **Purpose**: Fixture for sysfs `core_siblings_list` of logical CPU `cpu5`.
- **Observed value**: `4-7`.
- **Important symbols/config**: CPU list/range syntax indicates CPUs in the same physical package (socket-level sibling mask).
- **Dependencies**: Must align with `physical_package_id` and global CPU numbering in this test dataset.
- **Integration role**: Used by topology detection logic to infer socket membership and package boundaries in generated capabilities XML.
- **Risks**: Incorrect range can misrepresent socket size and skew NUMA/topology expectations in tests.
- **Study notes**: Cross-check all CPUs listed (`4,5,6,7`) for matching `physical_package_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu5/topology/physical_package_id`

- **Purpose**: Fixture for sysfs `physical_package_id` for `cpu5`.
- **Observed value**: `1`.
- **Important symbols/config**: Package/socket identifier exported by kernel topology.
- **Dependencies**: Should be consistent with `core_siblings_list` and other CPUs in socket `1`.
- **Integration role**: Contributes to libvirt host capability modeling of sockets/packages.
- **Risks**: Mismatch with sibling lists may cause contradictory topology in test expectations.
- **Study notes**: Validate that CPUs in `core_siblings_list` share `physical_package_id=1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu5/topology/thread_siblings_list`

- **Purpose**: Fixture for sysfs `thread_siblings_list` for `cpu5`.
- **Observed value**: `5`.
- **Important symbols/config**: Thread-sibling mask for SMT; single value implies no paired hyperthread sibling for this logical CPU in fixture data.
- **Dependencies**: Correlates with `core_id` and expected SMT behavior across dataset.
- **Integration role**: Helps test whether libvirt correctly handles non-SMT or single-thread-per-core topology inputs.
- **Risks**: If the broader fixture intends SMT, this singleton would be inconsistent and could invalidate topology assumptions.
- **Study notes**: Check neighboring CPU thread sibling files to confirm whether this test models SMT disabled/absent or mixed topology.

