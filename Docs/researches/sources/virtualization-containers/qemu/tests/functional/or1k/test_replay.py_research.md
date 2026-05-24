# Research: sources/virtualization-containers/qemu/tests/functional/or1k/test_replay.py

Source group: `group-036842-f76f7ba6c143`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/or1k/meson.build`
- **Purpose:** Declares which OpenRISC (`or1k`) system functional tests belong to the “thorough” test set.
- **Important symbols/configuration:** `tests_or1k_system_thorough = ['replay', 'sim']`.
- **Dependencies:** Meson test-discovery conventions used by QEMU’s test harness (the list names map to test modules like `test_replay.py` and `test_sim.py`).
- **Integration role:** Acts as the suite registration point so CI/build test targets include both OR1K replay and direct boot tests.
- **Risks:** String-name drift (renaming test files/classes without updating this list) can silently drop intended coverage.
- **Study notes:** This file is minimal but high-leverage; it defines coverage scope rather than test behavior.

### `sources/virtualization-containers/qemu/tests/functional/or1k/test_replay.py`
- **Purpose:** Replay-based functional test for booting an OpenRISC Linux kernel on `or1k-sim` and validating console output.
- **Important symbols/configuration:**
  - `Or1kReplay(ReplayKernelBase)` test class.
  - `ASSET_DAY20`: remote tarball plus SHA-256 checksum for integrity.
  - `test_sim()`: sets machine, extracts `day20/vmlinux`, runs record/replay via `run_rr(...)` with `REPLAY_KERNEL_COMMAND_LINE`, asserts console contains `QEMU advent calendar`.
- **Dependencies:** `qemu_test.Asset`, `replay_kernel.ReplayKernelBase`, network/download availability for the asset, and replay-capable QEMU test infrastructure.
- **Integration role:** Complements normal boot testing by exercising deterministic replay path, helping catch regressions specific to RR machinery on OR1K.
- **Risks:** External asset host availability, checksum mismatches on upstream changes, replay flakiness/timing sensitivity, and reliance on a fixed console marker.
- **Study notes:** Compare semantics of `run_rr` vs normal launch in `test_sim.py` to understand coverage differences (RR pipeline vs plain boot path).

### `sources/virtualization-containers/qemu/tests/functional/or1k/test_sim.py`
- **Purpose:** Direct functional boot test for OpenRISC `or1k-sim` machine using a known Linux kernel image.
- **Important symbols/configuration:**
  - `OpenRISC1kSimTest(LinuxKernelTest)` test class.
  - Shared `ASSET_DAY20` definition (same URL/checksum as replay test).
  - `test_or1k_sim()`: sets machine, extracts archive, configures console, adds `-kernel <scratch/day20/vmlinux>`, launches VM, waits for `QEMU advent calendar`.
- **Dependencies:** `qemu_test.LinuxKernelTest`, `qemu_test.Asset`, VM console plumbing (`self.vm.*`), downloaded tarball structure (`day20/vmlinux` path).
- **Integration role:** Baseline OR1K functional smoke/boot validation; verifies guest reaches expected output on standard execution path.
- **Risks:** Tight coupling to archive layout, external download dependence, and false failures if boot log message changes.
- **Study notes:** This is the non-replay counterpart to `test_replay.py`; together they validate both normal execution and replay determinism for the same kernel payload.

