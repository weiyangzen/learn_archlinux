# Research: sources/base-system/coreutils/tests/sort/sort-benchmark-random.sh

Source group: `group-001222-6cefddf34ac7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/sort/sort-NaN-infloop.sh`
- **Purpose:** Regression test for historic `sort -g` hangs with NaN inputs (including merge mode and large NaN-only streams).
- **Important symbols/config:** `timeout 10/60`, `sort -g -m F F`, `yes nan | head -n128095 | sort -g`.
- **Dependencies:** `tests/init.sh` harness (`framework_failure_`, `compare`, `Exit`), `timeout`, `yes`, `head`.
- **Integration role:** Guards float parsing/comparison and merge-path termination behavior.
- **Risks:** Timing-dependent (`timeout`) and machine-load sensitivity; large input count can be slow on constrained CI.
- **Study notes:** Explicitly references bug 55212 and version boundary (fixed by v9.2), useful anchor for blame/history.

## FILE: `sources/base-system/coreutils/tests/sort/sort-benchmark-random.sh`
- **Purpose:** Very expensive functional+performance-oriented sort check on large random ASCII data.
- **Important symbols/config:** `very_expensive_`, Perl-generated `500000 x 100` chars, Perl `sort(@list)` as oracle, `time sort`.
- **Dependencies:** Perl (`require_perl_`), shell utilities, harness compare.
- **Integration role:** Stresses large-input correctness and throughput path, not micro-behavior.
- **Risks:** Heavy CPU/RAM and long runtime; Perl sort baseline itself may dominate runtime.
- **Study notes:** Good for profiling regressions, but less deterministic for strict perf assertions across hosts.

## FILE: `sources/base-system/coreutils/tests/sort/sort-buffer-size.sh`
- **Purpose:** Verifies dynamic buffer growth for streaming input and temp-file avoidance behavior.
- **Important symbols/config:** Memory/resource gates via `free -m` and `ulimit -v`; `sort --parallel=1`; explicit `-S 1M` negative case.
- **Dependencies:** GNU `free`, `seq`, `tac`, `sed`, harness helpers (`skip_`, `returns_`).
- **Integration role:** Covers internal memory growth + key-pointer adjustment when buffer relocates.
- **Risks:** Environment-specific (`free` output format, available memory), acknowledged race potential.
- **Study notes:** Strongly tied to temp-file policy semantics (`-S` limit vs implicit growth).

## FILE: `sources/base-system/coreutils/tests/sort/sort-compress-hang.sh`
- **Purpose:** Reproduces/guards against hangs when `--compress-program` is used.
- **Important symbols/config:** Custom `compress` script (`tr 41 14; touch ok`), `-S 1k`, very long `timeout --foreground 1700`.
- **Dependencies:** `timeout`, `seq`, `tac`, executable shell script compressor.
- **Integration role:** Exercises external compressor subprocess lifecycle and temp-file pipeline.
- **Risks:** Very long timeout masks slowness; NFS cleanup quirks handled via conditional `sleep 1`.
- **Study notes:** Comments document Ctrl-C behavior and subprocess kill boundaries (`--foreground` nuance).

## FILE: `sources/base-system/coreutils/tests/sort/sort-compress-proc.sh`
- **Purpose:** Subprocess robustness tests for compressor/decompressor failure modes.
- **Important symbols/config:** `SORT_FAILURE=2`; env-driven compressor hooks `PRE_COMPRESS`/`POST_COMPRESS`; tests for SIGPIPE, impatient exits, pre-exec child.
- **Dependencies:** `stat`, shell process control, harness `expensive_`.
- **Integration role:** Validates error propagation and child-wait correctness across multiple compress paths.
- **Risks:** Kernel buffering can hide EPIPE in edge cases (noted in comments); subtle process timing.
- **Study notes:** Encodes multiple historical regressions (pre-9.9 SIGPIPE behavior; pre-8.7 wait issues).

## FILE: `sources/base-system/coreutils/tests/sort/sort-compress.sh`
- **Purpose:** Core functionality tests for `--compress-program` and compression-path behavior.
- **Important symbols/config:** Fake `gzip`/`dzip`, `PATH` manipulation, SIGCHLD trap immunity check, missing compressor diagnostic.
- **Dependencies:** `require_trap_signame_`, shell `trap`, harness compare.
- **Integration role:** Baseline correctness for compressed temp-file path and CLI error handling.
- **Risks:** Exact diagnostic string assertions can be brittle if wording changes intentionally.
- **Study notes:** Distinguishes “no compression” default path from explicit compressor path.

