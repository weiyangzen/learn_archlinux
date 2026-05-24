# Research: sources/base-system/sed/testsuite/read-error-stale-errno.sh

Source group: `group-004420-f5d318bc066d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sed/testsuite/misc.pl`
- Purpose: Large Perl-driven regression matrix for many `sed` behaviors (basic editing, anchors, regex recall, POSIX/GNU quirks, file I/O commands, multiline mode, escapes, and historical bug regressions).
- Important symbols/configuration: `@Tests` array encodes each case (`name`, args/script, `IN`, `OUT`, optional `ERR`/`EXIT`/`CMP`/`AUX`); locale forced to `C` via `LANGUAGE/LANG/LC_ALL`.
- Dependencies: Perl runtime; `run_tests(...)` from the surrounding sed Perl test harness; external `sed` binary on `PATH`.
- Integration role: Acts as a high-density behavioral safety net for parser, executor, substitution engine, addressing, and I/O side effects.
- Risks: Very broad file with complex inline scripts; fragile expected strings; easy to miss semantics when editing due to mixed quoting and embedded NUL/newline content.
- Study notes: Group tests by subsystem (`s///`, addresses, `-z`, sandbox-like behaviors, bug IDs) before changing core logic.

## FILE: `sources/base-system/sed/testsuite/missing-filename.sh`
- Purpose: Verifies `r/R/w/W` commands without filename fail with correct error text and character offsets.
- Important symbols/configuration: `exp-err1`, `exp-err7`; loops over commands; `returns_ 1`.
- Dependencies: `testsuite/init.sh`, harness helpers (`compare`, `returns_`, `framework_failure_`).
- Integration role: Guards diagnostic quality and parser position reporting.
- Risks: Error strings are exact-match; wording changes in sed diagnostics will break test.
- Study notes: Char-position assertions here are intentional parser-regression checks.

## FILE: `sources/base-system/sed/testsuite/newjis.sh`
- Purpose: Regression test for substitution in escaped JIS text streams.
- Important symbols/configuration: Builds binary-ish input via `printf` escape sequences; sed script `s/$?$1$,$-/M9JX6I/`.
- Dependencies: Shell `printf`, sed, harness compare/remove helpers.
- Integration role: Confirms substitution works with legacy encoded byte sequences, not just UTF-8/plain ASCII.
- Risks: Locale/platform `printf` behavior can affect byte exactness.
- Study notes: Treat as byte-level fixture; avoid reformatting literals.

## FILE: `sources/base-system/sed/testsuite/newline-dfa-bug.sh`
- Purpose: Reproduces/guards a sed-4.3 DFA uninitialized-memory bug involving newline transition state.
- Important symbols/configuration: Runs sed under `valgrind --error-exitcode=1`; strips valgrind `==` lines from stderr before compare.
- Dependencies: `require_valgrind_`, `grep`, `sed -i`, valgrind availability.
- Integration role: Memory-safety regression around regex engine state machine transitions.
- Risks: Environment-specific valgrind issues; includes skip workaround for buggy CentOS valgrind.
- Study notes: If this fails only on sanitizer tooling, inspect `err` filtering first.

## FILE: `sources/base-system/sed/testsuite/no-perl`
- Purpose: Sentinel script marking Perl-dependent tests as skipped when Perl is unavailable.
- Important symbols/configuration: Writes skip reason to FD 9; exits `77`.
- Dependencies: Harness convention that FD 9 points to original stderr.
- Integration role: Keeps suite behavior deterministic on minimal systems.
- Risks: If FD 9 contract changes, message visibility breaks.
- Study notes: Exit code `77` is automake-style skip signal.

## FILE: `sources/base-system/sed/testsuite/normalize-text.sh`
- Purpose: Exercises `compile.c:normalize_text()` escaping semantics.
- Important symbols/configuration: Tests `\a\f\n\r\t\v`, backslash-newline normalization, `\cX` mapping, and `\c` end-of-text error path.
- Dependencies: sed parser behavior in script text and transliteration `y///`.
- Integration role: Parser/normalizer correctness for replacement and transliteration strings.
- Risks: Byte-exact expected output; cross-platform line-ending quirks.
- Study notes: Complements (does not duplicate) numeric escape tests mentioned in header comments.

