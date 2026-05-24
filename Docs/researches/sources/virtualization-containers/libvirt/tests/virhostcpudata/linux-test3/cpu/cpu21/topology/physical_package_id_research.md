# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu21/topology/physical_package_id

Source group: `group-031843-2edbd2b7ce0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu21/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu21/topology/core_id)
- Purpose: Fixture leaf emulating Linux sysfs `.../cpu21/topology/core_id` for `linux-test3`; value is `5`.
- Important symbols/configuration: `core_id=5` is the core index within a package, not a global CPU id.
- Dependencies: Consumed indirectly by `virHostCPUGetInfoPopulateLinux()` via sysfs path remapping in [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:163) and [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:170).
- Integration role: Participates in topology reconstruction for `linux-test3` (registered in [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:286)); helps derive aggregate sockets/cores/threads checked against `linux-x86_64-test3.expected`.
- Risks: Changing this scalar can silently alter inferred thread/core grouping and break expected host CPU summary output.
- Study notes: In this fixture, `core_id=5` appears across multiple packages (`cpu20/21/22/23` and `cpu44/45/46/47`), indicating repeated per-socket core numbering.

### FILE 2: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu21/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu21/topology/physical_package_id)
- Purpose: Fixture leaf emulating Linux sysfs `.../cpu21/topology/physical_package_id`; value is `3`.
- Important symbols/configuration: `physical_package_id=3` maps `cpu21` to socket/package 3 in the synthetic host topology.
- Dependencies: Read through the same sysfs-wrapper test path as above (`virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)` in [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:170)).
- Integration role: Defines socket placement used by topology parsing logic when computing node/socket/core/thread counts for `linux-test3`.
- Risks: Inconsistent package ids across CPUs can produce invalid socket distribution and expected-output mismatches; hard to notice because each file is only a single integer.
- Study notes: `cpu21` (`core_id=5`, `package=3`) aligns with `cpu45` having the same pair, suggesting a sibling/hyperthread-style pairing within socket 3 for core 5.

