# Research: sources/base-system/sudo/plugins/sudoers/regress/harness.in

Source group: `group-008364-d461b09a9aaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/harness.in`

### Purpose
Top-level shell harness for sudo regress tests. It dispatches by test group, runs generated binaries (`testsudoers`, `cvtsudoers`, `visudo`), compares outputs to golden files, counts pass/fail totals, and returns nonzero on errors.

### Important symbols / configuration
- Template-expanded paths/tools:
  - `srcdir="@abs_srcdir@"`, `builddir="@abs_builddir@"`
  - `SHELL=@SHELL@`, `JQ=@JQ@`
- Runtime flags/state:
  - `-v` enables per-check OK output.
  - Counters: `ntests`, `errors`, `rval`.
  - `umask 022`.
- Group selection:
  - First arg is `group`; optional subsequent args restrict test names.
  - If no tests provided, auto-discovers test files by extension (`*.in` for `sudoers`, `*.sh` otherwise).

### Dependencies
- Core tools: `cmp`, `diff`, `awk`, `expr`, shell builtins.
- Sudo build artifacts in `builddir`: `testsudoers`, `cvtsudoers`, `visudo`.
- JSON validation: `jq` (`$JQ empty < file`).
- Input/output fixture convention under `regress/<group>/...`.

### Integration role
- Central executor for regression suites under `regress/`.
- Has a dedicated `sudoers)` path that runs multiple format/roundtrip checks per test:
  - parse output
  - token stream (`stderr`)
  - JSON conversion + JSON syntax validity
  - LDIF conversion (with `SUDOERS_BASE`)
  - sudoers reparse via `visudo -qcf`
  - optional LDIF->sudoers roundtrip if `.ldif.ok` is non-empty
- Default branch runs group-specific `.sh` scripts with exported env:
  - `TESTSUDOERS`, `VISUDO`, `CVTSUDOERS`, `TESTDIR`.

### Risks / edge cases
- Heavy use of unquoted expansions in command arguments (`$out`, `$in`, etc.) can break on spaces/special chars in paths.
- Many conversion commands use `|| true`, so command failure is masked and detected only indirectly by diff/content checks.
- Summary success rate computes `(ntests-errors)*100/ntests`; if a group resolves to zero tests, awk division-by-zero risk.
- Missing expected `.ok` fixtures cause comparison failures that look like test failures, not harness setup errors.
- In `ldif2sudo` failure branch, it diffs `$ldif` vs `$ldif_ok` (likely less direct than diffing `$ldif2sudo` vs `$ldif2sudo_ok`).

### Study notes
- To add `sudoers` tests: provide `<name>.in` plus matching `.out.ok`, `.toke.ok`, `.json.ok`, `.ldif.ok` (and optionally `.ldif2sudo.ok` when LDIF fixture is non-empty).
- To add non-`sudoers` group tests: provide `<name>.sh`, `<name>.out.ok`, and optional `<name>.err.ok`.
- Exit code equals accumulated error count (`rval`), making it CI-friendly for strict failure gating.

