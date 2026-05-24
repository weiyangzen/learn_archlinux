# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/online

Source group: `group-030157-da34db9725f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/online`

- **Purpose**
  - Test-fixture sysfs leaf representing CPU 22 online state for the `linux-resctrl-amd` capabilities dataset.
  - Content is `1`, i.e. CPU 22 is modeled as online.

- **Important symbols/configuration**
  - Path shape mirrors Linux sysfs: `/sys/devices/system/cpu/cpu22/online`.
  - Value format is a plain integer text file (`1\n`), matching kernel-style sysfs conventions.

- **Dependencies**
  - Fixture is consumed via path prefixing in tests (`virFileWrapperAddPrefix("/sys/devices/system", ...)` in `vircaps2xmltest.c`).
  - Relevant runtime readers include host CPU helpers such as `virHostCPUGetOnline()` (`src/util/virhostcpu.c`), which interpret per-CPU `online` files.
  - Capabilities cache init primarily reads `/sys/devices/system/cpu/online` bitmap, so per-CPU `online` files are mostly for fixture completeness and code paths that query individual CPUs.

- **Integration role**
  - Contributes to end-to-end host capability/resctrl fixture realism for `resctrl-amd` tests (`vircaps2xmltest`, `virresctrltest`).
  - Works with sibling fixture entries (`topology/`, `node` symlink, global `cpu/online`) to model a coherent CPU inventory.

- **Risks**
  - Fixture inconsistency risk: if this value disagrees with global `system/cpu/online` bitmap or topology links, capability derivation tests can become misleading/flaky.
  - Semantic masking risk: libvirt may treat missing per-CPU `online` as implicitly online in some paths; keeping explicit `1` avoids ambiguity but may hide missing-file behavior regressions.

- **Study notes**
  - Validate this file together with:
    - `.../system/cpu/online` (global bitmap truth),
    - `.../system/cpu/cpu22/topology/*`,
    - `.../system/cpu/cpu22/node*` symlink.
  - If modeling offline-CPU scenarios, change must be coordinated across all related fixture files, not this leaf alone.

