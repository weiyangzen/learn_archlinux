# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu130/online

Source group: `group-031288-f60509746887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu130/online`

- **Purpose**
  - Test fixture data point representing Linux sysfs CPU online state for logical CPU `130`.
  - Value `0` indicates this CPU is **offline** in the captured host CPU dataset.

- **Important symbols / configuration**
  - File name `online` matches Linux convention `/sys/devices/system/cpu/cpu*/online`.
  - Content:
    - `0` → CPU disabled/offline
    - (implicitly, `1` would mean online)

- **Dependencies**
  - Consumed by libvirt test code that parses mocked sysfs CPU topology/state trees (`virhostcpudata` tests).
  - Depends on test harness correctly mapping directory names (`cpu130`) to logical CPU IDs.

- **Integration role**
  - Contributes one leaf datum in a larger topology/state fixture (`linux-subcores1`).
  - Helps validate behavior when some CPUs exist but are not schedulable/online.

- **Risks / edge cases**
  - If parser assumes all discovered CPUs are online, this fixture should expose that bug.
  - Single-character file content is brittle to whitespace/newline handling in parsers.

- **Study notes**
  - This file alone carries only state, not topology metadata; interpretation requires sibling files in the same fixture tree.
  - Useful to compare with nearby `cpu*/online` entries to understand expected mixed online/offline scenarios.

