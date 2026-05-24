# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu4/online

Source group: `group-030290-f1262a238cdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu4/online`

**Purpose**
- Test fixture value representing whether logical CPU `cpu4` is online in a mocked Linux sysfs tree.

**Important symbols/configuration**
- File content: `1`
- In Linux `/sys/devices/system/cpu/cpuX/online` semantics, `1` means the CPU is online (enabled/available to scheduler).

**Dependencies**
- Consumed by libvirt test logic that reads synthetic host CPU topology/state from this fixture directory (`vircaps2xmldata` test dataset).
- Implicit dependency on kernel/sysfs conventions for `online` values (`0`/`1`).

**Integration role**
- Contributes to capability/caps XML generation tests for the AMD + `resctrl` scenario by ensuring `cpu4` is treated as active during probe/parsing.
- Affects expected CPU availability in generated capabilities output.

**Risks**
- If changed to `0`, tests may silently shift expected topology/availability behavior.
- Minimal standalone risk, but consistency risk if sibling `cpu*/online` fixtures don’t match intended topology.

**Study notes**
- This is a scalar state fixture, not executable logic.
- Best read alongside adjacent `cpu*` entries and expected `vircaps` XML outputs to understand why `cpu4` must be online in this scenario.

