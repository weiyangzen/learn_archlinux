# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/online

Source group: `group-031660-2d473926d655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/online)

- **Purpose**: Minimal test-fixture leaf representing Linux CPU online state for logical CPU `136` in the `linux-subcores3` host-CPU dataset.
- **Important symbols/configuration**: File content is exactly `1` (with trailing newline), which conventionally means “CPU is online/enabled.”
- **Dependencies**: Not standalone; meaningful only with sibling fixture data under the same CPU directory, especially topology files such as:
  - [core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/core_id) = `2272`
  - [physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/physical_package_id) = `17`
  - [core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/core_siblings_list) = `128,136,152-159`
  - [thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/thread_siblings_list) = `136`
- **Integration role**: Likely consumed by libvirt test code that emulates/parses `/sys/devices/system/cpu/cpu*/online`; this entry ensures CPU `136` is treated as present/active when building host CPU topology and subcore behavior.
- **Risks**: High fixture sensitivity to tiny format changes (`1` vs `1\n`, whitespace, missing file). If adjacent CPUs differ (`0`), tests may depend on exact online/offline distribution; changing one value can shift expected topology masks.
- **Study notes**: Compare with nearby CPU fixtures (for example `cpu135/online` is `0`) to understand how `linux-subcores3` encodes mixed online states and what test assertions expect from that mix.

