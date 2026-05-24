# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/present

Source group: `group-029839-cb67ff13e1c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/online`

- **Purpose**: Test fixture content representing Linux CPU online mask for a basic system profile.
- **Important symbols/configuration**: Single cpulist token `0-15` (Linux range syntax), meaning CPUs 0 through 15 are online.
- **Dependencies**: Consumed by libvirt test code that parses sysfs-like CPU list files in `vircaps2xml` data-driven tests.
- **Integration role**: Helps validate capability generation logic from host CPU topology/state inputs, specifically the “online CPUs” path.
- **Risks/edge cases**:  
  - Fixture only covers a contiguous range; does not exercise sparse lists (e.g., `0-3,8-11`) or hotplug/offline scenarios.  
  - If parser/test logic assumes exact formatting, alternate valid whitespace/newline variants are untested.
- **Study notes**: Compare behavior against `present` fixture to confirm whether tests distinguish “physically present” vs “currently online” CPUs.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/present`

- **Purpose**: Test fixture content representing Linux CPU present mask (CPUs recognized as present by kernel).
- **Important symbols/configuration**: Same cpulist value `0-15`, indicating CPUs 0 through 15 are present.
- **Dependencies**: Same parsing path as `online`; relies on cpulist parser used in host capability extraction tests.
- **Integration role**: Baseline case where `present == online`, supporting expected “all CPUs available” behavior in generated caps data.
- **Risks/edge cases**:  
  - No coverage for divergence between `present` and `online` (important for CPU hotplug/power management behavior).  
  - No non-contiguous or large-index cpulist stress.
- **Study notes**: This pair likely encodes a “simple healthy host” assumption; additional fixtures would be needed to test topology/state mismatches.

