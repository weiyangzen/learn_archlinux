# Research: sources/base-system/coreutils/tests/ptx/ptx-overrun.sh

Source group: `group-001213-56efc3709db7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/tests/ptx/ptx-overrun.sh`

**Purpose**
- Shell regression test focused on memory-safety and crash-history cases in `ptx` (buffer overruns, invalid heap references, sanitizer-detected bugs).
- Verifies historically fixed issues do not regress across tricky inputs (Unicode, malformed regex endings, multi-file whitespace behavior, narrow width path).

**Important symbols / configuration**
- `. "${srcdir=.}/tests/init.sh"`: imports core test harness helpers.
- `path_prepend_ ./src`: ensures in-tree `ptx` is tested.
- `print_ver_ ptx`: records tested binary version.
- `fail` accumulator + `Exit $fail`: standard coreutils pass/fail signaling.
- `bad_unicode`: harness helper generating invalid Unicode input.
- Key test invocations:
  - `ptx -F '\'`, `ptx -S 'foo\'`, `ptx -W 'bar\\\'` against long filename.
  - `ptx ws.in ws.in | sort | uniq -u` to detect nondeterministic output differences.
  - `ptx -w1 -A "$PWD/a"` for address-sanitizer-era regression.

**Dependencies**
- Coreutils test framework functions from `tests/init.sh` (`fail=1` pattern, `compare`, `framework_failure_`, `Exit`).
- External tools/utilities used in pipeline: `printf`, `touch`, `sort`, `uniq`, `echo`, shell redirection.
- Runtime availability of built `ptx` in `./src`.

**Integration role**
- Part of `tests/ptx` safety/regression coverage.
- Complements functional formatting tests by targeting boundary/error paths likely to break under allocator or regex-edge behavior.

**Risks / edge observations**
- Some checks rely on non-crash + empty output, so silent logic bugs outside expected deltas may evade detection.
- Nondeterminism test depends on `sort|uniq -u`; robust for duplicate-drift signal but may miss ordering-only issues.
- Uses long filename heuristic to increase abort likelihood; behavior may vary by platform/allocator, though comments note valgrind/sanitizer visibility.

**Study notes**
- Historical bug anchors are explicitly documented in comments (<=6.10, <=8.22, <=8.25), useful for archaeology and changelog trace-back.
- The malformed trailing-backslash regex cases are key to understanding input parsing and buffer sizing weaknesses.
- Good candidate file when studying ptx’s regex/line-format internals and sanitizer CI value.

---

### FILE: `sources/base-system/coreutils/tests/ptx/ptx.pl`

**Purpose**
- Perl-driven table test suite for `ptx` functional behavior and specific historical regressions.
- Encodes compact input/output expectations for formatting width logic, option precedence, multi-file handling, long-option parsing, and zero-length regex protection.

**Important symbols / configuration**
- `my $prog = 'ptx';`
- Locale forcing: `@ENV{qw(LANGUAGE LANG LC_ALL)} = ('C') x 3;` for stable output.
- `@Tests`: declarative cases with tuples like `[name, args, {IN=>...}, {OUT=>...}]`.
- Coverage highlights:
  - Width behavior: `-w`, `-t`, defaults (72 vs 100 with `-t`), and precedence (`-w` over `-t`).
  - Narrow width regression (`-w2`, `-g1 -w2`) that once inflooped.
  - Two-file input regression (`-g1 -w1`) with separate `F1`/`F2`.
  - Long option parsing: `--format=roff|tex`.
  - `-S \^` zero-length regex match should fail with normalized error text.
- `triple_test \@Tests`: harness expansion helper (typically runs permutations/variants).
- `run_tests(...)` + exit code propagation.

**Dependencies**
- Perl runtime with `strict`.
- Coreutils Perl test harness utilities providing `triple_test` and `run_tests` (not defined locally).
- `DEBUG` and `VERBOSE` env vars for temp retention and logging detail.

**Integration role**
- Primary deterministic behavior suite for `ptx`, complementing shell crash/regression tests.
- Acts as a concise executable spec for option semantics and output formatting contracts.

**Risks / edge observations**
- Exact-space output assertions are brittle by design; good for precision, but sensitive to legitimate format changes.
- Error matching uses substitution (`ERR_SUBST`) to normalize text; this reduces fragility but can hide nuanced message regressions.
- Multi-input structure with repeated `{IN=>...}` blocks depends on harness semantics; misuse could silently alter test intent if harness changes.

**Study notes**
- Best entry point for understanding `ptx` user-visible behavior matrix.
- Historical regression comments map each case to prior bug classes, useful for bisect targets.
- The locale pinning is critical; without it, text/error tests would be flaky across environments.

