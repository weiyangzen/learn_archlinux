# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu13/online

Source group: `group-031472-81e063f6ea3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu13/online`

- **Purpose**: Test fixture data representing Linux CPU hotplug state for logical CPU 13 in the `linux-subcores2` host CPU dataset.
- **Observed content**: `0` (single scalar value).
- **Important symbols/configuration**:
  - `online=0` conventionally means this logical CPU is **offline** (not schedulable).
  - No additional metadata, keys, or formatting are present.
- **Dependencies**:
  - Consumed by test code that parses sysfs-like CPU topology/state files (likely mirroring `/sys/devices/system/cpu/cpu*/online` semantics).
  - Meaning depends on companion files in the same fixture tree (topology, siblings, package/core mappings, etc.).
- **Integration role**:
  - Provides a negative/offline CPU case so host CPU discovery logic can verify filtering/handling of offline subcores.
  - Helps validate behavior when CPU indices exist but are not active.
- **Risks / edge cases**:
  - If parser assumes all listed CPUs are online, this value can expose bugs in counting/placement logic.
  - Ambiguity risk is low here, but correctness depends on whether tests distinguish “missing `online` file” vs explicit `0`.
- **Study notes**:
  - Cross-check how neighboring CPUs in this fixture are marked to understand intended mixed online/offline pattern.
  - Verify whether libvirt test expectations treat offline CPUs as excluded from capacity/topology outputs.

