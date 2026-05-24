# Research: sources/base-system/procps/testsuite/pwait.test/pwait.exp

Source group: `group-004402-0f13a24f02da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/testsuite/pwait.test/pwait.exp`

### Purpose
DejaGNU/Expect test script validating basic `pwait` filtering behavior in `procps`, especially that non-matching criteria produce no output and missing criteria emits the expected error.

### Important symbols and configuration
- `mypid`, `not_ppid`: current process PID and a deliberately wrong parent PID.
- `pwait`: target binary path (`${topdir}src/pwait`).
- `uid`/`gid`, `not_uid`/`not_gid`: real IDs and intentionally non-matching IDs.
- `make_testproc` / `kill_testproc`: harness helpers to start/cleanup a known test process (`$testproc1_pid`, `$testproc_comm`).
- `ps` + `testproc1_sid`: reads session ID of test process via `${topdir}src/ps/pscommand`.
- `not_testproc1_sid`: synthetic SID mismatch for negative test.
- Expectations:
  - `expect_pass` for no-arg error text: `pwait: no matching criteria specified`.
  - `expect_blank` for all mismatch cases (`-G`, `-P`, `-s`, `-t`, `-U`).

### Dependencies
- DejaGNU/Expect runtime (`spawn`, `expect_*`, `untested`).
- Built artifacts in-tree: `src/pwait`, `src/ps/pscommand`.
- External commands: `id`.
- Shared testsuite utilities providing `make_testproc`, `kill_testproc`, and variables like `topdir`, `testproc_comm`.

### Integration role
Acts as a negative-filter correctness check in procps tests:
- Confirms CLI validation for missing selector arguments.
- Verifies `pwait` does not falsely match by UID/GID/PPID/SID/TTY when inputs are intentionally wrong.
- Uses `ps` output to derive realistic runtime SID, improving relevance of SID mismatch test.

### Risks and fragility
- Assumes `+1` on UID/GID/PID/SID is non-matching; can be flaky in unusual environments (namespaces/container mappings, PID reuse edge cases).
- Regex allows optional `lt-` prefix (libtool wrapper), but still depends on exact error wording.
- `expect_blank` semantics rely on harness timeout/blank handling; silent hangs could be misread depending on framework behavior.
- TTY bogus value (`glass`) assumes no valid match exists.

### Study notes
- This file mostly covers negative paths; positive matching semantics are likely validated elsewhere.
- Good companion files to inspect next: shared `testsuite` helper definitions (for `make_testproc` behavior) and `pwait` option parsing implementation for exact filter semantics.

