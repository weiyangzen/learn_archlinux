# Research: sources/base-system/coreutils/tests/tty/tty.sh

Source group: `group-001234-50c99608f764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/tests/tty/tty.sh`

**Purpose**
- Validates GNU `tty` behavior across normal, non-tty, bad-args, and write-error scenarios.
- Confirms documented exit status semantics (`1`, `2`, `3`, and conditionally `4`) and `-s` (silent) mode behavior.

**Important symbols / configuration**
- `. "${srcdir=.}/tests/init.sh"`: imports coreutils test harness utilities and shared setup.
- `path_prepend_ ./src`: ensures the just-built `tty` binary is tested, not system `tty`.
- `print_ver_ tty`: logs tested program version for reproducibility.
- `tty_works_on_stdin=false`: gate to avoid brittle assumptions when stdin tty support is absent in environment.
- `returns_ N cmd`: harness assertion helper for expected exit code.
- `fail` + `Exit $fail`: standard harness failure aggregation and final exit.

**Key checks performed**
- If stdin is a tty (`test -t 0`):
  - `tty` should succeed; if not, only exit `4` is tolerated (implementation/environment-specific inability).
  - `tty -s` must succeed.
- Non-tty / closed stdin:
  - `tty`, `tty -s` with `</dev/null` and `<&-` must exit `1`.
- Invalid arguments:
  - `tty a` and `tty -s a` must exit `2`.
- Output write failures (when `/dev/full` is writable char device):
  - `tty >/dev/full` expected `3` if tty works on stdin.
  - `tty </dev/null >/dev/full` expected `3` unconditionally under `/dev/full` availability block.

**Dependencies**
- Shell: POSIX `sh`.
- Coreutils test framework from `tests/init.sh` (functions like `returns_`, `print_ver_`, `Exit`).
- Runtime devices: `/dev/null`, optional `/dev/full`.
- Environment capability: tty availability on fd 0.

**Integration role**
- Part of coreutils regression suite for `tty`; protects command-line contract and error-code stability across platforms/CI runners.
- Helps ensure scripts depending on `tty` exit codes remain reliable.

**Risks / edge cases**
- Environment sensitivity: CI without controlling tty may skip parts of success-path checks.
- `/dev/full` may be missing or nonstandard on some systems, reducing coverage of write-error path.
- Acceptance of exit `4` only in one branch reflects platform variance; behavior drift could go unnoticed outside covered branches.

**Study notes**
- Exit code mapping in this test effectively documents expected public behavior better than manpage prose alone.
- The script intentionally separates:
  - input-not-tty failures (`1`),
  - usage errors (`2`),
  - output/write errors (`3`),
  - and conditional stdin-tty handling anomaly (`4`).
- `tty -s` is validated for status-only semantics (no output checks), focusing purely on return codes.

