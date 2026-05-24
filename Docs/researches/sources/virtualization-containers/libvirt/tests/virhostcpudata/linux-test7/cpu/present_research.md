# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/present

Source group: `group-031978-cf501418856b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/online`

- **Purpose**: Test fixture value representing Linux CPU online mask for the `linux-test7` host dataset.
- **Important symbols/configuration**: Contains `0-23`, i.e., CPUs 0 through 23 are online (24 logical CPUs).
- **Dependencies**: Consumed by libvirt test logic that parses CPU range-list syntax (same format as `/sys/devices/system/cpu/online`).
- **Integration role**: Paired with other `virhostcpudata` fixture files to emulate host CPU topology/state during unit/integration tests.
- **Risks**:
  - Only exercises a **single contiguous range** case; does not cover sparse masks (e.g., `0-3,8-11`) or offline gaps.
  - If parser/regression issues occur only on complex masks, this fixture will not catch them.
- **Study notes**:
  - Use this as a baseline “all CPUs online” scenario.
  - Compare with fixtures where `online != present` to validate hotplug/offline handling paths.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/present`

- **Purpose**: Test fixture value representing Linux CPU present mask for the same `linux-test7` dataset.
- **Important symbols/configuration**: Contains `0-23`, meaning CPUs 0 through 23 are physically/logically present.
- **Dependencies**: Parsed by host CPU discovery code expecting Linux cpulist syntax (analogous to `/sys/devices/system/cpu/present`).
- **Integration role**: Defines the available CPU index space for this synthetic host profile; combined with `online` to model effective CPU availability.
- **Risks**:
  - Here `present` matches `online`, so test coverage omits present-but-offline states.
  - No coverage for non-contiguous present sets or architecture-specific numbering quirks.
- **Study notes**:
  - In this fixture, effective host CPU set is straightforward: all present CPUs are online.
  - For deeper parser/state validation, pair with datasets containing mismatched or fragmented masks.

