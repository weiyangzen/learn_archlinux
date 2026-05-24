# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu95/online

Source group: `group-031603-e2613525e7f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu95/online`

- **Purpose**: Fixture value for Linux CPU hotplug state in libvirt test data. The file content `0` represents this logical CPU as **offline**.
- **Important symbols/configuration**:  
  - Sole datum: `0` (boolean-like sysfs convention: `0=offline`, `1=online`).
- **Dependencies**:  
  - Used by test logic that emulates/parses `/sys/devices/system/cpu/cpu*/online` style files.
  - Semantics depend on Linux sysfs CPU state conventions.
- **Integration role**:  
  - Part of the `virhostcpudata` dataset for the `linux-subcores2` scenario.  
  - Helps validate that libvirt host CPU topology/state detection handles offline CPUs correctly (e.g., exclusion from active CPU sets).
- **Risks**:  
  - If parser/test expects only online CPUs, this entry can expose edge-case bugs (index gaps, wrong counts, bad affinity masks).  
  - Any mismatch between fixture naming (`cpu95`) and expected topology could cause brittle tests.
- **Study notes**:  
  - Confirm companion fixture files for `cpu95` (topology/thread siblings/present maps) to see how offline state is reconciled.  
  - Check tests asserting behavior for offline CPUs to ensure this fixture is actually exercised.

