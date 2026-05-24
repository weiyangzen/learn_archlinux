# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/online

Source group: `group-030667-e05ad508cd9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/online`

- **Purpose**
  - Test-fixture leaf that represents the Linux sysfs `online` state for logical CPU 27 in a mocked host tree used by libvirt capability parsing tests.

- **Important symbols / configuration**
  - File content is a single value: `1`.
  - In Linux sysfs conventions, `1` means the CPU is online/enabled.

- **Dependencies**
  - Consumed indirectly by libvirt test logic that reads mocked `/system/cpu/...` files when generating/parsing capability XML (`vircaps2xml` test data path).
  - Semantics depend on kernel/sysfs conventions for CPU online state.

- **Integration role**
  - Contributes one per-CPU state input in the `linux-resctrl-mba_MBps` dataset, helping model a host where CPU 27 is available for scheduling/resource control assumptions during capability generation.

- **Risks / limitations**
  - Single-bit state only; no topology, hotplug history, or transient states.
  - If test expectations assume all CPUs online, this file reinforces that path and may miss offline-CPU edge cases.

- **Study notes**
  - When reviewing adjacent fixture files, compare `online` values across CPUs to identify whether this dataset exercises heterogeneous online/offline scenarios or only the “all online” baseline.

