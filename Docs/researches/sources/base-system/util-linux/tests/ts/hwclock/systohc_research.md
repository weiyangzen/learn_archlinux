# Research: sources/base-system/util-linux/tests/ts/hwclock/systohc

Source group: `group-009439-74fc00b5fde4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/hwclock/show`

- **Purpose:** Minimal smoke test for `hwclock --show`; validates command can run without error in a supported environment.
- **Important symbols/configuration:**
  - `TS_TOPDIR`, `TS_DESC="show"` set harness context.
  - Harness lifecycle: `. "$TS_TOPDIR/functions.sh"`, `ts_init`, `ts_finalize`.
  - Preconditions: `ts_check_test_command "$TS_CMD_HWCLOCK"`, `ts_skip_nonroot`, `ts_skip_qemu_user`, `ts_skip_docker`.
  - Virtualization special-case: `if ts_is_virt "microsoft"; then TS_KNOWN_FAIL="yes"; fi` marks known flaky/failing environment (GitHub Actions RTC interrupt issues).
  - Test action: `"$TS_CMD_HWCLOCK" --show > /dev/null 2> "$TS_ERRLOG" || ts_die`.
- **Dependencies:** util-linux test harness (`functions.sh` APIs), root privileges, functional RTC/hwclock path.
- **Integration role:** Fast gating test in the `hwclock` test suite to catch outright command/runtime failures before deeper behavior checks.
- **Risks:** Environment sensitivity (virtualized CI RTC behavior), hard skips reduce coverage in containers/user-mode emulation, only checks exit status (not output correctness).
- **Study notes:** Good example of util-linux test style: strict precondition checks + targeted command invocation + controlled known-fail annotation.

---

### FILE: `sources/base-system/util-linux/tests/ts/hwclock/systohc`

- **Purpose:** Behavioral reliability test for `--systohc` and `--hctosys`; checks repeated hardware/system clock sync does not cause large drift versus NTP.
- **Important symbols/configuration:**
  - `TS_DESC="system to hw"`, `NTP_SERVER="0.fedora.pool.ntp.org"`.
  - Skip logic: non-root skip, Travis precise skip (issue reference), GitHub Actions VM skip.
  - Required tools: `bc`, `sntp` via `ts_check_prog`.
  - `get_offset_sys_ntp(ip)`: runs `sntp --timeout 1`, extracts signed float offset with `sed`.
  - `check_diff_offset(a,b,max)`: absolute difference via `bc`; passes when diff `< max`.
  - Baseline stability check: compare `OFFSET_A` vs `OFFSET_B` with threshold `0.02` to reject noisy NTP/system conditions.
  - Main loop (`seq 1 10`): alternating `hwclock --systohc` and `hwclock --hctosys`; current failures are treated as `ts_skip` (not hard fail).
  - Post-check: compare `OFFSET_B` vs `OFFSET_C` with threshold `1.0`; fail if exceeded.
- **Dependencies:** Network/DNS (`ts_resolve_host`, reachable NTP), `sntp`, `bc`, hardware RTC presence, root permissions, harness functions.
- **Integration role:** Higher-value regression test ensuring clock sync operations remain operational and broadly stable, beyond simple command invocation.
- **Risks:** Flaky by design due to external NTP/network jitter and DNS; parsing depends on `sntp` output format; skipping on operation failure may hide real regressions; thresholds (`0.02`, `1.0`) are environment-tuned and may be brittle.
- **Study notes:** This test is a mixed functional/integration check with environmental guardrails; useful for real-world behavior, but less deterministic than unit-like tests.