## FILE: `sources/base-system/coreutils/tests/sort/sort-continue.sh`
- **Purpose:** Ensures `sort` handles low file-descriptor limits during merge and stdin mix.
- **Important symbols/config:** `ulimit -n 7`, explicit closing FDs `3<&- ...`, merge `-n -m`.
- **Dependencies:** Shell `ulimit`, `seq`, `tee`, glob handling workaround.
- **Integration role:** Protects continuation/merge logic under FD exhaustion constraints.
- **Risks:** Platform/shell variance (valgrind and old bash/globbing noted).
- **Study notes:** Useful reference for minimum-FD assumptions in sort merge implementation.

## FILE: `sources/base-system/coreutils/tests/sort/sort-debug-keys.sh`
- **Purpose:** Golden-output test for `sort --debug` key underlining/annotation behavior across many key modes.
- **Important symbols/config:** Massive expected stderr-like annotation text; exercises `-n/-h/-g/-M`, `-k` edge cases, `-z`, locale-specific numeric diagnostics.
- **Dependencies:** Locale vars (`LOCALE_FR_UTF8`), `sed`, `tr`, helper function `number()`.
- **Integration role:** Locks down user-facing debug explainability and key parsing edge semantics.
- **Risks:** Highly brittle by design; minor formatting/wording changes break test.
- **Study notes:** One of the richest behavior specs for key span interpretation and debug UX.

## FILE: `sources/base-system/coreutils/tests/sort/sort-debug-warn.sh`
- **Purpose:** Verifies warning diagnostics emitted by `sort --debug` for ignored/redundant/conflicting options.
- **Important symbols/config:** Sequenced cases `1..17`, locale failure handling (`LC_ALL=missing`), separator-as-number-sign warnings (`-t, -t. -t- -t+`).
- **Dependencies:** `grep -E`, locale behavior differences (musl special-case), harness compare.
- **Integration role:** Regression safety for diagnostic quality and option-analysis logic.
- **Risks:** Diagnostic text tightly asserted; libc/locale behavior divergence requires conditionals.
- **Study notes:** Captures nuanced rule: global options may only affect last-resort comparison depending on key types.

## FILE: `sources/base-system/coreutils/tests/sort/sort-discrim.sh`
- **Purpose:** Tests correctness under discriminator-based internal key summarization assumptions.
- **Important symbols/config:** `getlimits_`, long lexical prefixes, numeric boundary construction from `UINTMAX_MAX/OFLOW`, `-n` and `-h`.
- **Dependencies:** `seq`, `expr`, `printf`, randomization via `sort -R`.
- **Integration role:** Ensures reduced key representations remain order-consistent with full keys.
- **Risks:** Relies on integer limit vars and large generated datasets; potential architecture sensitivity.
- **Study notes:** Good conceptual map of expected comparator invariants for lossy key summaries.

## FILE: `sources/base-system/coreutils/tests/sort/sort-exit-early.sh`
- **Purpose:** Confirms early failure on inaccessible output/input before expensive processing.
- **Important symbols/config:** `skip_if_root_`, `SORT_FAILURE=2`, permission flips via `chmod a-w/a-r`.
- **Dependencies:** `timeout`, harness `returns_`.
- **Integration role:** Protects preflight access checks and side-effect safety (no accidental output creation).
- **Risks:** Permission tests differ under privileged contexts; handled via root skip.
- **Study notes:** Explicitly validates “no output file created on input-read failure” behavior.

## FILE: `sources/base-system/coreutils/tests/sort/sort-field-limit.sh`
- **Purpose:** Regression for out-of-bounds read triggered by huge field offsets (7.2–9.7 range noted).
- **Important symbols/config:** `_POSIX2_VERSION=200809`, obsolescent keys with `${SIZE_MAX}`, optional valgrind wrapping.
- **Dependencies:** `getlimits_`, valgrind detection via `sort --version`.
- **Integration role:** Bounds-safety coverage for parser/field-limit arithmetic.
- **Risks:** Only fully effective with valgrind/ASAN; otherwise may miss latent memory issues.
- **Study notes:** Key file for legacy `+pos -pos` compatibility hardening.

## FILE: `sources/base-system/coreutils/tests/sort/sort-files0-from.pl`
- **Purpose:** Perl harness suite for `--files0-from` argument/input validation.
- **Important symbols/config:** `@Tests` table with expected stderr/exit for extra operand, missing file, zero-length names, `-` disallowance, NUL termination variants.
- **Dependencies:** Coreutils Perl test infra (`run_tests`), C locale environment forcing.
- **Integration role:** Defines CLI contract for filename list ingestion via NUL streams.
- **Risks:** Exact error-string matching can fail on intentional diagnostic edits.
- **Study notes:** Includes behavior contrast note vs `wc` on zero-length filename handling.