## FILE: `sources/base-system/sed/testsuite/nulldata.sh`
- Purpose: Validates `-z/--null-data` behavior against default newline-delimited mode.
- Important symbols/configuration: Parallel expectations for `s/^./x/`, `=`, `l`, and `F` with both delimiters.
- Dependencies: sed `-z`, harness compares, `printf` with embedded NUL.
- Integration role: Ensures record-splitting and line-oriented commands adapt correctly to NUL mode.
- Risks: Binary output comparisons can be brittle in tooling that mishandles NUL.
- Study notes: Useful reference for semantics differences command-by-command.

## FILE: `sources/base-system/sed/testsuite/obinary.sh`
- Purpose: Tests CRLF/LF behavior on platforms with text-vs-binary file modes (`O_TEXT`/`O_BINARY`).
- Important symbols/configuration: Initial capability check via output size; validates normal vs `-b` and `-i` paths.
- Dependencies: Platform-specific stdio translation behavior; `wc -c`, `cp`, sed `-b`.
- Integration role: Prevents regressions in Windows-like newline handling.
- Risks: Highly platform-dependent; skipped on platforms without default text mode.
- Study notes: Covers stdin/file/pipe/in-place separately to catch path inconsistencies.

## FILE: `sources/base-system/sed/testsuite/panic-tests.sh`
- Purpose: Exercises fatal error paths (“panic stops”) for `-i` workflows.
- Important symbols/configuration: Cases for unwritable temp dir, no input files, non-regular file (FIFO), and terminal device.
- Dependencies: Filesystem permissions, `mkfifo`, optional `tty`, harness `returns_`.
- Integration role: Verifies robust error handling and correct exit code (`4`) for critical failures.
- Risks: Environment privilege/ACL behavior can alter assumptions (explicit skip logic present).
- Study notes: Also tests cleanup/normalization of variable path fragments in diagnostics.

## FILE: `sources/base-system/sed/testsuite/posix-backslash-warn.sh`
- Purpose: Confirms portability warnings in `--posix` mode for backslashed replacement chars.
- Important symbols/configuration: Asserts warn/no-warn matrix for `\n`, `\1`, `\&`, `\\`, `\|`, BRE constructs, and escaped ERE specials.
- Dependencies: sed warning text stability; `--posix` and `-E`.
- Integration role: Locks down POSIX portability diagnostics without over-warning valid constructs.
- Risks: Diagnostic text exactness may break on message wording changes.
- Study notes: Good map of intended warning policy boundaries.

## FILE: `sources/base-system/sed/testsuite/posix-bracket-esc.sh`
- Purpose: Regression for a 2026 `normalize_text` bracket-state bug in `--posix` mode.
- Important symbols/configuration: Reproduces class-plus-`\n`/`\t` sequences where escaped length collapse previously corrupted lookback logic.
- Dependencies: `LC_ALL=C`, sed `-E --posix`, multiline `N`.
- Integration role: Protects parser state machine correctness around bracket classes and escape collapsing.
- Risks: Subtle parser-internal coupling; easy to regress during normalization refactors.
- Study notes: Explicitly compares with non-`--posix` behavior to ensure no unintended changes.

## FILE: `sources/base-system/sed/testsuite/posix-char-class.sh`
- Purpose: Validates character-class parsing differences between GNU extension mode and `--posix`.
- Important symbols/configuration: Cases for `]`, `[[]`, escapes around class, invalid class-like syntax, valid `[[:alpha:]]`.
- Dependencies: sed regex parser, locale-independent ASCII inputs.
- Integration role: Ensures class parsing and escape normalization boundaries are correct in strict mode.
- Risks: Parser changes can shift ambiguous syntax handling.
- Study notes: Header comment gives concrete expected divergence example via `od -a`.

## FILE: `sources/base-system/sed/testsuite/posix-mode-ERE.sh`
- Purpose: Confirms `-E` semantics remain ERE even under `--posix`.
- Important symbols/configuration: `+` specialness under ERE, escaped `\+` literalization, BRE control cases.
- Dependencies: sed BRE/ERE mode switching.
- Integration role: Guards bugfix for historical issue where `--posix -E` mishandled `+`.
- Risks: Mixed-mode parsing changes may reintroduce precedence bugs.
- Study notes: Small but high-value compatibility test.

