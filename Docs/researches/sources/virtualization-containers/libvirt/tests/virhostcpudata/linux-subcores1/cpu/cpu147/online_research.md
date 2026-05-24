# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu147/online

Source group: `group-031308-145cca035864`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu147/online`

- **Purpose**
  - Sysfs fixture leaf for libvirt host-CPU tests, modeling `/sys/devices/system/cpu/cpu147/online`.
  - Content is `0`, so this logical CPU is explicitly marked offline in the `linux-subcores1` scenario.

- **Important symbols/configuration**
  - Single scalar value: `0` (offline), with newline.
  - Path-encoded identity: `cpu147` ties the state to logical CPU index 147 in the fixture dataset.

- **Dependencies**
  - Consumed indirectly by test code that remaps `SYSFS_SYSTEM_PATH` to fixture directories (`virFileWrapperAddPrefix(...)` in `tests/virhostcputest.c`).
  - Participates in `virHostCPUGetMap()` verification (`linuxTestHostCPUGetMap`) and host topology parsing for the `subcores1` PPC64 case.

- **Integration role**
  - One element of the per-CPU online bitmap assembled from `cpu/*/online` files.
  - Helps validate handling of sparse online CPUs in subcores environments (this fixture set has many `0` entries and fewer `1` entries).

- **Risks**
  - Any mismatch between `online` flags and expected topology/expected-output fixtures can cause subtle test regressions.
  - File-format fragility: non-`0|1` content, missing newline, or missing file can break parsers/tests.

- **Study notes**
  - Read together with sibling `cpu/*/online` files and the scenario outputs (`linux-ppc64-subcores1.expected`) to understand expected map/topology behavior.
  - Key test harness entry points: `linuxTestHostCPU`, `linuxTestHostCPUGetMap` in `tests/virhostcputest.c`.

