# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu12/online

Source group: `group-031460-dfad0bfb22e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu12/online`

- **Purpose**: Fixture leaf representing per-CPU sysfs state for `cpu12` in the `linux-subcores2` host snapshot used by libvirt host-CPU tests.
- **Important symbol/config**: File content is `0` (newline-terminated), which encodes **offline** for this logical CPU in Linux sysfs-style semantics.
- **Dependencies**:
  - Read by test/mocked sysfs traversal logic under `virhostcpudata/linux-subcores2`.
  - Semantically coupled to sibling files like `cpu11/online`, `cpu13/online` and to aggregate map files (notably `cpu/online`) so the snapshot stays internally consistent.
- **Integration role**: Contributes one bit of topology/availability truth for the `subcores2` scenario (commented in tests as “some of the cores are offline”), helping validate handling of partially offline CPU layouts.
- **Risks**:
  - Changing `0` to `1` can silently alter expected CPU availability behavior and invalidate the intended “offline core” scenario.
  - Inconsistency with aggregate bitmap-style files can cause confusing test failures (map mismatch vs per-CPU state).
- **Study notes**:
  - Treat this as data, not logic: correctness is in cross-file consistency of the fixture set.
  - For debugging, compare per-CPU `online` leaves against global `cpu/online` and failing bitmap expectations in host-CPU tests.

