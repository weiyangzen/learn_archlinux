# Research: sources/base-system/sudo/lib/util/regress/harness.in

Source group: `group-008277-d7ae5e24e069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/harness.in`

**Purpose**
- Shell-based regression harness for `libsudo_util` parser/config tests.
- Runs one test group (optionally specific test names), captures stdout/stderr, compares against checked-in golden files, and prints a summary success rate.

**Important symbols / configuration**
- Template vars substituted at build/configure time:
  - `srcdir="@abs_srcdir@"`, `builddir="@abs_builddir@"`, `SHELL=@SHELL@`
- Runtime flags/state:
  - `-v` enables per-test “OK” output.
  - Counters: `ntests`, `errors`, `rval`.
- Path normalization:
  - `srcdir=${srcdir%"/regress"}` and same for `builddir` to back out from `.../regress`.
- Test discovery:
  - If no test names passed, enumerates `regress/$group/*.in` and uses basename as test id.
- Binary selection by group:
  - `sudo_conf` group uses `$builddir/conf_test`.
  - All others use `$builddir/parseln_test`.
- Expected artifacts per test:
  - Input: `regress/$group/<test>.in`
  - Expected stdout/stderr: `.out.ok`, `.err.ok`
  - Produced stdout/stderr: under `$builddir/regress/$group/`.

**Dependencies**
- External commands: `basename`, `expr`, `cmp`, `diff`, `awk`, shell builtins (`test`, `set`, `shift`, etc.).
- Built test executables in build tree: `conf_test`, `parseln_test`.
- Test fixture layout under `regress/<group>/`.

**Integration role**
- Serves as a lightweight test runner in sudo’s util regression suite.
- Bridges source fixtures and built binaries, producing deterministic pass/fail output likely consumed by developers/CI logs.
- Honors out-of-tree builds via separate source/build dir handling.

**Risks / edge cases**
- Unquoted expansions in several places (`cd $srcdir`, `cmp $out $out_ok`, etc.) can break on spaces/special chars in paths.
- `tests` string assembly + `set -- $tests` is whitespace-fragile.
- Assumes at least one test exists when auto-discovering; glob behavior could be surprising if no matches.
- Success-rate awk division assumes `ntests > 0`; normally true after loop, but could be unsafe in degenerate cases.
- Hardcoded group dispatch (`sudo_conf` special-case) may drift if new test binaries/groups are added.

**Study notes**
- Counts stdout and stderr checks as separate “tests” (`ntests` increments twice per case), so reported totals are assertion-count-like, not case-count.
- Stderr logic supports both expected non-empty stderr (`.err.ok` exists and non-empty) and expected-empty stderr (fails if actual stderr has content).
- Exit status equals number of errors (`rval += errors`), making failures machine-detectable for CI.

