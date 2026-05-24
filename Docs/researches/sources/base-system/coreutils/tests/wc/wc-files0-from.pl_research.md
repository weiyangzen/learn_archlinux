# Research: sources/base-system/coreutils/tests/wc/wc-files0-from.pl

Source group: `group-001237-1e9682494d3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/wc/wc-cpu.sh`
- Purpose: Validates `wc -l` correctness across CPU-accelerated and baseline code paths, including forced disabling of SIMD/AVX hwcaps.
- Important symbols/configuration: `GLIBC_TUNABLES='glibc.cpu.hwcaps=...'`; `wc -l --debug`; random line-count fixture via `shuf`/`seq`; compares `wc_accelerated`, `wc_accelerated_no_avx512`, and `wc_base`.
- Dependencies: `tests/init.sh` harness (`path_prepend_`, `print_ver_`, `framework_failure_`, `Exit`), `wc`, `grep`, `shuf`, `seq`, `head`.
- Integration role: Regression guard for architecture-specific fast paths so optimization changes do not alter output.
- Risks: Environment-sensitive (glibc tunables support, available hwcaps, `--debug` output format); randomization via `shuf` may reduce strict reproducibility.
- Study notes: The `grep 'using.*hardware support' debug && fail=1` check ensures “all hwcaps disabled” path truly avoids hardware acceleration reporting.

### `sources/base-system/coreutils/tests/wc/wc-files0-from.pl`
- Purpose: Comprehensive behavioral matrix for `wc --files0-from`, including invalid input, missing files, duplicates, stdin edge cases, NUL framing, and zero-length names.
- Important symbols/configuration: `@Tests` table-driven cases; localized errors disabled with `LANGUAGE/LANG/LC_ALL='C'`; `getlimits()` used for portable `ENOENT` text.
- Dependencies: Perl test framework functions (`run_tests`, `getlimits`), `wc`, shell redirection modes in test descriptors (`<`, `{IN=>...}`, `{AUX=>...}`).
- Integration role: Canonical parser/CLI contract test for null-delimited filename ingestion; enforces exact diagnostics and totals behavior.
- Risks: Tight coupling to exact error strings and formatting can break on intentional message wording changes; noted FIXME indicates duplication drift risk with `tests/du/files0-from`.
- Study notes: Cases explicitly verify continued processing after invalid zero-length entry (`zero-len`), not just fail-fast semantics.

### `sources/base-system/coreutils/tests/wc/wc-files0.sh`
- Purpose: Shell-level functional tests for `--files0-from` with normal files, stdin-fed name lists, newline-containing filenames, and large-byte-count correctness.
- Important symbols/configuration: Creates `2b`, `2w`, null-delimited `names`; expected output blocks in `exp`; newline filename escaped output expectation (`'1'$'\n''2'`); 1GiB sparse file via `truncate -s1G`.
- Dependencies: `tests/init.sh`, `wc`, `tr`, `printf`, `truncate`, `compare`.
- Integration role: Complements Perl matrix with end-to-end CLI formatting/counting checks and historical regression (byte count bug between v8.24-v8.26).
- Risks: Depends on exact output spacing/quoting policy and filesystem sparse-file behavior.
- Study notes: The conditional `if ! test "$fail" = 1` avoids cascading failures before stdin variant rerun.

### `sources/base-system/coreutils/tests/wc/wc-nbsp.sh`
- Purpose: Verifies `wc -w` treats non-breaking and selected Unicode spaces as word separators under matching locales/charmaps.
- Important symbols/configuration: `check_word_sep()` uses `wc -L` to gate “printable” behavior, then asserts `wc -w` on `"=$char="` equals `2`; locale switches to `en_US.iso8859-1`, `en_US.UTF-8`, `ru_RU.KOI8-R`.
- Dependencies: `tests/init.sh`, `wc`, `printf`, `locale`, `sed`.
- Integration role: Locale-sensitive regression coverage for word-boundary classification (notably pre-8.31 NBSP behavior).
- Risks: Highly environment-dependent (locales may be missing; platform differences noted for FreeBSD/macOS printability).
- Study notes: Test smartly self-skips per charmap, reducing false failures on systems without configured locales.

### `sources/base-system/coreutils/tests/wc/wc-parallel.sh`
- Purpose: Ensures `wc` output lines are emitted atomically under concurrent execution, preventing interleaved/corrupted output.
- Important symbols/configuration: Requires `xargs -P`; creates many files; runs parallel `wc` through `xargs -P2`; filters for lines not matching `0 0 0 ` and checks stderr empty.
- Dependencies: `tests/init.sh`, `xargs`, `find`, `sed`, `grep`, `compare`.
- Integration role: Concurrency robustness test for output-writing path (I/O atomicity under multiple processes).
- Risks: Timing/concurrency tests can be flaky across systems; pattern check assumes touched files stay empty.
- Study notes: Triple `find tmp tmp tmp` amplifies output volume to stress write interleaving likelihood.

### `sources/base-system/coreutils/tests/wc/wc-proc.sh`
- Purpose: Validates `wc -c` behavior on special files (`/proc`, `/sys`) and mixed read/no-read code paths, including offset and large-size handling.
- Important symbols/configuration: Copies proc/sys files and compares counts; `no_read` (2 bytes) vs `do_read` (1 MiB); repeated `{ wc -c; wc -c; } < file` offset checks; optional 1 TiB stress with `timeout`.
- Dependencies: `tests/init.sh`, `wc`, `cp`, `truncate`, `timeout`, `compare`.
- Integration role: Regression suite for low-level file-size/seek/read logic, including historical bugs across specific coreutils versions.
- Risks: Kernel/filesystem dependent availability of `/proc/version` and `/sys/kernel/profiling`; large truncate/timeout behavior platform-dependent.
- Study notes: Explicitly documents and tests prior regressions: offset not updated (8.27–9.2) and 32-bit over-read issues (8.24–9.1).

### `sources/base-system/coreutils/tests/wc/wc-total.sh`
- Purpose: Tests `wc --total` option modes (`never`, `only`, `always`), invalid form handling, and overflow behavior for huge totals.
- Important symbols/configuration: `returns_ 1 wc --total` (invalid usage); `require_sparse_support_`; `getlimits_`; huge sparse file `truncate -s 2E big`; `UINTMAX_MAX` gate for 64-bit overflow assertions.
- Dependencies: `tests/init.sh`, `wc`, `truncate`, `uname`, `compare`.
- Integration role: Defines CLI and arithmetic contract for total-line emission and saturation/error policy.
- Risks: Huge sparse-file tests depend on FS and architecture; explicitly skipped on GNU/Hurd due to memory concerns.
- Study notes: Distinguishes overflow diagnostics from output mode: overflow can be ignored when totals are suppressed (`--total=never`).

### `sources/base-system/coreutils/tests/wc/wc.pl`
- Purpose: Baseline unit-style test matrix for core `wc` options: bytes, lines, words, default triple output, and max line length (`-L`).
- Important symbols/configuration: `@Tests` with `IN_PIPE` inputs and exact expected output strings; locale forced to `C`; includes control-char word case (`"\1\n"`).
- Dependencies: Perl test harness `run_tests`, `wc`.
- Integration role: Fast foundational regression coverage for primary counting semantics and formatting.
- Risks: Exact spacing assertions can break with output-format adjustments; intentionally narrow scope (does not cover advanced options).
- Study notes: Includes a key semantic reminder: `-l` counts newline bytes, not logical line count.