## FILE: `sources/base-system/sed/testsuite/posix-mode-N.sh`
- Purpose: Tests `N` command EOF behavior differences between GNU mode and POSIX-conforming mode.
- Important symbols/configuration: Compares default, `--posix`, and `POSIXLY_CORRECT=y`; includes `-n` exception.
- Dependencies: sed command execution semantics on EOF.
- Integration role: Encodes standards-vs-GNU behavioral contract for `N`.
- Risks: Easy regression when touching cycle/print logic.
- Study notes: Important for scripts relying on GNU implicit print at EOF.

## FILE: `sources/base-system/sed/testsuite/posix-mode-addr.sh`
- Purpose: Ensures GNU addressing extensions are rejected with `--posix`.
- Important symbols/configuration: Tests `0,/re/`, `addr,+N`, `addr,~N`; validates both GNU success and POSIX failure diagnostics.
- Dependencies: Address parser and error reporter.
- Integration role: Keeps extension gating strict while preserving GNU-mode behavior.
- Risks: Char offsets in expected errors are parser-sensitive.
- Study notes: Includes sanity outputs for comparable non-extension forms.

## FILE: `sources/base-system/sed/testsuite/posix-mode-bad-ref.sh`
- Purpose: Confirms invalid replacement backreference handling differs by mode.
- Important symbols/configuration: `s/abc/\1/g` is error in default mode, silently accepted in `--posix`.
- Dependencies: Replacement parser + POSIX compatibility branch.
- Integration role: Guards mode-dependent compatibility behavior.
- Risks: Counterintuitive semantic split; easy to “fix” incorrectly.
- Study notes: Useful when investigating backref validation reports.

## FILE: `sources/base-system/sed/testsuite/posix-mode-s.sh`
- Purpose: Verifies GNU `s`-command options/extensions are rejected in strict POSIX mode.
- Important symbols/configuration: Checks `i I m M` options, `s///e`, and replacement escapes like `\l`.
- Dependencies: sed substitution option parser; env `POSIXLY_CORRECT`.
- Integration role: Defines exact boundary between GNU features and `--posix`.
- Risks: Distinction between `--posix` and `POSIXLY_CORRECT` is subtle and intentional.
- Study notes: Confirms `POSIXLY_CORRECT` alone does not disable these GNU options.

## FILE: `sources/base-system/sed/testsuite/range-overlap.sh`
- Purpose: Regression for overlapping line-range command interactions.
- Important symbols/configuration: `sed '2,4d;2,3s/^/x/;3,4s/^/y/'`.
- Dependencies: Range state handling across sequential commands.
- Integration role: Prevents line-state corruption where edits leaked beyond deleted ranges.
- Risks: Hard-to-see ordering bugs in command execution pipeline.
- Study notes: Minimal reproducer of historical sed-4.3 issue.

## FILE: `sources/base-system/sed/testsuite/read-error-stale-errno.sh`
- Purpose: Verifies read-error diagnostics don’t append stale `strerror(errno)` when `ferror` is pre-set.
- Important symbols/configuration: FIFO + nonblocking `dd iflag=nonblock`; expects exit `4`; message must contain `read error` but no `: ...` suffix.
- Dependencies: `mkfifo`, `dd` behavior, `sed -s -n '$p'`.
- Integration role: Regression for error-reporting correctness in stream read path (`ck_getdelim` scenario).
- Risks: OS-specific `O_NONBLOCK` inheritance; explicit skip when semantics differ.
- Study notes: Good model for reproducing tricky stream-state bugs.

## FILE: `sources/base-system/sed/testsuite/recursive-escape-c.sh`
- Purpose: Tests `\c` escape handling, including invalid recursive escape rejection.
- Important symbols/configuration: Script cases for `\cA`, `\c[`, `\c]`, terminal `\c`, `\c\\`; invalid `\c\d` must error.
- Dependencies: sed replacement-normalization logic, `LC_ALL=C`.
- Integration role: Guards control-character mapping correctness and safety checks.
- Risks: Byte-level outputs; parser changes can silently alter control-char interpretation.
- Study notes: Includes fallback `od` dump for debugging failures.

