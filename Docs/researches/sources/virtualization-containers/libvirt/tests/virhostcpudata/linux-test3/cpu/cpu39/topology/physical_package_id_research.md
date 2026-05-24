# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu39/topology/physical_package_id

Source group: `group-031881-af2c6f09159c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu39/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu39/topology/core_id)
- **Purpose**: Test-fixture datum for CPU topology; records Linux-reported `core_id` for logical CPU `cpu39`.
- **Value**: `3`.
- **Important symbols/config**: `core_id` is a kernel topology attribute (normally from `/sys/devices/system/cpu/.../topology/core_id`); used to group sibling threads into the same physical core.
- **Dependencies**: Consumed by libvirt test code that parses `virhostcpudata` fixture trees (exact parser file not provided here).
- **Integration role**: Works with sibling files like `physical_package_id` to reconstruct expected socket/core/thread layout in `linux-test3`.
- **Risks**: Topology IDs are platform-specific and not globally meaningful; brittle if fixture values are edited without corresponding sibling CPUs.
- **Study notes**: Interpret only relative to this fixture dataset; `core_id=3` does not imply “core #4 overall,” only local kernel ID within package context.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu39/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu39/topology/physical_package_id)
- **Purpose**: Test-fixture datum for CPU topology; records socket/package assignment for logical CPU `cpu39`.
- **Value**: `1`.
- **Important symbols/config**: `physical_package_id` maps a logical CPU to a physical CPU package (socket).
- **Dependencies**: Used alongside `core_id` and other CPU entries in the same fixture tree to validate host topology detection behavior.
- **Integration role**: Indicates `cpu39` belongs to package/socket `1`, supporting multi-socket topology expectations in tests.
- **Risks**: If package IDs across CPUs are inconsistent with expected topology, tests may fail in ways that look like parser bugs but are fixture-data errors.
- **Study notes**: Package IDs are integer labels from kernel topology, not guaranteed contiguous or portable across machines; fixture coherence across all `cpu*/topology/*` files is critical.

