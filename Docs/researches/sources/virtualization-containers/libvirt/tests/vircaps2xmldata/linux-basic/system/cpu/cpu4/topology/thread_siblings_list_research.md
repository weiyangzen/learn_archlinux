# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu4/topology/thread_siblings_list

Source group: `group-029850-e57fe6c910cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu4/topology/core_id`

- **Purpose:** Test fixture value for Linux sysfs CPU topology, giving logical CPU `cpu4`’s core identifier.
- **Important symbol/config:** `core_id = 4`.
- **Dependencies:** Read together with sibling topology files under `cpu4/topology/*` by libvirt `vircaps2xmldata` test data loaders.
- **Integration role:** Helps validate how libvirt maps per-CPU topology into capabilities XML.
- **Risks:** If interpreted as globally unique across sockets (instead of package-local), topology mapping bugs can appear.
- **Study notes:** Here `core_id` matches CPU index (`4`), but that is not universally true across systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu4/topology/core_siblings_list`

- **Purpose:** Encodes CPUs sharing the same physical package/socket as `cpu4`.
- **Important symbol/config:** `core_siblings_list = 4-7`.
- **Dependencies:** Depends on Linux sysfs list semantics (`N-M` range format); correlated with `physical_package_id`.
- **Integration role:** Used to test socket-level grouping in capability generation.
- **Risks:** Parser errors around range syntax (`4-7`) can miscompute socket membership.
- **Study notes:** This fixture implies socket/package containing logical CPUs 4,5,6,7.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu4/topology/physical_package_id`

- **Purpose:** Identifies which CPU package/socket `cpu4` belongs to.
- **Important symbol/config:** `physical_package_id = 1`.
- **Dependencies:** Should align with `core_siblings_list` and other CPUs’ package IDs in the same dataset.
- **Integration role:** Drives package/socket count and CPU-to-socket mapping in generated XML.
- **Risks:** Off-by-one or mixed numbering assumptions (0-based vs 1-based) can break topology assertions.
- **Study notes:** Combined with `core_siblings_list=4-7`, this models a second package (ID 1).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu4/topology/thread_siblings_list`

- **Purpose:** Encodes SMT thread siblings for `cpu4` (logical CPUs in same core).
- **Important symbol/config:** `thread_siblings_list = 4`.
- **Dependencies:** Parsed with same list-format logic as other sibling-list files.
- **Integration role:** Validates thread/core topology derivation (threads-per-core) in test conversion.
- **Risks:** Treating singleton lists incorrectly may falsely infer SMT is enabled.
- **Study notes:** Singleton `4` indicates no sibling hyperthread for this CPU in the fixture (1 thread/core for this core).

