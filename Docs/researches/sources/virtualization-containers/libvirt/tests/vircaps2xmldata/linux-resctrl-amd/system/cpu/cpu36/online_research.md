# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/online

Source group: `group-030262-4f1747abf2c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/online`

- **Purpose**: Fixture file emulating Linux sysfs CPU hotplug state for logical CPU 36 in the `linux-resctrl-amd` test dataset.
- **Important symbols/configuration**: Contains a single value, `1`, meaning CPU 36 is online. In this fixture, it is consistent with:
  - `system/cpu/online` = `0-63`
  - `system/cpu/present` = `0-63`
  - neighboring per-CPU files like `cpu35/online` and `cpu37/online` also set to `1`.
- **Dependencies**: Not executable code; read indirectly through libvirt tests that remap `/sys/devices/system` using `virFileWrapperAddPrefix(...)` (notably in `vircaps2xmltest.c` and `virresctrltest.c`), then parse via capability/resctrl initialization paths.
- **Integration role**: Part of the synthetic host CPU state used to generate/validate capability XML and resctrl behavior for the AMD scenario.
- **Risks**: Any mismatch between per-CPU `online` files and aggregate masks (`cpu/online`, `cpu/present`) can cause subtle fixture inconsistency and expected-output drift in capability/resctrl tests.
- **Study notes**: Treat as declarative test data. If editing CPU availability, update related fixture files and re-check expected outputs tied to `resctrl-amd` fixtures.

