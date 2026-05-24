# Research: sources/base-system/iproute2/testsuite/lib/generic.sh

Source group: `group-003362-456140a696eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/testsuite/lib/generic.sh`

### Purpose
Shared shell helpers for iproute2 tests: command execution wrappers (`tc/ip/ss/bridge`), logging/error capture, simple output assertions, skip signaling, and random test device name generation.

### Important symbols / configuration
- `DEST="127.0.0.1"`: default destination constant exported for tests.
- Logging/output files expected as globals:
  - `ERRF`: aggregated error log file.
  - `STD_ERR`, `STD_OUT`: per-command captured stderr/stdout files.
- Tool command globals expected:
  - `TC`, `IP`, `SS`, `BRIDGE`.
- Core helpers:
  - `__ts_cmd CMD SCRIPT DESC ...`: runs command, captures output, prints pass/fail-style messages based on output presence.
  - `ts_tc`, `ts_ip`, `ts_ss`, `ts_bridge`: thin wrappers over `__ts_cmd`.
  - `ts_skip`: exits `127` (conventional “skipped” status).
  - `test_on`, `test_on_not`, `test_lines_count`: assertion helpers against `$STD_OUT`.
  - `rand_dev`: creates `dev-XXXXXX` alphabetic random interface-like name.
  - `ts_qdisc_available`: probes `tc qdisc ... help` output for `Unknown qdisc`.

### Dependencies
- Shell + common userland: `cat`, `tee`, `grep`, `wc`, `head`, `tr`.
- Linux-specific `/dev/urandom`.
- iproute2 binaries via configured command variables (`$TC/$IP/$SS/$BRIDGE`).

### Integration role
Acts as a low-level test framework utility module for testsuite scripts: normalizes command execution, reporting format, error-file accumulation, and basic regex/line-count assertions.

### Risks / quirks
- `__ts_cmd` does **not** check process exit code; it infers failure from non-empty stderr. This can misclassify:
  - failures with empty stderr as success,
  - successful commands with warnings on stderr as failure.
- `ts_qdisc_available` return semantics appear inverted vs name (`return 0` when output starts with `Unknown qdisc`).
- `test_on_not` uses `grep -vqE`, which passes if **any** line does not match (not equivalent to “pattern absent” for multi-line output).
- Multiple unquoted variables (`$STD_ERR`, `$STD_OUT`, `$ERRF`, etc.) risk word-splitting/globbing if paths contain spaces/special chars.

### Study notes
- This file is intentionally lightweight and procedural; behavior relies on caller-provided globals.
- When reading dependent tests, verify how they interpret `ts_qdisc_available` and whether they depend on stderr-based failure heuristics.
- Assertion helpers are line-oriented regex checks; they are not strict structured output validators.

