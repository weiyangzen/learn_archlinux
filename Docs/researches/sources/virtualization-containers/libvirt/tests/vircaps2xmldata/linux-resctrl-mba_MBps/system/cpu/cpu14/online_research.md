# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/online

Source group: `group-030569-e4db158a653f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/online`

- **Purpose:** Fixture for mocked sysfs CPU state; this file encodes that logical CPU 14 is online.
- **Observed content:** Single value `1` (with newline), matching Linux `cpuX/online` semantics.
- **Important symbols/configuration:** No code symbols in-file; the effective key is path shape `.../system/cpu/cpu14/online` plus value `1`.
- **Dependencies:** Consumed through libvirt host-CPU readers that access `/sys/devices/system/cpu/cpu%u/online` (`virHostCPUGetOnline`), with test path redirection via `virFileWrapperAddPrefix("/sys/devices/system", ...)` in `tests/vircaps2xmltest.c`.
- **Integration role:** Part of the `resctrl-mba_MBps` capability fixture set used by `DO_TEST_FULL("resctrl-mba_MBps", ...)`; contributes per-CPU online status while global maps (`system/cpu/online` and `present`) provide the range (`0-47`).
- **Risks:** If this value diverges from global CPU maps or sibling CPU fixture files, capability XML expectations can drift; if removed, fallback logic may treat missing `cpuX/online` as online, reducing offline-CPU test coverage.
- **Study notes:** `cpu0` in this dataset intentionally has no `online` file (kernel convention: CPU0 not offlinable in many setups), while `cpu1..cpu47` include explicit `online=1`; this file is one instance of that pattern.

