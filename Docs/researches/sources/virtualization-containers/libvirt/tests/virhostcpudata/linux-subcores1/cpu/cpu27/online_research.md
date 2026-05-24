# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu27/online

Source group: `group-031337-687bb48b2135`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu27/online`

- **Purpose**
  - Captures the Linux CPU hotplug `online` state for logical CPU 27 in a libvirt host CPU test fixture (`linux-subcores1`).
  - Value is `0`, indicating this CPU is **offline** in the fixture snapshot.

- **Important symbols / configuration**
  - File content: `0`
  - Semantics (from Linux sysfs conventions): `0 = offline`, `1 = online`.

- **Dependencies**
  - Depends on Linux sysfs CPU topology/hotplug model (`/sys/devices/system/cpu/cpu*/online`) as the source format being mirrored.
  - Consumed by libvirt test logic that reconstructs/parses host CPU availability from fixture files.

- **Integration role**
  - Works with sibling per-CPU fixture files to model a host where some CPUs are unavailable.
  - Helps validate that libvirt CPU discovery/scheduling logic handles offline CPUs correctly (e.g., exclusion from usable CPU sets).

- **Risks**
  - If test code assumes all enumerated CPUs are online, this fixture can expose bugs in CPU counting or pinning logic.
  - Cross-platform assumptions are risky: this is Linux-specific representation.

- **Study notes**
  - Treat this as a data point, not a standalone config; interpretation requires neighboring CPU entries and aggregate topology files.
  - When reviewing failures, compare expected online CPU mask against all `cpu*/online` fixture values.

