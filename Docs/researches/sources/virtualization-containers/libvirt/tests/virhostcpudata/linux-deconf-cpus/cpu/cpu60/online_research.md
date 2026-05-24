# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu60/online

Source group: `group-031106-9939dd491c85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu60/online`

- **Purpose:** Test fixture for mocked Linux sysfs CPU state; content `0` marks logical CPU 60 as offline.
- **Important symbols/config:** Mirrors `/sys/devices/system/cpu/cpu60/online`, which is read by `virHostCPUGetOnline()` in [virhostcpu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c:914).
- **Dependencies:** Consumed indirectly through sysfs path prefixing in [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:163), where tests run against `linux-deconf-cpus` fixture data.
- **Integration role:** One element of a larger deconfigured-CPU scenario (`linux-deconf-cpus`); it must stay consistent with aggregate `cpu/online` bitmap data and neighboring `cpu*/online` files.
- **Risks:** Drift between per-CPU `online` files and aggregate `cpu/online` can create contradictory fixture behavior; tiny scalar fixtures are also sensitive to formatting/parsing assumptions.
- **Study notes:** For debugging, verify consistency among:
  - `cpu/cpu60/online` (per-CPU state),
  - `cpu/online` (global bitmap),
  - `virHostCPUGetOnline()` / `virHostCPUGetOnlineBitmap()` and `linuxTestHostCPUGetMap()` paths.

