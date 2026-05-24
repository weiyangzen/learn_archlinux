# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu129/online

Source group: `group-031286-fba6b4ab9f6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu129/online`

- **Purpose**
  - Test fixture value indicating CPU `129` is **offline** on Linux (`0` in `/sys/devices/system/cpu/cpu129/online` semantics).

- **Important symbols/configuration**
  - Sole datum: `0`.
  - Implied kernel interface convention: `1` = online, `0` = offline.

- **Dependencies**
  - Consumed by libvirt host CPU topology/subcore parsing tests (inferred from `virhostcpudata` and fixture path).
  - Depends on Linux sysfs-compatible fixture layout (`cpu/cpu129/online`).

- **Integration role**
  - Provides negative-state coverage so test logic can verify handling of non-active CPUs when building host CPU/subcore data structures.

- **Risks**
  - If parser assumptions change (e.g., expecting only online CPUs), this fixture may expose regressions.
  - Sparse fixture context: correctness depends on sibling files (topology/core/package metadata) being consistent.

- **Study notes**
  - Treat this as data-only, not executable logic.
  - When debugging related test failures, compare this file with adjacent CPU fixtures to confirm expected online/offline distribution.

