# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/online

Source group: `group-030185-b9608d9ae585`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/online`

- **Purpose**
  - Fixture for Linux sysfs CPU state: models `/sys/devices/system/cpu/cpu26/online`.
  - Value `1` encodes that logical CPU 26 is online/enabled in this AMD `linux-resctrl` test snapshot.

- **Important symbols / configuration**
  - Sole payload: literal `1` (online).
  - Semantically paired with higher-level CPU range fixtures in same tree (`system/cpu/online` and `system/cpu/present`, both `0-63`), so this file represents per-CPU consistency with that global state.

- **Dependencies**
  - Consumed by libvirt test machinery that reads fixture trees as synthetic sysfs input for `vircaps2xml` capability generation tests.
  - Implicit dependency on neighboring per-CPU topology/cache fixture files (`cpu26/topology/*`, `cpu26/cache/*`) to form a coherent CPU model.

- **Integration role**
  - Helps determine which CPUs are considered active during capability discovery and NUMA/topology interpretation.
  - Supports validation that XML/caps generation handles AMD host CPU inventory with all listed CPUs online.

- **Risks**
  - Any mismatch between per-CPU `online` values and aggregate ranges (`system/cpu/online`, `present`) can create unrealistic fixtures and flaky/invalid expectations.
  - Minimal single-value files are easy to accidentally alter (e.g., whitespace/newline quirks), which may affect strict parsers in tests.

- **Study notes**
  - In Linux sysfs conventions, `1` means online and `0` means offline for hotpluggable CPUs.
  - This fixture appears to follow an “all CPUs online” dataset pattern (`cpu24..cpu28` checked, all `1`; global `0-63`), useful as a baseline before testing partial-offline scenarios.

