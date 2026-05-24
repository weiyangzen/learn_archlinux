# Research: sources/base-system/procps/testsuite/pkill.test/pkill.exp

Source group: `group-004399-92451396edd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/testsuite/pkill.test/pkill.exp`

### Purpose
DejaGNU/Expect test script validating core `pkill` CLI behavior in procps, especially argument parsing, signal syntax, process matching, and signal delivery (including queued values).

### Important symbols and configuration
- `mypid`, `not_ppid`: current PID and a non-parent PID candidate (prepared for filtering-related cases).
- `pkill`: path to test binary: `${topdir}src/pkill`.
- `uid`, `not_uid`, `gid`, `not_gid`: real user/group IDs and offset “non-matching” IDs.
- `ps`: `${topdir}src/ps/pscommand` (declared for possible process inspection usage).
- `tty`: acquired via `get_tty`.
- `make_testproc` / `kill_testproc`: fixture lifecycle for two standard test processes (`testproc1_pid`, `testproc2_pid`, `testproc_comm`).
- `make_pipeproc` / `kill_pipeproc`: fixture lifecycle for signal-observing process via pipe.
- `expect_pass`, `expect_pipeproc_pass`: assertion helpers checking stdout/stderr patterns.

### Dependencies
- DejaGNU + Expect runtime (`spawn`, regex matching).
- procps test harness helpers (fixture/setup/assert procs and globals).
- Built binaries under `${topdir}`: `pkill` (and declared `pscommand`).
- Host tools: `id`.

### Integration role
- Acts as a black-box functional test for `pkill` in the procps testsuite.
- Verifies:
  - no-argument failure message,
  - matching both fixture PIDs with `-0 -e`,
  - option-order tolerance (`-e ... -0`),
  - invalid option parsing (`-0garbage`),
  - signal-by-name delivery (`-USR1`, `-USR2`),
  - queued signal payload with `-q 42`.

### Risks / fragility
- Regex assertions are tightly coupled to exact output text (`killed (pid X)`, invalid-option wording).
- Relies on deterministic fixture process names/PIDs and timing.
- Unused prepared vars (`not_ppid`, `not_uid`, `not_gid`, `ps`, `tty`) can confuse maintenance unless used by sourced harness logic.
- Behavior coverage is focused; many selector/filter combinations are not exercised here.

### Study notes
- This file is a good entry point for understanding expected user-facing `pkill` semantics and diagnostics.
- To extend coverage, follow existing fixture pattern: create proc fixture, run `spawn $pkill ...`, assert with regex helper, then cleanup.
- The queued-signal case (`-q`) demonstrates tests for realtime-style payload propagation without needing internal implementation details.