## FILE: `sources/base-system/sed/testsuite/regex-errors.sh`
- Purpose: Exercises regex compilation error messages.
- Important symbols/configuration: Invalid backref in address regex (`/\1/`) and modifier on empty regex (`//M`).
- Dependencies: Regex compiler diagnostics and offset reporting.
- Integration role: Ensures clear, stable error handling for malformed regex scripts.
- Risks: Exact wording/char-position sensitivity.
- Study notes: Small targeted diagnostics test.

## FILE: `sources/base-system/sed/testsuite/regex-max-int.sh`
- Purpose: Tests substitution correctness on >2GB single-line input.
- Important symbols/configuration: Sparse file construction via `truncate`; `sed s/a/b/g | tr -d '\0'`.
- Dependencies: Filesystem sparse support, large-file offsets, regex engine integer sizing.
- Integration role: Guards against integer overflow/wrap bugs in regex/substitution loops.
- Risks: Marked `very_expensive_`; may be skipped in normal CI.
- Study notes: Tracks two historical failure modes (silent no-op and partial final-byte miss).

## FILE: `sources/base-system/sed/testsuite/sandbox.sh`
- Purpose: Validates `--sandbox` disables side-effecting commands/options.
- Important symbols/configuration: Error expectations at char positions 1/6/14; tests `r/w/e`, `s///w`, `s///e` with and without sandbox.
- Dependencies: sed sandbox enforcement; file existence checks.
- Integration role: Security boundary regression coverage.
- Risks: One compare line appears inconsistent (`compare exp-err1 err1` after `err2` capture), worth double-checking for latent test bug.
- Study notes: Confirms both diagnostics and absence of side effects (`d/f/h/j` files not created).

## FILE: `sources/base-system/sed/testsuite/stdin-prog.sh`
- Purpose: Tests `-f -` (program from stdin) and program filenames that begin with `-`.
- Important symbols/configuration: Uses `-myprog` fixture and `v9` probe to detect accidental stdin consumption.
- Dependencies: sed option parsing for program-file arguments.
- Integration role: Guards CLI parsing ambiguity around `-f` inputs.
- Risks: Fragile if option parsing or `v` command semantics change.
- Study notes: Good canonical test for dash-prefixed script filenames.

## FILE: `sources/base-system/sed/testsuite/stdin.sh`
- Purpose: Legacy stdin path regression test (old 3.02/3.02.80 bug).
- Important symbols/configuration: Compares `( sed d ; sed G )` fed via `< file` vs `cat stdin | ...`.
- Dependencies: shell pipelines, sed stdin handling.
- Integration role: Ensures consistent behavior across equivalent stdin feeding patterns.
- Risks: Minimal; mostly I/O plumbing.
- Study notes: `remove_cr_inplace` normalizes platform line endings before compare.

## FILE: `sources/base-system/sed/testsuite/subst-mb-incomplete.sh`
- Purpose: Regression for heap overwrite when replacement contains incomplete multibyte sequence.
- Important symbols/configuration: Requires `en_US.utf8`; replacement uses `\L` and partial byte sequence.
- Dependencies: Multibyte locale support and sed case-conversion path.
- Integration role: Memory-safety protection in multibyte substitution code.
- Risks: Locale availability can skip/fail test setup.
- Study notes: Expects exact output and empty stderr.

## FILE: `sources/base-system/sed/testsuite/subst-options.sh`
- Purpose: Coverage-oriented tests for substitution option parsing/execution.
- Important symbols/configuration: Exercises `i/I`, delimiter-follow terminators (`}`, `#`, `;`, newline), numeric occurrence selectors, `m/M`, and CRLF script endings.
- Dependencies: sed substitution parser and multiline engine.
- Integration role: Prevents regressions in option decoding and command termination parsing.
- Risks: Dense option matrix; parser refactors likely to impact this file first.
- Study notes: Good quick reference for valid post-`s///` terminators/options.

