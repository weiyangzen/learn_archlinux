# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/present

Source group: `group-031172-6cfc7b61b2d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/online`

- **Purpose**: Test fixture emulating Linux sysfs CPU online-mask content (`/sys/devices/system/cpu/online`) for a synthetic host dataset.
- **Key symbols/configuration**: Single range string `0-15`, meaning CPUs 0 through 15 are online.
- **Dependencies**: Parsed by libvirt test code that reads CPU mask/range formats from fixture trees under `virhostcpudata`.
- **Integration role**: Provides the “online CPUs” view used when validating host CPU topology/discovery logic in the `linux-high-ids` scenario.
- **Risks/edge cases**:
  - Only covers a contiguous range; does not exercise sparse masks (e.g., `0-3,8,10-11`) or offline gaps.
  - Value matches `present`, so this fixture does not test partial online state.
- **Study notes**: Compare with sibling fixtures in other scenarios to understand which tests target high CPU IDs vs online/offline divergence.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/present`

- **Purpose**: Test fixture emulating Linux sysfs CPU present-mask content (`/sys/devices/system/cpu/present`) for the same synthetic host dataset.
- **Key symbols/configuration**: Single range string `0-15`, meaning CPUs 0 through 15 are physically present.
- **Dependencies**: Consumed alongside `online` by libvirt host CPU data parsing tests.
- **Integration role**: Establishes baseline CPU inventory for the `linux-high-ids` fixture set; used to validate present-vs-online handling paths.
- **Risks/edge cases**:
  - Identical to `online`; cannot detect bugs where parser conflates present and online because expected values coincide.
  - No coverage for hotplug-style “present but offline” CPUs.
- **Study notes**: Useful as a control fixture; deeper behavior likely tested in other fixture directories where `present` and `online` differ.

