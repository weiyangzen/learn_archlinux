# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu21/topology/thread_siblings_list

Source group: `group-032057-68a7fea52427`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu21/topology/core_id`
- Purpose: Sysfs fixture value for CPU21’s `core_id` in `linux-test8`; used to emulate `/sys/devices/system/cpu/...` during host CPU topology tests.
- Important symbol/configuration: Value is `5` (logical core identifier for CPU21 in this synthetic topology).
- Dependencies: Read by `virHostCPUGetCore()` in [`virhostcpu.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c), with test redirection enabled by `virFileWrapperAddPrefix()` in [`virhostcputest.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c).
- Integration role: Contributes to per-socket core bitmap accounting when libvirt derives host topology (`sockets/cores/threads`) from sysfs.
- Risks: If `core_id` values are inconsistent with sibling/topology files, core counts can be skewed even if thread counts still parse.
- Study notes: In this fixture, CPU17 shares `thread_siblings_list` with CPU21 but has `core_id=4`, so this dataset likely exercises non-trivial/edge topology handling.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu21/topology/physical_package_id`
- Purpose: Fixture for CPU21’s socket/package identity.
- Important symbol/configuration: Value is `1` (CPU21 belongs to package/socket 1).
- Dependencies: Parsed by `virHostCPUGetSocket()` in [`virhostcpu.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c); falls back to `0` only when missing/negative, which is not the case here.
- Integration role: Determines socket grouping before core/thread aggregation, affecting host topology exported by capability paths under test.
- Risks: Wrong package ID would misplace CPU21 into another socket, distorting NUMA/socket-level topology expectations.
- Study notes: Matches nearby CPUs in this region of `linux-test8` that are also on package `1`, indicating a multi-socket synthetic host.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu21/topology/thread_siblings_list`
- Purpose: Fixture for SMT/thread sibling bitmap list of CPU21.
- Important symbol/configuration: Value is `17,21` (CPU21 is sibling-paired with CPU17).
- Dependencies: Parsed by `virHostCPUGetSiblingsList()` and counted via `virHostCPUCountThreadSiblings()` in [`virhostcpu.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c).
- Integration role: Drives detected `threads` per core (max sibling count seen while scanning CPUs), which feeds final host CPU topology math.
- Risks: Invalid list syntax or asymmetric sibling declarations across CPUs can cause parse failure or unrealistic thread topology.
- Study notes: With `cpu/online` and `cpu/present` both `0-63`, this sibling list participates in a fully online 64-CPU topology fixture rather than hotplug/offline edge behavior.

