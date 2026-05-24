# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/topology/thread_siblings_list

Source group: `group-030918-37b2f4dd3f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/topology/core_id`

- **Purpose**: Test fixture value for `/sys/.../cpu11/topology/core_id`; identifies CPU11’s core index within its package.
- **Important symbol/config**: `5` (core ID).
- **Dependencies**: Consumed with sibling/package topology files in the same fixture tree.
- **Integration role**: Helps libvirt capability parsing map logical CPU11 to core-level topology in `vircaps2xml` test generation.
- **Risks**: If inconsistent with sibling lists (`core_siblings_list`, `thread_siblings_list`), tests may validate an impossible topology.
- **Study notes**: Core ID is local to package, not globally unique across all sockets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package/socket as CPU11.
- **Important symbol/config**: `6-11` (package-level sibling CPU set).
- **Dependencies**: Must align with `physical_package_id=1` and the other CPUs’ topology files in this synthetic sysfs dataset.
- **Integration role**: Drives socket/package topology reconstruction during libvirt test parsing.
- **Risks**: Range format parsing edge cases (`N-M`) and cross-file mismatch can cause incorrect socket grouping.
- **Study notes**: This indicates a 6-CPU package slice (logical CPUs 6 through 11) in the fixture model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Fixture for CPU11’s socket/package identifier.
- **Important symbol/config**: `1` (package ID).
- **Dependencies**: Should be consistent with `core_siblings_list` for CPU11 and peer CPUs in package 1.
- **Integration role**: Used by libvirt topology discovery to build socket-level CPU layout in expected capabilities XML.
- **Risks**: Wrong package ID silently shifts CPU11 into a different socket model, invalidating expected topology.
- **Study notes**: Package IDs are platform-specific labels; tests rely on internal consistency, not absolute numbering semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings of CPU11.
- **Important symbol/config**: `11` (only itself listed).
- **Dependencies**: Interpreted alongside `core_id`; suggests no hyperthread pair for this logical CPU in fixture data.
- **Integration role**: Influences whether libvirt test logic treats CPU11 as single-threaded core context vs SMT pair.
- **Risks**: If other CPUs imply SMT while this does not, topology may become asymmetric (possibly intentional in tests).
- **Study notes**: Single-entry sibling list is a valid kernel-style representation for non-SMT or disabled sibling cases in fixtures.