## FILE: `sources/base-system/coreutils/tests/sort/sort-float.sh`
- **Purpose:** Validates `sort -g` ordering across floating-point extremes and locale decimals.
- **Important symbols/config:** `dbl_minima_order()` compares `DBL_MIN` vs `LDBL_MIN`; per-locale runs (`C`, `$LOCALE_FR`); equality collapse check with `sort -gu`.
- **Dependencies:** `getlimits_`, `tac`, `grep`, locale availability.
- **Integration role:** Protects general-numeric comparator correctness at representational limits.
- **Risks:** Platform-dependent FP constants/order; script contains compensating swap logic.
- **Study notes:** Good example of adaptive expected-data generation based on runtime FP model.

## FILE: `sources/base-system/coreutils/tests/sort/sort-h-thousands-sep.sh`
- **Purpose:** Exercises `-h` in locale where thousands separator is blank (Swedish).
- **Important symbols/config:** `TEST_LOCALE='sv_SE'`, `locale thousands_sep`, multibyte separator skip, per-key checks `-k 1/2/3/5`.
- **Dependencies:** locale database with `sv_SE`, `wc -c`.
- **Integration role:** Locale-sensitive human-numeric parsing correctness.
- **Risks:** Locale absence or differing locale data causes skip; limited to single-byte separator.
- **Study notes:** Captures tricky interaction between spacing/grouping and SI suffix parsing.

## FILE: `sources/base-system/coreutils/tests/sort/sort-locale.sh`
- **Purpose:** Hard-collation ordering checks against `ls` under specific locales/encodings.
- **Important symbols/config:** `check_hard_collate`, `check_different_from_C`, locales `en_US.iso8859-1` and `$LOCALE_FR_UTF8`, NFC/NFD equality case.
- **Dependencies:** `locale charmap`, `ls`, filesystem name collation behavior.
- **Integration role:** Ensures `sort` collation aligns with locale collation expectations (and `ls` correlation).
- **Risks:** Locale/charmap availability and platform naming differences (macOS note included).
- **Study notes:** Useful for Unicode normalization/collation edge interpretation.

## FILE: `sources/base-system/coreutils/tests/sort/sort-merge-fdlimit.sh`
- **Purpose:** Validates merge behavior under constrained file descriptors and batch-size limits.
- **Important symbols/config:** `ulimit -n 19/20/10`, `--batch-size`, random-source tests, output-as-input merge case with explicit fd setup.
- **Dependencies:** shell fd redirection semantics, `grep` diagnostics, harness `returns_`.
- **Integration role:** Protects resource budgeting logic (including extra random-source fd).
- **Risks:** Shell-specific FD-closing behavior can hide/expose bugs (documented).
- **Study notes:** Detailed comments explain ATF vs non-ATF descriptor availability differences.

## FILE: `sources/base-system/coreutils/tests/sort/sort-merge.pl`
- **Purpose:** Perl table-driven tests for `sort -m` and `--batch-size` validation.
- **Important symbols/config:** `getlimits()` for huge invalid batch sizes, bad temp dir `-T`, cases where temp files are/aren’t required.
- **Dependencies:** Perl test harness `run_tests`, locale pinned to C.
- **Integration role:** Defines merge-mode CLI/error semantics and historical batch-size behavior.
- **Risks:** Error text assertions and rlimit-dependent max batch-size message normalization.
- **Study notes:** Includes regression for prior coupling between batch-size and buffer-size defaults.

## FILE: `sources/base-system/coreutils/tests/sort/sort-month.sh`
- **Purpose:** Tests month-name sort (`-M`) against locale `abmon` canonical ordering.
- **Important symbols/config:** loops locales (`$LOCALE_FR`, `$LOCALE_FR_UTF8`, `ja_JP.utf8`), shuffles month list then re-sorts by `-k2,2M`.
- **Dependencies:** `locale` utility, `shuf`, `nl`, `tr`.
- **Integration role:** Verifies locale month token mapping and abbreviation ordering.
- **Risks:** Falls back to C locale when target locale absent, reducing coverage.
- **Study notes:** Compact oracle construction by comparing with locale’s own `abmon` sequence.

## FILE: `sources/base-system/coreutils/tests/sort/sort-rand.sh`
- **Purpose:** Checks `--random-sort` produces permutation and non-deterministic order.
- **Important symbols/config:** probabilistic “not equal to input” and “two runs differ” checks; optional random non-C locale selection.
- **Dependencies:** `locale -a`, `awk`, numeric re-sort validation.
- **Integration role:** Guards random keying path correctness and locale-independence of permutation validity.
- **Risks:** Probabilistic false failure theoretically possible (acknowledged).
- **Study notes:** Ensures both randomness and conservation of multiset (permutation property).

