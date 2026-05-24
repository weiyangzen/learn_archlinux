# Research: sources/virtualization-containers/qemu/tests/functional/xtensa/test_replay.py

Source group: `group-036855-f1094875eea8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/xtensa/meson.build`
- **Purpose:** Declares which Xtensa functional system tests belong to the `thorough` test set.
- **Important symbols/configuration:** `tests_xtensa_system_thorough = ['lx60', 'replay']`.
- **Dependencies:** Meson test-discovery/build logic that consumes this variable elsewhere in QEMU’s test harness.
- **Integration role:** Acts as registration glue so Xtensa test modules are included in the broader functional test matrix.
- **Risks:** If filenames/test names drift from `lx60` or `replay`, discovery may silently skip intended coverage.
- **Study notes:** Very small but high-impact file for CI coverage scope; changes here alter what runs, not test behavior itself.

## `sources/virtualization-containers/qemu/tests/functional/xtensa/test_lx60.py`
- **Purpose:** Functional boot test for Xtensa `lx60` machine, validating successful kernel startup via console output.
- **Important symbols/configuration:**  
  - `XTensaLX60Test(LinuxKernelTest)` test class.  
  - `ASSET_DAY02` points to `day02.tar.xz` with pinned SHA-256.  
  - `test_xtensa_lx60()` sets `machine='lx60'`, `cpu='dc233c'`, extracts archive, launches `day02/santas-sleigh-ride.elf`, waits for `"QEMU advent calendar"`.
- **Dependencies:** `qemu_test.LinuxKernelTest`, `qemu_test.Asset`, network/download path for artifact, archive extraction helper, kernel launch helper.
- **Integration role:** Provides a deterministic smoke/functional signal that Xtensa machine+CPU boot path reaches expected userspace/banner output.
- **Risks:** External artifact URL availability; checksum mismatch breaks test; fixed console string is brittle to payload changes; comment says “lx650” while machine is `lx60` (possible documentation drift).
- **Study notes:** Good example of minimal functional test pattern: set target, fetch fixture, boot binary, assert console sentinel.

## `sources/virtualization-containers/qemu/tests/functional/xtensa/test_replay.py`
- **Purpose:** Record/replay validation for Xtensa kernel boot path using the same payload as functional test.
- **Important symbols/configuration:**  
  - `XTensaReplay(ReplayKernelBase)` class.  
  - Same `ASSET_DAY02` URL+SHA-256 pin.  
  - `test_replay()` sets `machine='lx60'`, `cpu='dc233c'`, extracts specific archive member `day02/santas-sleigh-ride.elf`, calls `run_rr(kernel_path, self.REPLAY_KERNEL_COMMAND_LINE, 'QEMU advent calendar')`.
- **Dependencies:** `replay_kernel.ReplayKernelBase`, `qemu_test.Asset`, replay infrastructure (`run_rr`, replay command line constant), artifact hosting.
- **Integration role:** Extends Xtensa coverage from simple boot success to replay determinism/integrity checks in QEMU RR flow.
- **Risks:** Same external artifact and sentinel-string fragility; replay tests can be timing/environment sensitive; comment also says “lx650” while test uses `lx60`.
- **Study notes:** Mirrors `test_lx60.py` fixture choices, which helps compare functional vs replay regressions on identical input binary.