## FILE: `sources/base-system/sed/testsuite/subst-replacement.sh`
- Purpose: Tests replacement-side semantics and GNU replacement extensions.
- Important symbols/configuration: Unknown escapes (`\Q`), `\1..\9`, `\0`, `&`, and `\U/\u/\L/\l/\E`.
- Dependencies: Replacement compiler/runtime expansion logic.
- Integration role: Verifies replacement token expansion remains stable.
- Risks: Mode-specific behavior can diverge if POSIX/GNU branches are touched.
- Study notes: Explicitly confirms `\0` as whole-match behavior.

## FILE: `sources/base-system/sed/testsuite/temp-file-cleanup.sh`
- Purpose: Ensures failed `sed -i` invocation does not leave temp files behind.
- Important symbols/configuration: Triggers “no previous regular expression” via `s//b/`; checks directory file list exactly.
- Dependencies: In-place edit temp-file lifecycle.
- Integration role: Prevents filesystem litter and incomplete edit artifacts after parser errors.
- Risks: File-list exactness can be fragile if harness creates extra files in cwd.
- Study notes: Also asserts stderr normalization (SELinux warning removal).

## FILE: `sources/base-system/sed/testsuite/test-mbrtowc.c`
- Purpose: Auxiliary diagnostic utility reporting byte-by-byte `mbrtowc(3)` return values.
- Important symbols/configuration: `die()` wrapper via gnulib `error`; main loop prints `-2/-1/0/1` per input byte.
- Dependencies: libc `mbrtowc`, locale setup (`setlocale(LC_ALL, "")`), gnulib `progname`.
- Integration role: Detects platform `mbrtowc` correctness issues that can cause false failures in sed multibyte tests.
- Risks: Locale-dependent behavior; empty input treated as error.
- Study notes: Comments document expected sequences for UTF-8 and Shift-JIS, useful for environment triage.

## FILE: `sources/base-system/sed/testsuite/title-case.sh`
- Purpose: Tests case-insensitive matching for Greek sigma/stigma/titlecase-related chars in ISO-8859-7 locale.
- Important symbols/configuration: Uses octal byte literals and `/.../Ip` with backreference pattern.
- Dependencies: `require_el_iso88597_locale_`, sed `-r -n`.
- Integration role: Locale-sensitive regex case-folding regression coverage.
- Risks: Locale availability and libc case tables strongly affect results.
- Study notes: Small but important for non-ASCII case mapping correctness.

## FILE: `sources/base-system/sed/testsuite/unbuffered.sh`
- Purpose: Verifies `-u/--unbuffered` consumes only needed input and flushes promptly.
- Important symbols/configuration: Pipeline `( sed -u 1q ; wc -l )` over two-line input expects one line each side.
- Dependencies: sed `-u`, shell redirection/pipeline behavior.
- Integration role: Confirms streaming behavior needed for pipeline interoperability.
- Risks: Timing/buffering differences across platforms/shells could expose flakiness.
- Study notes: Effective minimal test for “leave remaining input for downstream command”.

## FILE: `sources/base-system/sed/testsuite/uniq.good`
- Purpose: Golden expected output for `uniq.sed` test.
- Important symbols/configuration: Deduplicated/normalized long PCRE-source-like content.
- Dependencies: Compared by `uniq.sh`.
- Integration role: Snapshot oracle for script-level dedup behavior.
- Risks: Extremely large, whitespace-sensitive fixture; accidental edits are hard to review.
- Study notes: Treat as generated/fixture data; diff with context tools when updating.

## FILE: `sources/base-system/sed/testsuite/uniq.inp`
- Purpose: Input fixture for `uniq.sed`, containing many repeated adjacent lines and leading blank lines.
- Important symbols/configuration: Constructed to stress adjacent-duplicate removal logic.
- Dependencies: Consumed by `uniq.sh` through external script path.
- Integration role: Drives realistic high-volume dedup scenario.
- Risks: Large fixture makes manual validation difficult.
- Study notes: Pair with `uniq.good` to understand intended “collapse consecutive duplicates only” behavior.