## FILE: `sources/base-system/coreutils/tests/sort/sort-spinlock-abuse.sh`
- **Purpose:** Reproduces bug where parallel sort spins CPU while blocked on output pipe.
- **Important symbols/config:** `very_expensive_`, pthread requirement, FIFO consumer sleeps (`sleep .1` loop), CPU cap `ulimit -t 7`, `--parallel=2`.
- **Dependencies:** `mkfifo`, pthread-enabled build, timing behavior.
- **Integration role:** Concurrency/backpressure regression guard.
- **Risks:** Load-sensitive; designed to run only in low-load expensive test tier.
- **Study notes:** Distinguishes wall-clock delay from CPU usage to detect spinlock abuse.

## FILE: `sources/base-system/coreutils/tests/sort/sort-stale-thread-mem.sh`
- **Purpose:** Stress regression for stale thread-stack memory access in parallel sort.
- **Important symbols/config:** `very_expensive_`, `require_valgrind_`, pthread gate, 100-iteration valgrind loop with `-S 100K --parallel=2`.
- **Dependencies:** valgrind, optional `gensort`/`shuf`, pthread support.
- **Integration role:** Memory-safety coverage for racey parallel path.
- **Risks:** Very heavy runtime; nondeterministic bug reproduction handled via repetition.
- **Study notes:** Includes pre-check to ensure valgrind itself is sane on host.

## FILE: `sources/base-system/coreutils/tests/sort/sort-u-FMR.sh`
- **Purpose:** Regression test for free-memory read in unique mode with tiny buffers.
- **Important symbols/config:** `require_valgrind_`, crafted long line input, `sort --p=1 -S32b -u`.
- **Dependencies:** valgrind; harness compare.
- **Integration role:** Safety check for `-u` + constrained-buffer key bookkeeping.
- **Risks:** Memory bug may only be observable under dynamic analysis tools.
- **Study notes:** Minimal repro style; pairs well with broader `sort.pl` unique regressions.

## FILE: `sources/base-system/coreutils/tests/sort/sort-unique-segv.sh`
- **Purpose:** Regression for segfault in parallel unique mode.
- **Important symbols/config:** pthread gate, baseline `--parallel=1 -u` expected output, compare against `--parallel=2 -u -S 10b`.
- **Dependencies:** pthread-enabled sort.
- **Integration role:** Confirms parallel uniqueness path equals serial behavior.
- **Risks:** Small synthetic corpus may miss nearby edge classes, but targets known crash shape.
- **Study notes:** Uses many blank lines plus repeated long `z...` lines to stress dedup path.

## FILE: `sources/base-system/coreutils/tests/sort/sort-unique.sh`
- **Purpose:** Basic locale-parameterized correctness test for `sort -u`.
- **Important symbols/config:** fixed input with duplicate `1`; expected deduped ascending output.
- **Dependencies:** locale vars (`C`, `$LOCALE_FR`, `$LOCALE_FR_UTF8`), harness compare.
- **Integration role:** Simple smoke coverage for unique semantics across locales.
- **Risks:** Narrow data shape; complements deeper unique regressions elsewhere.
- **Study notes:** Good starter test when debugging locale interactions for uniqueness.

## FILE: `sources/base-system/coreutils/tests/sort/sort-version.sh`
- **Purpose:** Exercises `--sort=version` natural version ordering across mixed package-like strings.
- **Important symbols/config:** stable sort (`--stable --sort=version`), expected ordering of numeric segments (`5.9 < 5.10`), NUL-data pass via `tr` roundtrip.
- **Dependencies:** `tr`, harness compare.
- **Integration role:** Contract test for version comparator and zero-terminated compatibility.
- **Risks:** Expected file is large and exact; comparator behavior changes require broad fixture updates.
- **Study notes:** Includes tricky case `5.04.0` placement to pin leading-zero behavior under stable sort.

## FILE: `sources/base-system/coreutils/tests/sort/sort.pl`
- **Purpose:** Main comprehensive Perl test matrix for `sort` options, parsing, diagnostics, locales, regressions, and historic bugs.
- **Important symbols/config:** huge `@Tests`, `triple_test` expansion (file/pipe/stdin variants), `_POSIX2_VERSION` injection for old-style `+pos`, locale normalization, expected stderr substitutions.
- **Dependencies:** Perl test framework helpers (`run_tests`, `getlimits`, `triple_test`), locale env vars, many CLI behaviors.
- **Integration role:** Central behavioral spec and regression net for most sort features (`-n/-g/-h/-k/-m/-u/-z`, incompatibilities, diagnostics, legacy syntax).
- **Risks:** High maintenance burden; brittle expected diagnostics; occasional race-sensitive cases are explicitly filtered (`output-is-input.p`).
- **Study notes:** Best single file to understand intended `sort` semantics and historical bug coverage breadth.

