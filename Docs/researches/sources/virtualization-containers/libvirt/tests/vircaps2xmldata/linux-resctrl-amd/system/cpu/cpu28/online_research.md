# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/online

Source group: `group-030199-70f8aa3eb04b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/online`

- **Purpose**
  - This fixture file models Linux sysfs CPU hotplug state for `cpu28` in a libvirt capability-conversion test dataset.
  - Content `1` indicates the CPU is **online/enabled**.

- **Important symbols/configuration**
  - Raw value: `1`
  - Effective meaning (sysfs convention): online CPU.
  - Path-scoped identifier: `cpu28` (per-CPU state in the test’s synthetic `/system/cpu/` tree).

- **Dependencies**
  - Depends on Linux sysfs semantics for `/sys/devices/system/cpu/cpu*/online` values (`0`/`1`).
  - Consumed by libvirt test logic under `vircaps2xmldata` that parses mocked host topology/capability data.

- **Integration role**
  - Contributes one data point in the AMD `linux-resctrl` fixture used to generate/validate expected capability XML.
  - Works in conjunction with sibling CPU directories/files; correctness is relational across the whole CPU set, not standalone.

- **Risks / gotchas**
  - A single-bit mismatch (`1` vs `0`) can alter detected active CPU topology and downstream XML expectations.
  - If sibling CPU online states are inconsistent with other topology files, tests may fail in non-obvious ways.

- **Study notes**
  - Treat this as declarative fixture data, not executable logic.
  - When debugging failures, diff this value against neighboring `cpu*/online` files and expected XML to trace topology deltas quickly.

