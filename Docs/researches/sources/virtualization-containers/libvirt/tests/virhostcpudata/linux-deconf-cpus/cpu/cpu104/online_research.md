# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/online

Source group: `group-030987-c4c21211e2be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/online`

- **Purpose**
  - Fixture input for libvirt Linux host-CPU sysfs emulation: this file represents `/sys/devices/system/cpu/cpu104/online` for the `linux-deconf-cpus` test dataset.
  - Content is `1`, meaning CPU 104 is explicitly marked online.

- **Important symbols / configuration**
  - File value: `1` (online flag).
  - Consumed by `virHostCPUGetOnline()` reading `"%s/cpu/cpu%u/online"` in [virhostcpu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c:914).
  - Missing per-CPU `online` file is treated as online (`ret == -2 -> tmp = 1`), so explicit `0` files are required to model offline CPUs.

- **Dependencies**
  - Depends on test file-wrapper prefixing (`SYSFS_SYSTEM_PATH`) in [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:333).
  - Coexists with topology fixtures under `cpu104/topology/*` and aggregate bitmap file `cpu/online` in the same dataset.

- **Integration role**
  - Participates in `deconf-cpus` host CPU capability tests (registered in [virhostcputest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:280)).
  - Affects code paths that enumerate/filter CPUs by online state, e.g. fake NUMA CPU population in [capabilities.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/conf/capabilities.c:1739).

- **Risks**
  - Inconsistency risk if per-CPU `online` files and aggregate `cpu/online` bitmap diverge.
  - Because absence implies online, deleting this file would not simulate offline behavior; it would still read as online.

- **Study notes**
  - This fixture currently aligns with dataset-wide `cpu/online` (CPU 104 included).
  - For future negative/offline scenarios, use explicit `0` in per-CPU files and verify expected outputs for both map-based and per-CPU readers.

