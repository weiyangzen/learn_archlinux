# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu95/online

Source group: `group-031145-41dd9f19886e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu95/online`

- **Purpose**
  - Test-fixture value for Linux CPU sysfs `online` state of logical CPU `95` in libvirt host CPU data tests.
  - The content `0` indicates this CPU is **offline** for this scenario.

- **Important symbols / configuration**
  - File value: `0`
  - Path semantics imply: `cpu95` + `online` mirrors `/sys/devices/system/cpu/cpu95/online`.

- **Dependencies**
  - Consumed by libvirt test logic that parses synthetic host CPU topology/state from fixture directories.
  - Depends on Linux-style convention where `online` is `0` (offline) or `1` (online).

- **Integration role**
  - Helps validate handling of deconfigured/offline CPUs in host CPU discovery code.
  - Likely participates in expected CPU mask/count behavior when enumerating usable CPUs.

- **Risks**
  - If parser assumes all present CPUs are online, this fixture should expose that bug.
  - Ambiguity risk if test code conflates “absent CPU directory” vs “present but offline (`0`)”.

- **Study notes**
  - Cross-check sibling fixtures (other `cpu*/online` files) to understand intended online/offline pattern.
  - Verify downstream assertions: whether CPU95 is excluded from active sets but still recognized as present hardware.

