# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/online

Source group: `group-030709-5eb8791f1bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/online`

- **Purpose**
  - Fixture value for Linux sysfs CPU hotplug state in a libvirt test dataset.
  - `1` indicates `cpu32` is **online**.

- **Important symbols / configuration**
  - Only content: `1` (newline-terminated).
  - Interpreted as the standard `/sys/.../cpu*/online` boolean-like state (`0`/`1`).

- **Dependencies**
  - Consumed by libvirt test logic that parses mocked sysfs CPU topology/state.
  - Depends on Linux sysfs semantics for CPU online status.

- **Integration role**
  - Part of `vircaps2xmldata` input tree for the `linux-resctrl-mba_MBps` scenario.
  - Helps shape expected host capability/cpu-map output by marking this logical CPU as active.

- **Risks**
  - If changed to `0` or malformed, capability derivation in the fixture may diverge (CPU count/topology expectations can shift).
  - Sparse single-value files are easy to overlook in fixture updates, causing subtle test mismatches.

- **Study notes**
  - In kernel/sysfs conventions, `online=1` means schedulable CPU; `0` means hot-unplugged/offline.
  - When reviewing related fixtures, verify consistency across sibling `cpu*/online` files to avoid contradictory topology states.

