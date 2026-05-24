# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu27/online

Source group: `group-031067-a89db4b364f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu27/online`

- **Purpose**: Test fixture value indicating CPU27 is **offline** in a mocked Linux CPU topology snapshot (`online` = `0`).
- **Important symbols/configuration**:  
  - File content: `0`  
  - In Linux `sysfs` conventions, `online=0` typically means the CPU is present but not currently active.
- **Dependencies**:  
  - Consumed by libvirt test logic that parses host CPU state from fixture trees under `tests/virhostcpudata/...`.
  - Semantics depend on Linux CPU hotplug/sysfs conventions.
- **Integration role**:  
  - Helps validate that host CPU discovery/normalization handles mixed online/offline CPUs correctly (especially non-boot CPUs like `cpu27`).
- **Risks**:  
  - If parser assumes all listed CPUs are online, this fixture should expose that bug.  
  - Ambiguity risk is low here, but correctness depends on pairing with sibling fixture files (`present`, `possible`, per-CPU dirs).
- **Study notes**:  
  - Treat this as a boolean-like state input, not capacity/performance data.  
  - Cross-check with other CPUs in the same fixture to understand expected aggregate online CPU set.

