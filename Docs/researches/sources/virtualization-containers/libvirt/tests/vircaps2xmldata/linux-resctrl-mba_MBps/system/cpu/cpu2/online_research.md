# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/online

Source group: `group-030611-fa89f48ce1ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/online`

- **Purpose**
  - Test-fixture leaf file representing CPU2 online state in a mocked Linux sysfs tree used by libvirt `vircaps2xml` tests (resctrl/MBA MBps scenario).

- **Important symbols / configuration**
  - File content is exactly `1`, which in Linux `cpu*/online` semantics indicates the CPU is online/enabled.

- **Dependencies**
  - Consumed indirectly by test code that reads sysfs-like CPU topology/state data.
  - Depends on expected Linux sysfs conventions (`0`/`1` values for offline/online).

- **Integration role**
  - Helps drive capability/XML generation behavior by making CPU2 visible as active in this specific fixture.
  - Works with sibling fixture files under the same `system/cpu/` tree to model full host CPU state.

- **Risks**
  - Extremely brittle to fixture path/value mismatches: changing `1` to `0` can alter expected capabilities output.
  - Low self-documentation: meaning relies on Linux/sysfs knowledge and surrounding fixture structure.

- **Study notes**
  - Validate together with neighboring `cpu*/online` files and expected `vircaps2xml` output to understand how online CPUs affect generated capabilities.
  - If a test fails around CPU availability/count, this file is a high-signal check point.

