# Research: sources/base-system/coreutils/tests/head/head-write-error.sh

Source group: `group-001193-4264d40351e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `head-c.sh`
- **Purpose:** Shell regression tests for `head -c`/`--bytes`, especially negative counts (`-c -N`) and historical bugs around stream state, seek behavior, and memory allocation.
- **Important symbols/config:** `getlimits_`, `SSIZE_MAX`, `UINTMAX_OFLOW`, `get_min_ulimit_v_`, `ENOENT`-style framework vars; uses `ulimit -v` to enforce bounded-memory behavior.
- **Dependencies:** `tests/init.sh` helpers (`path_prepend_`, `print_ver_`, `framework_failure_`, `compare`, `Exit`), external tools `dd`, `cp`, `cat`; Linux pseudo-files `/proc/version`, `/sys/kernel/profiling` when readable.
- **Integration role:** Validates core `head` byte-elision semantics across pipe-like input, regular files, and special kernel files; guards against regressions in parser/allocator and file-type handling.
- **Risks:** Environment-sensitive branches (proc/sys readability, virtual memory limits) can make coverage partial; behavior under strict/non-Linux systems may differ.
- **Study notes:** The `dd ... count=0 && head -c-4` case is a key pipeline-state regression check; large-count tests ensure lazy allocation rather than preallocating by requested byte count.

## `head-elide-tail.pl`
- **Purpose:** Perl table-driven tests for `head --bytes=-N` and `--lines=-N`, including boundary-crossing around internal read buffer size.
- **Important symbols/config:** `$READ_BUFSIZE = 8192` (must match `head.c` assumption), `@Tests` matrix, optional `RUN_EXPENSIVE_TESTS` brute-force expansion, and injected `---presume-input-pipe` variants.
- **Dependencies:** Perl test harness function `run_tests` (provided by coreutils test infra), environment flags `DEBUG`, `VERBOSE`, `RUN_EXPENSIVE_TESTS`, locale forced to `C`.
- **Integration role:** Supplies broad semantic coverage for negative-count tail-elision logic, including both normal and “presume pipe” execution paths.
- **Risks:** Hardcoded buffer-size assumption can drift from implementation if not maintained; expensive mode significantly increases runtime and may be skipped in CI.
- **Study notes:** The generated Cartesian tests (size/elide combinations) are the strongest oracle for off-by-one and block-boundary errors in tail-elision algorithms.

## `head-n0.sh`
- **Purpose:** Verifies `head -n 0` and `head -c 0` still open inputs for reading and report missing files correctly, even with zero output.
- **Important symbols/config:** Uses `-q` header suppression and default multi-file header emission expectations; checks diagnostics against `$ENOENT`.
- **Dependencies:** `tests/init.sh` helpers, filesystem setup (`mkdir dir`, `echo a > file`), `returns_` for exit-code assertions.
- **Integration role:** Ensures argument processing/opening/error paths are exercised independently of output-length logic; protects POSIX-visible behavior for zero-count requests.
- **Risks:** Exact diagnostic string matching can be locale/platform sensitive (mitigated by test framework locale conventions); directory readability semantics may vary on unusual filesystems.
- **Study notes:** Important distinction tested: no content output does **not** imply skipping file-open/error handling.

## `head-pos.sh`
- **Purpose:** Confirms that after `head` consumes requested lines from stdin, downstream commands read from the correct remaining file position.
- **Important symbols/config:** Two modes `-n -1` and `-n 1` in a subshell pipeline; large-file case (`n_lines=50000`) targets `elide_tail_lines_seekable` branch where `start_pos < pos`.
- **Dependencies:** `tests/init.sh`, `seq`, `wc -l`, `compare`.
- **Integration role:** Protects stream-position correctness in composable pipelines and seekable-file optimization paths.
- **Risks:** Assumes sufficiently large `BUFSIZ`-related behavior to hit intended branch; may be less diagnostic if implementation internals change.
- **Study notes:** The `(head ...; cat)` pattern is a strong black-box probe of read-pointer side effects, not just output text correctness.

## `head-write-error.sh`
- **Purpose:** Ensures `head` emits a single write-error diagnostic and exits failure when stdout is unwritable (`/dev/full`), without looping/continuing output.
- **Important symbols/config:** Requires `/dev/full`; expected stderr is `head: error writing 'standard output': $ENOSPC`; loops over `--lines=-N` and `--bytes=-N` with `N in {0,1}`; uses `timeout 10s`.
- **Dependencies:** `tests/init.sh`, `yes`, `timeout`, writable device checks (`test -w/-c /dev/full`), prebuilt seekable file `bigseek`.
- **Integration role:** Regression coverage for output-error handling in both pipe and seekable-input code paths, plus memory-bounded negative-count cases.
- **Risks:** Platform dependency on `/dev/full`; timeout-based guards can be flaky on overloaded systems.
- **Study notes:** Explicit comment about avoiding `/dev/zero` indicates implementation has special seek/size fast paths that would mask this failure mode.

## `head.pl`
- **Purpose:** Main Perl functional suite for `head`, covering default behavior, obsolete syntax, suffix multipliers, decimal parsing, NUL bytes, and `-z` mode.
- **Important symbols/config:** `@Tests` table, generated `$in`/`$in_1024` fixtures, obsolete forms (`-1`, `-1c`, `-2b`, `-1k`), `triple_test` expansion, locale forced to `C`.
- **Dependencies:** Perl harness helpers `run_tests` and `triple_test` from coreutils test infrastructure; env flags `DEBUG`, `VERBOSE`.
- **Integration role:** Baseline conformance/regression net for user-facing CLI parsing and output semantics across many historical edge cases.
- **Risks:** Some historical overflow coverage intentionally disabled (`fail-0`), leaving a known portability gap; `$x32_bit_long` is marked FIXME and currently unused.
- **Study notes:** Decimal-not-octal tests (`08`, `010`) encode a compatibility contract that can regress if numeric parsing is refactored.

