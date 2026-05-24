# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu147/online

Source group: `group-031039-4ef3b0dd30b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu147/online`

- **Purpose**: Fixture value for per-CPU sysfs state in libvirt host-CPU tests. The file content is `0`, modeling `cpu147` as not online in this synthetic topology.
- **Important symbols/configuration**:
  - Value: `0` (offline state in sysfs-style `online` files).
  - Context set: parent fixture also provides aggregate CPU maps:
    - `cpu/online`: `16,24,40,48,72,104,112,120,128,136`
    - `cpu/present`: `16-31,40-55,72-79,104-143`
    - `cpu/kernel_max`: `2047`
- **Dependencies**:
  - Consumed indirectly via test harness path prefixing in [`virhostcputest.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c), where `SYSFS_SYSTEM_PATH` is wrapped to this fixture directory.
  - Read by libvirt host CPU map logic (through `virHostCPUGetMap()` and bitmap comparison to `cpu/online`).
- **Integration role**:
  - Part of `linux-deconf-cpus` scenario (`PPC64`) used to validate behavior with deconfigured/offline CPUs.
  - Per-CPU `online` entries provide fine-grained state alongside aggregate `cpu/online` and `cpu/present` files.
- **Risks**:
  - If per-CPU `online` values drift from aggregate files, tests may fail or become ambiguous about intended topology.
  - This fixture includes many offline CPU files; misinterpreting them as “present but hot-unplugged” vs “not present/deconfigured” is easy unless `cpu/present` is checked together.
- **Study notes**:
  - Analyze this file together with sibling aggregate files, not in isolation.
  - In this dataset, `cpu147` is outside `present` range (`104-143`) and marked `online=0`, consistent with a deconfigured CPU model.

