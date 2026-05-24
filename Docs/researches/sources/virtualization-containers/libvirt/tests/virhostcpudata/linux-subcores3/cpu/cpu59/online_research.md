# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu59/online

Source group: `group-031745-7918a3f36f58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu59/online`

- **Purpose**
  - Fixture input for libvirt host-CPU sysfs emulation: this file represents `/sys/devices/system/cpu/cpu59/online` for dataset `linux-subcores3`.
  - Content `0` marks logical CPU 59 as offline in this test scenario.

- **Important symbols / configuration**
  - Only datum is `0` (offline flag).
  - Path-encoded identifiers matter: `cpu59` (CPU id 59) and dataset `linux-subcores3`.
  - In the same dataset, aggregate `[cpu/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/online)` lists online CPUs; `cpu59=0` is consistent with that bitmap.

- **Dependencies**
  - Consumed via sysfs path wrapping in host CPU tests in `[virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c)`.
  - Per-CPU `online` values are read by `virHostCPUGetOnline()` in `[virhostcpu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c)`.
  - Dataset-level CPU map comparison uses `[cpu/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/online)` through `virFileReadValueBitmap()`.

- **Integration role**
  - `linux-subcores3` is registered in tests as a “subcores, invalid configuration” case (see `[virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c)`), so this file contributes to an intentionally irregular/offline-thread topology for POWER subcore handling paths.
  - Helps exercise logic that distinguishes present CPUs from online CPUs and validates behavior under non-default subcore states.

- **Risks**
  - If per-CPU `cpu*/online` files and aggregate `cpu/online` drift out of sync, tests may fail in ways that obscure root cause.
  - Changing `0` to `1` would alter the topology assumptions for this invalid-subcore fixture and could silently weaken coverage of offline-thread handling.

- **Study notes**
  - Treat this as declarative fixture data, not executable logic.
  - When auditing similar files, verify three-way consistency: `cpu/present`, `cpu/online`, and each `cpuN/online`.