## FILE: `sources/base-system/sed/testsuite/uniq.sed`
- Purpose: Sed script implementing an in-sed equivalent of `uniq` for consecutive duplicate lines.
- Important symbols/configuration: Uses hold space (`h/g`), `N`, backref compare `/^\(.*\)\n\1$/`, and `P/D` loop.
- Dependencies: Core sed multiline/hold-space commands.
- Integration role: Functional script under regression test (`uniq.sh`).
- Risks: Control flow (`b`, `D`) is terse and easy to break with small edits.
- Study notes: Canonical idiom for two-line window dedup in pure sed.

## FILE: `sources/base-system/sed/testsuite/uniq.sh`
- Purpose: Runner that validates `uniq.sed` against `uniq.inp`/`uniq.good`.
- Important symbols/configuration: Uses `$abs_top_srcdir/testsuite` fixtures; normalizes CR before compare.
- Dependencies: `init.sh`, sed binary under test, external fixture files.
- Integration role: Integrates script fixture and expected output into main suite.
- Risks: Path assumptions (`abs_top_srcdir`) must be valid in harness.
- Study notes: Straightforward harness wrapper; failures usually point to script semantics, not runner logic.

## FILE: `sources/base-system/sed/testsuite/utf8-ru.sh`
- Purpose: Tests GNU replacement case-conversion (`\u`, `\U`) on Cyrillic UTF-8 bytes.
- Important symbols/configuration: Builds 4 sed scripts/expected outputs from raw octal bytes; runs in forced `ru_RU.UTF-8` and optionally current UTF-8 locale.
- Dependencies: `require_ru_utf8_locale_`, locale utilities, multibyte conversion support.
- Integration role: Verifies Unicode-aware case mapping and no partial-byte corruption fallback.
- Risks: Script has an apparent variable typo (`l=...` then `case "$n"`), which may bypass the optional second phase.
- Study notes: Strong fixture for validating safe behavior when full case mapping is unavailable (input should remain unmodified).

## FILE: `sources/base-system/sed/testsuite/word-delim.sh`
- Purpose: Regression test for sed-4.6 DFA bug around word boundary `\b` in substitution.
- Important symbols/configuration: `sed 's/.\bx//'` tested in `C` and `en_US.UTF-8`.
- Dependencies: `require_en_utf8_locale_`, regex word-boundary semantics.
- Integration role: Ensures boundary handling is correct in both single-byte and multibyte locales.
- Risks: Locale-dependent class/word rules can vary.
- Study notes: Very small reproducer with good cross-locale coverage.

## FILE: `sources/base-system/sed/testsuite/xemacs.good`
- Purpose: Expected output fixture for `xemacs.sh` script transformation.
- Important symbols/configuration: Shows filtered/comment-preserved and quoted transformed makefile-like lines.
- Dependencies: Compared directly against `out` from `xemacs.sed`.
- Integration role: Oracle for script behavior inspired by XEmacs config processing.
- Risks: Quote and whitespace sensitivity; easy to drift if script changes.
- Study notes: Use as behavioral spec for the generated `xemacs.sed` program.

## FILE: `sources/base-system/sed/testsuite/xemacs.inp`
- Purpose: Input fixture (Makefile.in-like content) for XEmacs-inspired sed transformation test.
- Important symbols/configuration: Includes comments, assignments, escaped continuations.
- Dependencies: Consumed by `xemacs.sh`.
- Integration role: Realistic source text to validate filtering/quoting rules.
- Risks: Manual edits can unintentionally invalidate expected transformation patterns.
- Study notes: Keep synchronized with `xemacs.good` when intentionally changing transform logic.

## FILE: `sources/base-system/sed/testsuite/xemacs.sh`
- Purpose: Runner that generates `xemacs.sed`, transforms `xemacs.inp`, and compares with `xemacs.good`.
- Important symbols/configuration: Script removes generated-comment lines, normalizes comments, quotes non-comment content.
- Dependencies: `init.sh`, sed, fixture files under `$abs_top_srcdir/testsuite`.
- Integration role: End-to-end test of a non-trivial external sed script pattern.
- Risks: Generated script in heredoc is compact; subtle regex edits can alter many output lines.
- Study notes: Useful template for testing “script generated at runtime” scenarios.

