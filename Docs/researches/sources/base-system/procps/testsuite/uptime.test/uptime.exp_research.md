# Research: sources/base-system/procps/testsuite/uptime.test/uptime.exp

Source group: `group-004407-d729442ea1a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/procps/testsuite/uptime.test/uptime.exp`

**Purpose**
- DejaGNU/Expect test script validating `procps` `uptime` output formats for:
  - default output
  - `--since`
  - `--pretty`
  - `--raw`

**Important symbols / configuration**
- `set uptime "${topdir}src/uptime"`: points tests at the built binary under test.
- Reused `set test "..."` labels each case for harness reporting.
- `spawn $uptime ...` launches command variants.
- `expect_pass "$test" "<regex>"` asserts stdout matches expected format via regex.
- Regexes enforce strict shape:
  - default: clock, uptime duration, user count, three load averages
  - `--since`: `YYYY-MM-DD HH:MM:SS`
  - `--pretty`: humanized unit list (decades/years/weeks/days/hours/minutes)
  - `--raw`: numeric raw fields including floats

**Dependencies**
- DejaGNU test harness (provides `expect_pass`, `topdir`, result plumbing).
- Tcl/Expect runtime (`set`, `spawn`, regex matching).
- Built target binary at `${topdir}src/uptime`.

**Integration role**
- Acts as a CLI contract test for `uptime` formatting.
- Catches regressions in argument handling and output structure during package test runs.

**Risks / brittleness**
- Output-format coupling is high; small wording/spacing changes can fail tests even if behavior is acceptable.
- Regexes assume English text (`up`, `users`, `load average`), so locale-sensitive output may break tests.
- Time/display conventions are assumed (e.g., 24h clock-like format for default line).
- Environment-dependent runtime values (uptime/user count/load) are tolerated only structurally, not semantically.

**Study notes**
- Treat this as a **format validation** test, not a correctness-of-metrics test.
- If extending `uptime` output options, add sibling `spawn` + `expect_pass` cases here.
- When debugging failures, first compare actual stdout spacing/labels against regex anchors (`^...$`) and optional groups.

