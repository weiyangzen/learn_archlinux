# Research: sources/virtualization-containers/qemu/tests/functional/sh4/test_tuxrun.py

Source group: `group-036850-72fac0e09e96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/sh4/meson.build`
- **Purpose:** Registers SH4 functional test metadata for Meson-driven test selection/execution.
- **Important symbols/config:**
  - `test_sh4_timeouts = { 'tuxrun': 240 }` sets a per-test timeout override (seconds) for `tuxrun`.
  - `tests_sh4_system_thorough = ['r2d', 'tuxrun']` marks the SH4 “thorough” system test set.
- **Dependencies:** Meson test plumbing and matching Python test names (`r2d`, `tuxrun`) in the SH4 functional suite.
- **Integration role:** Controls which SH4 tests run in thorough jobs and gives `tuxrun` extra runtime budget.
- **Risks:** Name drift between Meson entries and Python tests can silently drop coverage; timeout may become too short/too long as boot behavior changes.
- **Study notes:** Only `tuxrun` has explicit timeout tuning; `r2d` uses framework default.

### `sources/virtualization-containers/qemu/tests/functional/sh4/test_r2d.py`
- **Purpose:** Boots an SH4 Linux kernel on `r2d` and validates basic console boot success.
- **Important symbols/config:**
  - `class R2dTest(LinuxKernelTest)`
  - `ASSET_DAY09`: remote archive + pinned SHA256.
  - `@skipFlakyTest(bug_url=None)` on `test_r2d` (explicitly flaky, 6–10%).
  - Boot setup: `set_machine('r2d')`, `-append console=ttySC1`, `launch_kernel(..., console_index=1, wait_for='QEMU advent calendar')`.
- **Dependencies:** `qemu_test` framework (`LinuxKernelTest`, `Asset`, flaky decorator), remote asset host, archive layout containing `day09/zImage`.
- **Integration role:** Provides a lightweight SH4 kernel boot smoke test included in thorough SH4 runs.
- **Risks:** Known flakiness; no linked bug tracker (`bug_url=None`); fragile dependency on external asset URL/content and exact boot banner text.
- **Study notes:** Console is intentionally mapped to second serial port (`ttySC1` + `console_index=1`), matching `r2d` behavior.

### `sources/virtualization-containers/qemu/tests/functional/sh4/test_tuxrun.py`
- **Purpose:** Replays a tuxrun-style SH4 boot using known-good kernel/rootfs images, then performs minimal login and halt.
- **Important symbols/config:**
  - `class TuxRunSh4Test(TuxRunBaselineTest)`
  - Assets: `ASSET_SH4_KERNEL`, `ASSET_SH4_ROOTFS` with pinned SHA256.
  - Runtime config in `test_sh4`: `machine='r2d'`, `cpu='sh7785'`, `root='sda'`, `console='ttySC1'`.
  - Uses `fetch_tuxrun_assets`, `prepare_run(..., "driver=ide-hd,bus=ide.0,unit=0", console_index=1)`.
  - Validates prompts and shutdown via `exec_command_and_wait_for_pattern`.
- **Dependencies:** `qemu_test` + `qemu_test.tuxruntest` baseline helpers, tuxboot storage assets, expected guest prompt strings.
- **Integration role:** Acts as SH4 baseline regression signal aligned with tuxrun/LKFT-style boot flow; included in thorough SH4 set with extended timeout.
- **Risks:** Test notes admit userspace instability; external dated asset URLs may age out; prompt-string matching is sensitive to image/login changes.
- **Study notes:** `dtb` from `fetch_tuxrun_assets` is unused for this target; test intentionally avoids broader `common_tuxrun` coverage and keeps to boot/login/halt.

