# Research: sources/base-system/procps/testsuite/kill.test/kill.exp

Source group: `group-004396-0ca686eb3d69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/testsuite/kill.test/kill.exp`

### Purpose
DejaGNU/Expect test script validating CLI behavior of `procps` `kill` utility: usage output, signal-name/number conversion modes, signal-list formatting, and actual signal delivery (including queued payload).

### Important symbols / configuration
- `set kill ${topdir}src/kill`: target binary under test.
- Build guard:
  - `if { ![ file exists $kill ] } { untested ...; return }`
  - Skips test cleanly when binary is not built.
- Reused test labels via `set test "..."` for readable reporting.
- Core option coverage:
  - No args -> usage regex.
  - `-l`, `-L` -> list output format checks.
  - `-lHUP`, `-l HUP`, `-lSIGHUP`, `-l SIGHUP` -> name→number.
  - `-l1`, `-l 1` -> number→name.
  - `-USR1`, `-s SIGUSR2`, `-q 42` -> runtime signaling behavior.

### Dependencies
- DejaGNU + Expect runtime (`spawn`, Tcl syntax).
- Harness helper procedures (not defined in this file), including:
  - `expect_pass`, `expect_blank_continue`
  - `make_pipeproc`, `expect_pipeproc_pass`, `kill_pipeproc`
- External process fixture `pipeproc` for observing delivered signals.

### Integration role
Acts as an end-to-end CLI conformance test in procps testsuite:
- Confirms parser acceptance of short/long and attached/spaced argument forms.
- Confirms observable runtime semantics (signal dispatch and queued integer payload), not just text output.
- Likely gates regressions in option parsing and signal mapping logic.

### Risks / fragility
- Regexes are strict and may fail on harmless formatting/output changes (locale, spacing, ordering).
- Signal name expectations (`HUP`/`1`) assume conventional platform mappings; portability edge cases possible on non-Linux targets.
- Runtime signal tests depend on timing/process fixture reliability; can become flaky under loaded CI.

### Study notes
- This file is a good map of expected `kill` UX contract.
- Helper-proc definitions are needed next to fully understand pass/fail semantics and fixture lifecycle.
- If extending behavior, mirror both parser-level (`expect_pass`) and runtime (`pipeproc`) coverage patterns.

