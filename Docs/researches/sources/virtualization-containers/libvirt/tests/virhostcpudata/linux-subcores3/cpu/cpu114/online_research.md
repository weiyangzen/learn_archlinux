# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu114/online

Source group: `group-031635-a378f233805d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu114/online`

- **Purpose**
  - Test-fixture value representing the Linux CPU hotplug `online` state for logical CPU `114`.
  - Content `0` indicates this CPU is **offline** in the captured host CPU topology snapshot.

- **Important symbols / configuration**
  - Raw value: `0`
  - Interpreted via Linux sysfs convention (typically `/sys/devices/system/cpu/cpu114/online`):  
    - `1` = online, `0` = offline.

- **Dependencies**
  - Consumed by libvirt test logic under `virhostcpudata` that parses sysfs-like fixture trees.
  - Semantics depend on Linux kernel CPU hotplug interface conventions.

- **Integration role**
  - Contributes one per-CPU state input to a larger synthetic/recorded topology (`linux-subcores3`).
  - Likely used to verify that libvirt correctly excludes or handles offline CPUs when building host CPU/subcore data.

- **Risks / edge cases**
  - If parser assumes all listed CPUs are online, this value can expose bugs in topology counting or pinning logic.
  - Offline CPUs in fixtures can drift from expected totals if sibling fixture files are inconsistent.

- **Study notes**
  - Cross-check sibling `cpu*/online` files to confirm intended online/offline pattern.
  - Verify corresponding expected outputs in this test case account for CPU 114 being offline.

