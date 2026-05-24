# Research: sources/base-system/grep/tests/backslash-s-and-repetition-operators

Source group: `group-003294-315692a44992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/grep/tests/100k-entries`
- **Purpose / role:** Regression + scalability test for recursive grep over very large directory entry counts (100k files), specifically guarding against old ENOTSUP exit-2 failure paths.
- **Key symbols / deps:** Uses `init.sh` helpers (`path_prepend_`, `expensive_`, `returns_`, `compare`, `Exit`), shell `seq|xargs touch`, and `grep -r`.
- **Risks / study notes:** Marked expensive; depends on FS behavior/perf and `xargs` limits. Expected result is clean no-match (`exit 1`, empty stdout/stderr), not error.

### FILE: `sources/base-system/grep/tests/Coreutils.pm`
- **Purpose / role:** Perl test harness library used by `.pl` tests to declare structured test specs and execute/validate grep behavior (I/O, exit, env, substitutions, comparisons).
- **Key symbols / deps:** `run_tests`, `triple_test`, `getlimits`; internal helpers (`_process_file_spec`, `_compare_files`, `_at_replace`); depends on `FileHandle`, `File::Compare`, shell `system`, `diff`.
- **Risks / study notes:** Uses `eval` for output substitutions and command-string execution; several `FIXME`s (cleanup, ctor/dtor spec). Core integration point for `filename-lineno.pl`-style tests.

### FILE: `sources/base-system/grep/tests/CuSkip.pm`
- **Purpose / role:** Standardized skip helper for Perl tests; emits skip diagnostics and exits `77` (Automake skip code).
- **Key symbols / deps:** `skip($msg)`, hardcoded stderr FD `9` mirror; uses Perl `warn`, `open ">&9"`, `exit 77`.
- **Risks / study notes:** Hardcoded FD is brittle (comment acknowledges). Integration relies on test harness opening FD 9 in `TESTS_ENVIRONMENT`.

### FILE: `sources/base-system/grep/tests/CuTmpdir.pm`
- **Purpose / role:** Perl module to create/chdir into isolated temp dirs for tests, with signal-safe cleanup/chmod handling.
- **Key symbols / deps:** `import`, `chmod_tree`, signal hooks for `INT/TERM/HUP`, `File::Temp::tempdir`, `File::Find`.
- **Risks / study notes:** Complex cleanup semantics (END block, signal re-raise). Important for reliable temp-file isolation and permission normalization on teardown.

### FILE: `sources/base-system/grep/tests/Makefile.am`
- **Purpose / role:** Central test-suite manifest/configuration for grep tests, including test list, harness compilers, environment wiring, expected failures.
- **Key symbols / deps:** `TESTS`, `XFAIL_TESTS`, `TESTS_ENVIRONMENT`, Perl harness options (`-MCoreutils -MCuSkip -MCuTmpdir`), helper binary `get-mb-cur-max`.
- **Risks / study notes:** Environment shaping is critical (PATH, locale, MALLOC_PERTURB_, FD 9). `XFAIL_TESTS` documents known regex-engine bugs and build-variant differences.

### FILE: `sources/base-system/grep/tests/backref`
- **Purpose / role:** Basic backreference correctness and error-status regression checks.
- **Key symbols / deps:** Uses BRE/ERE backref patterns, multi-`-e` behaviors, expected statuses `0/1/2`.
- **Risks / study notes:** Mixes semantic correctness and parser error checks; useful baseline for backref locality and invalid pattern handling.

### FILE: `sources/base-system/grep/tests/backref-alt`
- **Purpose / role:** Reproduces glibc regex alternation/backref edge bugs, including historical assertion failure path.
- **Key symbols / deps:** ERE alternation patterns with out-of-range refs (`\1`, `\2`), accepts either status `1` or `2`.
- **Risks / study notes:** POSIX ambiguity acknowledged; test intentionally permissive on validity interpretation but strict on “no crash/abort”.

### FILE: `sources/base-system/grep/tests/backref-anchor`
- **Purpose / role:** Tests interaction of backreferences with line anchors and optional groups.
- **Key symbols / deps:** `grep -Eo '^(.?)(.?).?\2\1'` variants, `returns_ 1`, output/err comparisons.
- **Risks / study notes:** Distinguishes anchored vs unanchored outcomes; catches subtle matcher state/anchor bugs.

### FILE: `sources/base-system/grep/tests/backref-multibyte-slow`
- **Purpose / role:** Performance regression test for formerly near-quadratic backref matching in UTF-8 locales.
- **Key symbols / deps:** `require_en_utf8_locale_`, `require_timeout_`, AWK-generated input, Perl timing to derive timeout budget.
- **Risks / study notes:** Timing-sensitive; dynamic timeout mitigates host variance. Ensures locale-aware engine stays tractable.

### FILE: `sources/base-system/grep/tests/backref-word`
- **Purpose / role:** Verifies `-w`/`-x` semantics with backreferences across locales.
- **Key symbols / deps:** Locale loop (`en_US.UTF-8`, `zh_CN`, `LOCALE_FR_UTF8`), BRE backref `\(foo\) \1`.
- **Risks / study notes:** Ensures word-boundary logic and whole-line matching don’t mis-handle backref expansion in multibyte contexts.

### FILE: `sources/base-system/grep/tests/backslash-dot`
- **Purpose / role:** Regression for escaped literal dot `\.` matching.
- **Key symbols / deps:** Minimal input/output/err compare.
- **Risks / study notes:** Simple parser/lexer guard; catches accidental metachar handling regressions.

### FILE: `sources/base-system/grep/tests/backslash-s-and-repetition-operators`
- **Purpose / role:** Ensures `\s`/`\S` work correctly with repetition operators under C and UTF-8 locales.
- **Key symbols / deps:** `require_en_utf8_locale_`; tests `+ * ? {1}` forms.
- **Risks / study notes:** Cross-locale behavior can diverge; validates consistency of shorthand character classes with quantifiers.

### FILE: `sources/base-system/grep/tests/backslash-s-vs-invalid-multibyte`
- **Purpose / role:** Confirms invalid UTF-8 bytes are not treated as matching `\s` or `\S`.
- **Key symbols / deps:** UTF-8 locale setup, invalid byte input (`\202`), expects no matches.
- **Risks / study notes:** Important for encoding-error boundaries and avoiding false positives on malformed input.

### FILE: `sources/base-system/grep/tests/big-hole`
- **Purpose / role:** Verifies efficient sparse-file skipping with `--binary-file=without-match` and `SEEK_HOLE`.
- **Key symbols / deps:** `expensive_`, `require_perl_`, Perl `sysseek` capability probe, huge sparse file via `dd`.
- **Risks / study notes:** Highly platform/FS-dependent; skips when `SEEK_HOLE` unavailable. Guards both correctness and performance.

### FILE: `sources/base-system/grep/tests/big-match`
- **Purpose / role:** Tests behavior on >2GiB matching lines and overflow/oom diagnostics.
- **Key symbols / deps:** `expensive_`, giant file creation (`dd seek=2048`), pattern loop, diagnostic/status classification.
- **Risks / study notes:** Memory-heavy and host-sensitive; allows skip on known library/memory limitations rather than hard fail.

### FILE: `sources/base-system/grep/tests/binary-file-matches`
- **Purpose / role:** Checks canonical “binary file matches” stderr diagnostic behavior.
- **Key symbols / deps:** NUL-containing stdin, options `''` and `-s`, expected stderr text.
- **Risks / study notes:** Ensures `-s` does not suppress this specific binary-match notice unexpectedly.

### FILE: `sources/base-system/grep/tests/bogus-wctob`
- **Purpose / role:** Regression around multibyte character class simplification and `wctob`-related behavior.
- **Key symbols / deps:** UTF-8 locale, pattern `[à]` vs raw byte input.
- **Risks / study notes:** Distinguishes no-match (`1`) from parser/runtime error (`2`); catches locale conversion pitfalls.

### FILE: `sources/base-system/grep/tests/bre`
- **Purpose / role:** Runs generated BRE conformance script from Spencer dataset.
- **Key symbols / deps:** `bre.awk` + `bre.tests`, shell runner `${re_shell-${SHELL-sh}}`.
- **Risks / study notes:** Data-driven baseline for BRE parser/matcher behavior; depends on AWK and generated script integrity.

### FILE: `sources/base-system/grep/tests/bre.awk`
- **Purpose / role:** Generator that converts BRE test vectors into executable shell assertions.
- **Key symbols / deps:** `FS="@"`, `NF==3` active test generation, failure counters.
- **Risks / study notes:** Quoting/escaping correctness is critical; commented-out branches indicate historical nonconformance handling.

### FILE: `sources/base-system/grep/tests/bre.tests`
- **Purpose / role:** BRE test corpus defining expected statuses and error codes for diverse patterns.
- **Key symbols / deps:** `@`-separated format consumed by `bre.awk`; includes `BADRPT/EBRACE/...` expectations.
- **Risks / study notes:** Contains legacy “TO CORRECT” annotations; useful to track standards-vs-implementation compromises.

### FILE: `sources/base-system/grep/tests/c-locale`
- **Purpose / role:** Validates matching behavior for all single-byte values in C locale line contexts.
- **Key symbols / deps:** loops bytes `1..255`, `tr` transformation, `wc -l` guard, `grep .`.
- **Risks / study notes:** Early-exit on failure improves diagnosability; catches byte-classification edge cases.

### FILE: `sources/base-system/grep/tests/case-fold-backref`
- **Purpose / role:** Ensures case-insensitive matching interacts correctly with backreferences.
- **Key symbols / deps:** `grep -Ei '(foo) \1'` across UTF-8/unibyte locales.
- **Risks / study notes:** Backref case-fold semantics are subtle; this is a compact cross-locale guard.

### FILE: `sources/base-system/grep/tests/case-fold-backslash-w`
- **Purpose / role:** Regression where `\W` incorrectly became `\w` under `-i`.
- **Key symbols / deps:** Locale-sensitive probes (`C.ASCII`, `C`, `en_US.UTF-8`), helper `fail_`.
- **Risks / study notes:** Branches for platform locale quirks; focuses on preserving token-class polarity under case folding.

### FILE: `sources/base-system/grep/tests/case-fold-char-class`
- **Purpose / role:** Checks case-insensitive behavior for bracket literals `[y]`/`[Y]`.
- **Key symbols / deps:** Locale loop, expected single-line outputs.
- **Risks / study notes:** Simple but important for class/literal case-fold equivalence.

### FILE: `sources/base-system/grep/tests/case-fold-char-range`
- **Purpose / role:** Verifies `[a-z]` and `[A-Z]` behavior under `-i`.
- **Key symbols / deps:** Multibyte locale loop, explicit expected files.
- **Risks / study notes:** Range semantics can drift with locale/collation; this test fixes intended grep behavior.

### FILE: `sources/base-system/grep/tests/case-fold-char-type`
- **Purpose / role:** Ensures `[[:lower:]]` and `[[:upper:]]` interact correctly with `-i`.
- **Key symbols / deps:** Locale loop, controlled numeric/punct mix input.
- **Risks / study notes:** Validates character-class + case-fold integration, not just literal/range matching.

### FILE: `sources/base-system/grep/tests/case-fold-titlecase`
- **Purpose / role:** Extensive Unicode case-fold equivalence regression (titlecase/special mappings), comparing regex/dfa/fixed engines.
- **Key symbols / deps:** `require_en_utf8_locale_`, `require_compiled_in_MB_support`, 25 curated codepoint triplets, optional ISO-8859-7 subtest.
- **Risks / study notes:** High-value consistency test across matcher implementations; catches non-reflexive and multi-codepoint mapping subtleties.

### FILE: `sources/base-system/grep/tests/char-class-multibyte`
- **Purpose / role:** Regression for multibyte bracket class crashes/mis-matches.
- **Key symbols / deps:** UTF-8 locale requirements, tests accented chars and invalid prefix byte behavior.
- **Risks / study notes:** Includes expected non-match on malformed byte sequence, guarding both correctness and robustness.

### FILE: `sources/base-system/grep/tests/char-class-multibyte2`
- **Purpose / role:** Additional multibyte class repetition regression (`{1,2}` with accented char).
- **Key symbols / deps:** UTF-8 locale support, ERE grouping/range pattern.
- **Risks / study notes:** Targets previously crashing path (grep-2.14); checks combined class+quantifier handling.

### FILE: `sources/base-system/grep/tests/color-colors`
- **Purpose / role:** Ensures deprecated `GREP_COLOR` triggers warning and color output remains consistent with `GREP_COLORS`.
- **Key symbols / deps:** controlled `LC_ALL=C`, explicit expected warning text, `--color=always`.
- **Risks / study notes:** Environment-variable precedence and deprecation messaging are easy to regress; this locks behavior.

### FILE: `sources/base-system/grep/tests/context-0`
- **Purpose / role:** Verifies `-C 0` context output format and separator behavior.
- **Key symbols / deps:** fixed input with two matches, expected `--` separator.
- **Risks / study notes:** Guards formatting contract, especially around zero-context edge case.

### FILE: `sources/base-system/grep/tests/count-newline`
- **Purpose / role:** Ensures newline accounting remains correct when DFA transition tables rebuild.
- **Key symbols / deps:** long numeric line + `b`, `grep -f in in`.
- **Risks / study notes:** Subtle internal state bug detector; small script with high structural coverage value.

### FILE: `sources/base-system/grep/tests/dfa-coverage`
- **Purpose / role:** Drives remaining reachable code in `dfa.c:match_mb_charset`.
- **Key symbols / deps:** UTF-8+MB support requirements, pattern `[^_]|$`.
- **Risks / study notes:** Primarily coverage-oriented; useful for preventing dead-path regressions in multibyte DFA logic.

### FILE: `sources/base-system/grep/tests/dfa-heap-overrun`
- **Purpose / role:** Regression for historical DFA heap overrun on complex nested alternation/repetition.
- **Key symbols / deps:** `returns_ 1 grep -E '(^| )*(a|b)*(c|d)*( |$)' < /dev/null`.
- **Risks / study notes:** No-output negative test emphasizes safety (no crash/overrun) over match semantics.

### FILE: `sources/base-system/grep/tests/dfa-infloop`
- **Purpose / role:** Prevents DFA infinite loop on word-boundary-related pattern.
- **Key symbols / deps:** `require_timeout_`, `timeout 10`, pattern `c\b[x ]`.
- **Risks / study notes:** Timeout-based safety regression; crucial for nontermination detection.

### FILE: `sources/base-system/grep/tests/dfa-invalid-utf8`
- **Purpose / role:** Tests that invalid UTF-8 sequences are not matched by dot/backref constructs in UTF-8 locale.
- **Key symbols / deps:** malformed bytes in inputs, plain and backref ERE patterns.
- **Risks / study notes:** Script appears to compare `/dev/null err1` though stderr redirected to `err`; likely typo risk in test itself.

### FILE: `sources/base-system/grep/tests/dfaexec-multibyte`
- **Purpose / role:** Multibyte regression for DFA execution with alternation and POSIX classes.
- **Key symbols / deps:** locale loop, ERE repetition patterns over simple inputs.
- **Risks / study notes:** Confirms order-insensitivity (`[a]|[b]` vs `[b]|[a]`) and class handling under multibyte locales.

### FILE: `sources/base-system/grep/tests/empty`
- **Purpose / role:** Validates semantics of empty pattern (`match all`) vs empty pattern file (`no patterns`) across `-E/-F/-w/-x`.
- **Key symbols / deps:** `require_timeout_`, many status checks on `-e ''` and `-f /dev/null`.
- **Risks / study notes:** High matrix coverage; protects against hangs and status regressions on degenerate pattern inputs.

### FILE: `sources/base-system/grep/tests/empty-line`
- **Purpose / role:** Ensures empty-line patterns and newline-containing pattern files match as specified.
- **Key symbols / deps:** loops over `''/-E/-F`, embedded newline patterns, `-e` and `-f` paths.
- **Risks / study notes:** Includes non-newline-terminated pattern-file edge case; good parser/readline behavior coverage.

### FILE: `sources/base-system/grep/tests/empty-line-mb`
- **Purpose / role:** Multibyte locale regression for `^$` with `-i` and `-n`.
- **Key symbols / deps:** UTF-8 locale, expected `2:` line-number output.
- **Risks / study notes:** Checks both positive and false-positive suppression paths that failed historically.

### FILE: `sources/base-system/grep/tests/encoding-error`
- **Purpose / role:** Defines grep behavior around encoding errors in UTF-8 input (`-I`, default, `-a`).
- **Key symbols / deps:** mixed valid/invalid lines, anchor searches, full-line dot matches.
- **Risks / study notes:** Clarifies intended policy: default skips malformed line for matching in some modes; `-a` treats as text bytes.

### FILE: `sources/base-system/grep/tests/envvar-check`
- **Purpose / role:** Sanitizes environment before tests by unsetting variables that can alter tool behavior/output.
- **Key symbols / deps:** `as_unset` portability probe, variable denylist, exit-on-residual-set.
- **Risks / study notes:** Essential harness stability guard; failure indicates host/test-run contamination.

### FILE: `sources/base-system/grep/tests/epipe`
- **Purpose / role:** Ensures EPIPE write failures don’t emit duplicate write-error diagnostics.
- **Key symbols / deps:** pipeline with bounded AWK producer, PIPE trap behavior, stderr capture choreography.
- **Risks / study notes:** Signal semantics vary by shell/environment; script carefully avoids non-portable PIPE trap patterns.

### FILE: `sources/base-system/grep/tests/equiv-classes`
- **Purpose / role:** Minimal check that equivalence classes (`[[=a=]]`) work in UTF-8 locale.
- **Key symbols / deps:** `require_en_utf8_locale_`, MB support requirement.
- **Risks / study notes:** Known matcher limitations are tracked in `XFAIL_TESTS` depending on regex backend.

### FILE: `sources/base-system/grep/tests/ere`
- **Purpose / role:** Runs generated ERE conformance script from Spencer vectors.
- **Key symbols / deps:** `ere.awk`, `ere.tests`, shell invocation.
- **Risks / study notes:** Canonical ERE regression backbone; complements BRE and locale variants.

### FILE: `sources/base-system/grep/tests/ere.awk`
- **Purpose / role:** Generates executable shell checks from ERE vector file.
- **Key symbols / deps:** `FS="@"`, emits status assertions for `grep -E`.
- **Risks / study notes:** Quoting and line-generation correctness are critical; suppressed NF==4/5 warnings reflect pragmatic tolerance.

### FILE: `sources/base-system/grep/tests/ere.tests`
- **Purpose / role:** Large ERE corpus with expected match/error outcomes.
- **Key symbols / deps:** `@`-delimited vectors, includes syntax/error classes and boundary/locale-sensitive constructs.
- **Risks / study notes:** Mixed “TO CORRECT/POSIX BOTCH/SHELL TROUBLE” tags indicate historical standard/toolchain incompatibilities.

### FILE: `sources/base-system/grep/tests/euc-mb`
- **Purpose / role:** Tests EUC-JP multibyte matching to avoid false positives from byte-in-middle matches.
- **Key symbols / deps:** helper `get-mb-cur-max`, custom `tr` wrapper from `init.cfg`, locale `ja_JP.EUC-JP`.
- **Risks / study notes:** Also checks `-P` unsupported in non-UTF8 multibyte locale (`exit 2`), reinforcing mode constraints.

### FILE: `sources/base-system/grep/tests/false-match-mb-non-utf8`
- **Purpose / role:** Regression for false matches in non-UTF8 multibyte locales (gb18030, big5hkscs).
- **Key symbols / deps:** locale capability checks via `get-mb-cur-max`, crafted byte sequences ending in ASCII-like bytes.
- **Risks / study notes:** Targets DFA byte-tail misinterpretation; strict no-match expectations on `.*7`, `.*m`, and bounded variants.

### FILE: `sources/base-system/grep/tests/fedora`
- **Purpose / role:** Aggregates Fedora bugzilla regressions across many options/features (F, W, UTF-8 brackets, timeout hangs, PCRE).
- **Key symbols / deps:** custom `ok/fail` reporter, conditional timeout-based tests, optional PCRE section.
- **Risks / study notes:** Heterogeneous and distro-legacy focused; useful real-world regression catalog beyond synthetic cases.

### FILE: `sources/base-system/grep/tests/fgrep-infloop`
- **Purpose / role:** Prevents historical `grep -F` infinite loop with multibyte data.
- **Key symbols / deps:** UTF-8 locale + timeout + MB support, encoded fullwidth chars.
- **Risks / study notes:** Accepts 0/1/2 statuses but insists consistency of output with status; robust against backend differences.

### FILE: `sources/base-system/grep/tests/fgrep-longest`
- **Purpose / role:** Ensures `-Fo` prefers longest matching fixed string when alternatives overlap.
- **Key symbols / deps:** pattern file with `abcd`, `c`, `bce`; input `abce`.
- **Risks / study notes:** Guards tie-breaking/precedence behavior in fixed-string matcher.

### FILE: `sources/base-system/grep/tests/file`
- **Purpose / role:** POSIX option combinations around `-f` pattern files for `-E/-F/-G`.
- **Key symbols / deps:** status assertions for match/no-match, empty and null pattern-file semantics.
- **Risks / study notes:** Distinguishes empty-line pattern file (`match all`) from empty file (`match none`), a frequent edge confusion.

### FILE: `sources/base-system/grep/tests/filename-lineno.pl`
- **Purpose / role:** Perl-structured regression tests for diagnostics including `FILENAME:LINENO` for bad regex lines from `-f` files and related error cases.
- **Key symbols / deps:** uses `Coreutils::run_tests`, `ERR_SUBST`, PCRE availability env (`PCRE_WORKS`), multiple test vectors.
- **Risks / study notes:** High diagnostic-contract value; normalizes variant error wording while preserving filename/line semantics.

### FILE: `sources/base-system/grep/tests/fillbuf-long-line`
- **Purpose / role:** Regression for long-line buffering path (`fillbuf`) failures.
- **Key symbols / deps:** very long numeric line input (`%0104681d`), no-match expectation.
- **Risks / study notes:** Small but specific guard for off-by-one/overflow in read-buffer management.

### FILE: `sources/base-system/grep/tests/fmbtest`
- **Purpose / role:** Extensive Czech UTF-8 multibyte behavior and color/highlight regression suite across `-F/-G/-E` and `-i`.
- **Key symbols / deps:** locale charmap validation, rich multilingual corpus, pattern file, ordered/longest color checks.
- **Risks / study notes:** Complex expected-line-number extraction; includes known-skipped failing subtest, signaling unresolved behavior.

### FILE: `sources/base-system/grep/tests/foad1`
- **Purpose / role:** Broad option-interaction suite (notably `-o`, `--color`, `-m/-A`, `-w/-F`) using helper `grep_test`.
- **Key symbols / deps:** custom function normalizes line separators; exercises output format (`-n/-b/-H`) and matching precedence.
- **Risks / study notes:** Very dense behavioral spec; includes early `Exit` before extra UTF-8 section (intentionally skipped legacy block).

### FILE: `sources/base-system/grep/tests/get-mb-cur-max.c`
- **Purpose / role:** Helper binary to probe locale availability/MB width via `MB_CUR_MAX`.
- **Key symbols / deps:** `setlocale(LC_ALL, argv[1])`, prints integer width, exits success/failure.
- **Risks / study notes:** Foundation for many locale-gated tests; if unavailable/miscompiled, many tests skip or mis-detect capabilities.

### FILE: `sources/base-system/grep/tests/glibc-infloop`
- **Purpose / role:** Guards against infloop in glibc regex or included regex backend for a pathological ERE.
- **Key symbols / deps:** compile-time glibc detection via tiny C compile, `CONFIG_HEADER` check for included regex, timeout execution.
- **Risks / study notes:** Backend-conditional skip logic is key; ensures only relevant environments run this stress case.

### FILE: `sources/base-system/grep/tests/grep-dev-null`
- **Purpose / role:** Regression for `-f /dev/null` handling under case-insensitive/fixed modes with empty and nonempty stdin.
- **Key symbols / deps:** locale setup + `returns_ 1` matrix.
- **Risks / study notes:** Ensures no false matches and correct status across mode combinations.

### FILE: `sources/base-system/grep/tests/grep-dev-null-out`
- **Purpose / role:** Confirms robust behavior when writing output to `/dev/null`, including timeout-bounded infinite producer.
- **Key symbols / deps:** AWK endless stream + `timeout`, append redirection case.
- **Risks / study notes:** Catches output path hangs/backpressure issues.

### FILE: `sources/base-system/grep/tests/grep-dir`
- **Purpose / role:** Tests behavior when `-f` argument is a directory, including platform-dependent status ranges.
- **Key symbols / deps:** runtime detection of `cat dir` behavior sets acceptable ranges; helper `status_range`.
- **Risks / study notes:** Portability-focused permissiveness; guards against crashes while tolerating OS errno/status variance.

### FILE: `sources/base-system/grep/tests/hangul-syllable`
- **Purpose / role:** Exhaustive UTF-8 validity and `.` matching regression around Hangul/Jamo and high-plane boundaries.
- **Key symbols / deps:** `check_char` / `check_nonchar` helpers, large octet-range loops, UTF-8 locale.
- **Risks / study notes:** Heavy combinatorial coverage; valuable for decoder correctness and invalid-sequence rejection.

### FILE: `sources/base-system/grep/tests/hash-collision-perf`
- **Purpose / role:** Performance regression test for regex-set hash collisions causing O(N^2).
- **Key symbols / deps:** `require_perl_`, `user_time_`, adaptive `n_pat`, ratio threshold check.
- **Risks / study notes:** Timing-based and load-sensitive; uses baseline/variant ratio to reduce hardware bias.

### FILE: `sources/base-system/grep/tests/help-version`
- **Purpose / role:** Large inherited coreutils-style meta-test for `--help/--version` behavior, expected failure statuses, and executable sanity.
- **Key symbols / deps:** many `*_setup` helpers, `built_programs`, `/dev/full` checks, language loops.
- **Risks / study notes:** Appears broader than grep-only scope; may be reused template. High complexity and host dependency make it maintenance-heavy.

### FILE: `sources/base-system/grep/tests/high-bit-range`
- **Purpose / role:** Regression for high-bit byte handling in bracket ranges in unibyte context.
- **Key symbols / deps:** input `\201`, pattern `[ \201 ]` via `printf`.
- **Risks / study notes:** Ensures no sign-extension or range-classification errors for bytes >=128.

### FILE: `sources/base-system/grep/tests/in-eq-out-infloop`
- **Purpose / role:** Prevents infinite-loop/disk-fill when output redirects to same file as input.
- **Key symbols / deps:** large generated input, diagnostics normalization with `sed`, option exceptions (`-q/-m1/-l/-L`).
- **Risks / study notes:** Critical safety test; explicitly checks required error (`exit 2`) and diagnostic text normalization across platforms.

### FILE: `sources/base-system/grep/tests/include-exclude`
- **Purpose / role:** Regression for `--include/--exclude/--exclude-dir` correctness and historical segfaults.
- **Key symbols / deps:** recursive grep over small tree, sorted comparisons, tests both recursive and non-recursive include code paths.
- **Risks / study notes:** Rich glob/non-glob coverage; exercises subtle path-prefix forms (`x`, `./x`, `x*`).

### FILE: `sources/base-system/grep/tests/inconsistent-range`
- **Purpose / role:** Verifies consistency between `[A-Z]` and backref+range behavior across locales.
- **Key symbols / deps:** locale loop, compare outputs of two related regexes.
- **Risks / study notes:** Detects internal inconsistency between matcher components under locale/case semantics.

### FILE: `sources/base-system/grep/tests/init.cfg`
- **Purpose / role:** Shared test helper config loaded before `init.sh`; defines environment hygiene and many `require_*` gating utilities.
- **Key symbols / deps:** `stderr_fileno_=9`, locale/PCRE/time/perl checks, `expensive_`, `user_time_`, wrappers for `tr`, `yes`, fallback `seq`.
- **Risks / study notes:** Core test infrastructure contract; mistakes here cascade broadly across suite behavior.

### FILE: `sources/base-system/grep/tests/initial-tab`
- **Purpose / role:** Tests `-T` initial-tab alignment behavior with/without filenames and line numbers.
- **Key symbols / deps:** expected formatted outputs (`in:\t...`, `in1: 1:\t...`).
- **Risks / study notes:** Output formatting regressions are common; this locks tab/spacing contracts.

### FILE: `sources/base-system/grep/tests/invalid-multibyte-infloop`
- **Purpose / role:** Prevents `grep -F` infloop on invalid multibyte patterns/input.
- **Key symbols / deps:** UTF-8 + MB support + timeout, encoded invalid byte helper.
- **Risks / study notes:** Distinguishes `-aF` and `-F` expected outcomes; focuses on termination and sane status handling.

### FILE: `sources/base-system/grep/tests/khadafy`
- **Purpose / role:** Famous transliteration-regex regression test ensuring broad variant matching.
- **Key symbols / deps:** `khadafy.regexp` and `khadafy.lines`.
- **Risks / study notes:** Practical “real-data” regex robustness check; strict full corpus match expected.

### FILE: `sources/base-system/grep/tests/khadafy.lines`
- **Purpose / role:** Input corpus of transliterated name variants used by `khadafy` test.
- **Key symbols / deps:** 32 variant lines.
- **Risks / study notes:** Dataset quality directly determines coverage realism of regex tolerance.

### FILE: `sources/base-system/grep/tests/khadafy.regexp`
- **Purpose / role:** Single ERE intended to match many transliteration variants.
- **Key symbols / deps:** alternation/optional fragments around vowels and consonant clusters.
- **Risks / study notes:** Complex human-name regex can over/under-match; serves as stress test more than formal grammar spec.

### FILE: `sources/base-system/grep/tests/kwset-abuse`
- **Purpose / role:** Regression for kwset hard-path segfault with large haystack/needle ratios.
- **Key symbols / deps:** very long generated input and fixed-string needle.
- **Risks / study notes:** Memory/realloc boundary probe; safety-focused no-crash check.

### FILE: `sources/base-system/grep/tests/long-line-vs-2GiB-read`
- **Purpose / role:** Ensures grep handles 2GiB-long lines without read EINVAL regressions.
- **Key symbols / deps:** `expensive_`, giant sparse file, `grep -l`.
- **Risks / study notes:** Can fail due to memory pressure; test explicitly skips on “memory exhausted”.

### FILE: `sources/base-system/grep/tests/long-pattern-perf`
- **Purpose / role:** Performance regression test: 10x regex length should not cause pathological >20x time blow-up.
- **Key symbols / deps:** `expensive_`, `require_perl_`, `user_time_`, baseline and 10x pattern files.
- **Risks / study notes:** Timing variance managed via thresholds and skip for slow baseline hosts.

### FILE: `sources/base-system/grep/tests/many-regex-performance`
- **Purpose / role:** Checks scalability with many regexps (RSS/time regression from 3.4-era behavior).
- **Key symbols / deps:** `expensive_`, optional `/usr/share/dict/linux.words` or generated fallback, `user_time_` ratio check.
- **Risks / study notes:** Host-data and load dependent; adaptive sizing improves robustness.

### FILE: `sources/base-system/grep/tests/match-lines`
- **Purpose / role:** Regression for extra newline emission with `-F -x -o`.
- **Key symbols / deps:** locale and option matrix over `-x`, `-E -x`, `-F -x`, with/without `-o`.
- **Risks / study notes:** Output exactness test; catches subtle print-loop bugs.

### FILE: `sources/base-system/grep/tests/max-count-overread`
- **Purpose / role:** Ensures `-m` stops reading promptly (including when output suppressed), and recent fixes around `-l/-q`.
- **Key symbols / deps:** timeout with endless input, pipe continuation check, `-m1/-m2` cases.
- **Risks / study notes:** Critical for streaming efficiency and pipeline correctness; includes regression markers for v3.11-era bugs.

### FILE: `sources/base-system/grep/tests/max-count-vs-context`
- **Purpose / role:** Defines interaction of `-m1` with trailing context `-A`.
- **Key symbols / deps:** expected first match plus context lines despite nearby second match.
- **Risks / study notes:** Clarifies stop condition semantics with context expansion.

### FILE: `sources/base-system/grep/tests/mb-dot-newline`
- **Purpose / role:** Regression for multibyte DFA bug with `..` pattern not crossing newline incorrectly.
- **Key symbols / deps:** locale loop, expected only `aa` line output.
- **Risks / study notes:** Script computes `out1` but writes to `out`; minor test-script variable inconsistency, semantics still clear.

### FILE: `sources/base-system/grep/tests/mb-non-UTF8-overrun`
- **Purpose / role:** Detects out-of-bounds read in non-UTF8 multibyte locale (`-z` empty input case).
- **Key symbols / deps:** `require_JP_EUC_locale_`, expects status `1`.
- **Risks / study notes:** Particularly valuable under ASAN/valgrind instrumentation.

### FILE: `sources/base-system/grep/tests/mb-non-UTF8-perf-Fw`
- **Purpose / role:** Performance guard for `-Fw` in non-UTF8 multibyte locale.
- **Key symbols / deps:** timeout requirement, huge repeated input, warmup run then strict timeout run.
- **Risks / study notes:** Warmup avoids cold-cache false positives; still environment-sensitive due large I/O.

### FILE: `sources/base-system/grep/tests/mb-non-UTF8-performance`
- **Purpose / role:** Compares unibyte vs multibyte performance for `grep -i`, enforcing bounded slowdown.
- **Key symbols / deps:** `expensive_`, `require_perl_`, adaptive line count, `require_JP_EUC_locale_`, ratio threshold.
- **Risks / study notes:** Designed to detect dramatic regressions while tolerating expected multibyte overhead.

### FILE: `sources/base-system/grep/tests/mb-non-UTF8-word-boundary`
- **Purpose / role:** Regression for false positive `-Fw` word-boundary matches in non-UTF8 multibyte locales.
- **Key symbols / deps:** EUC locale requirement, simple `ab` input, `grep -Fw b` must fail.
- **Risks / study notes:** Tight targeted check for byte-boundary vs character-boundary confusion.

### FILE: `sources/base-system/grep/tests/multibyte-white-space`
- **Purpose / role:** Validates `\s`/`\S` handling for many Unicode whitespace chars under UTF-8, with graded strictness.
- **Key symbols / deps:** `hex_printf_`, modern-system heuristic, per-char expectation classes (`X/x/O`), extra coverage case.
- **Risks / study notes:** Pragmatic pass/warn model acknowledges system table variance; broad Unicode-class behavior probe.

### FILE: `sources/base-system/grep/tests/multiple-begin-or-end-line`
- **Purpose / role:** Regression for anchor alternation patterns that previously matched incorrectly.
- **Key symbols / deps:** two negative grep cases, expect no output.
- **Risks / study notes:** Small but important for anchor handling within alternation branches.

### FILE: `sources/base-system/grep/tests/no-perl`
- **Purpose / role:** Placeholder runner marking Perl tests as skipped when Perl unavailable.
- **Key symbols / deps:** writes skip message to FD 9, exits 77.
- **Risks / study notes:** Relies on harness FD setup; keeps suite deterministic without Perl dependency.

### FILE: `sources/base-system/grep/tests/null-byte`
- **Purpose / role:** Extensive NUL-byte behavior tests in patterns and data (`-f`, `-a`, `-oz`).
- **Key symbols / deps:** locale loop, combinatorial left/right data fragments, anchored/prefix variants.
- **Risks / study notes:** High-value binary/text boundary coverage; distinguishes semantic no-match from hard errors.

### FILE: `sources/base-system/grep/tests/options`
- **Purpose / role:** Basic POSIX option semantics (`-E/-G/-F`, multi-`-e`) and status code checks.
- **Key symbols / deps:** simple pipe-based assertions.
- **Risks / study notes:** Foundational smoke test; includes regression reference for multi-`-e` bug.

### FILE: `sources/base-system/grep/tests/pcre`
- **Purpose / role:** Core sanity checks for `-P` and `-zP` behavior.
- **Key symbols / deps:** `require_pcre_`, checks on `\s`, `-wx`, NUL-separated mode.
- **Risks / study notes:** Minimal but broad mode coverage; verifies PCRE path is usable before deeper PCRE tests.

### FILE: `sources/base-system/grep/tests/pcre-abort`
- **Purpose / role:** Ensures catastrophic PCRE backtracking limit errors are handled gracefully (no abort).
- **Key symbols / deps:** pathological regex `((a+)*)+$`, expect exit `2`.
- **Risks / study notes:** Critical defensive behavior around library error propagation.

### FILE: `sources/base-system/grep/tests/pcre-ascii-digits`
- **Purpose / role:** Confirms `\d/\D` semantics in grep-PCRE are ASCII-digit by default and tests mode toggling with `(?aD)/( ?-aD )`.
- **Key symbols / deps:** UTF-8 locale, PCRE Unicode capability probe, PCRE version feature probe.
- **Risks / study notes:** Version-sensitive behavior explicitly gated; protects against semantic drift with PCRE upgrades.

### FILE: `sources/base-system/grep/tests/pcre-context`
- **Purpose / role:** Tests lookbehind and `-Pzo` context behavior over NUL-separated records.
- **Key symbols / deps:** lookbehind patterns, expected outputs for line and NUL modes.
- **Risks / study notes:** Notes known output imperfection (missing LF in one case), documenting current limitation.

### FILE: `sources/base-system/grep/tests/pcre-count`
- **Purpose / role:** Regression for inconsistency between `grep -P` and `grep -Pc` with binary-ish input.
- **Key symbols / deps:** mixed large numeric/NUL input, expected count `2`.
- **Risks / study notes:** Allows alternate output for binary detection timing, but count semantics remain strict.

### FILE: `sources/base-system/grep/tests/pcre-infloop`
- **Purpose / role:** Prevents infinite loop in certain libpcre match paths with malformed multibyte data.
- **Key symbols / deps:** timeout + UTF-8 + PCRE requirements; pattern `a.?..b`.
- **Risks / study notes:** Termination safety test for external regex engine interaction.

### FILE: `sources/base-system/grep/tests/pcre-invalid-utf8-infloop`
- **Purpose / role:** Ensures `grep -aoP` does not infloop on invalid UTF-8 input.
- **Key symbols / deps:** malformed input with NUL, timeout, expected extracted `_`.
- **Risks / study notes:** Validates output extraction and stderr cleanliness under malformed-data PCRE path.

### FILE: `sources/base-system/grep/tests/pcre-invalid-utf8-input`
- **Purpose / role:** Guards against abort/infloop for invalid UTF-8 under `-P`, including `-aoP`.
- **Key symbols / deps:** malformed input lines, timeout, status checks, expected `k` extraction.
- **Risks / study notes:** Good mixed positive/negative coverage for malformed text in PCRE mode.

### FILE: `sources/base-system/grep/tests/pcre-jitstack`
- **Purpose / role:** Regression around PCRE JIT stack/recursion limit internal errors.
- **Key symbols / deps:** base64 decode tool discovery, gz payload decode, stack-limit handling with `ulimit`.
- **Risks / study notes:** Environment-heavy and tool-dependent; gracefully skips when prerequisites absent.

### FILE: `sources/base-system/grep/tests/pcre-o`
- **Purpose / role:** Minimal regression that `-oP` works and avoids internal match errors.
- **Key symbols / deps:** simple `ab`/`a` case.
- **Risks / study notes:** Tiny smoke test for output-only PCRE path.

### FILE: `sources/base-system/grep/tests/pcre-utf8`
- **Purpose / role:** Verifies Unicode property matching (`\p{S}`, `\P{S}`) and UTF-8 byte/char behavior in `-P`.
- **Key symbols / deps:** UTF-8 locale, Unicode support probe, euro-sign data.
- **Risks / study notes:** Distinguishes UTF-8 locale from C locale semantics for property classes.

### FILE: `sources/base-system/grep/tests/pcre-utf8-bug224`
- **Purpose / role:** Ensures negated PCRE classes (`\D`, `\W`) match multibyte UTF chars correctly.
- **Key symbols / deps:** UTF-8 + PCRE Unicode support gating; tests `ñ` and U+1D11E.
- **Risks / study notes:** Focused regression for bug-specific class behavior with non-ASCII chars.

### FILE: `sources/base-system/grep/tests/pcre-utf8-w`
- **Purpose / role:** Tests UTF-8 word-boundary/word-char correctness in PCRE mode.
- **Key symbols / deps:** UTF-8 + PCRE support checks, `Perú` input, `.\b` and `\w` extraction expectations.
- **Risks / study notes:** Validates non-ASCII word constituent handling, a frequent mismatch point.

### FILE: `sources/base-system/grep/tests/pcre-w`
- **Purpose / role:** Regression for `-Pw` word-boundary behavior with punctuation patterns (`%%`).
- **Key symbols / deps:** multiple tiny inputs with expected match/no-match.
- **Risks / study notes:** Ensures word-boundary logic doesn’t wrongly accept punctuation-only tokens.

### FILE: `sources/base-system/grep/tests/pcre-wx-backref`
- **Purpose / role:** Ensures `-P` combined with `-w`/`-x` handles valid and invalid backrefs correctly.
- **Key symbols / deps:** loops over `w/x`; expected invalid-backref diagnostic text.
- **Risks / study notes:** Diagnostics are exact-string checked, so wording changes can break tests.

### FILE: `sources/base-system/grep/tests/pcre-z`
- **Purpose / role:** Compares `-Pz` with baseline `-z` behavior and tests UTF-8+NUL record handling.
- **Key symbols / deps:** NUL-separated records, count sanity, locale-gated UTF-8 char test.
- **Risks / study notes:** Ensures PCRE path parity with BRE path in NUL mode where applicable.

### FILE: `sources/base-system/grep/tests/posix-bracket`
- **Purpose / role:** Bracket-expression behavior checks in strict POSIX locale (`LC_ALL=C`).
- **Key symbols / deps:** list of bracketed forms tested both positive and negated.
- **Risks / study notes:** Locks down interpretations of collating/equivalence/class syntax under C locale.

### FILE: `sources/base-system/grep/tests/prefix-of-multibyte`
- **Purpose / role:** Prevents false matches when ASCII-like bytes are prefixes/suffixes of multibyte characters.
- **Key symbols / deps:** encoded fullwidth inputs, compares status consistency across regex/dfa/fgrep.
- **Risks / study notes:** Strong cross-engine consistency test in multibyte boundary conditions.

### FILE: `sources/base-system/grep/tests/proc`
- **Purpose / role:** Simple sanity check that grep reads `/proc` pseudo-files safely.
- **Key symbols / deps:** requires `/proc/self/status` readability.
- **Risks / study notes:** Platform-conditional skip; guards special-file read path.

### FILE: `sources/base-system/grep/tests/r-dot`
- **Purpose / role:** Ensures `grep -r PAT` defaults to current directory correctly.
- **Key symbols / deps:** tests plain recursive run, with stdin redirection, and explicit glob args.
- **Risks / study notes:** Catches recursion source selection regressions.

### FILE: `sources/base-system/grep/tests/repetition-overflow`
- **Purpose / role:** Verifies huge repetition counts trigger error (`2`) rather than integer-wrap false matches.
- **Key symbols / deps:** counts `2^32+1/2`, ERE quantifiers.
- **Risks / study notes:** Important overflow safety check in parser/compiler stage.

### FILE: `sources/base-system/grep/tests/reversed-range-endpoints`
- **Purpose / role:** Ensures invalid range `[b-a]` yields exit `2` and expected diagnostic.
- **Key symbols / deps:** runs both BRE and ERE, normalizes diagnostic prefix with `sed`.
- **Risks / study notes:** Locks error classification (invalid regex vs no-match).

### FILE: `sources/base-system/grep/tests/sjis-mb`
- **Purpose / role:** Shift-JIS multibyte boundary tests for false matches and hangs in `-F`/`-E`.
- **Key symbols / deps:** locale discovery among SJIS aliases, timeout, custom encoding helper.
- **Risks / study notes:** Targets cases where ASCII bytes can appear as multibyte suffixes; high relevance for boundary correctness.

### FILE: `sources/base-system/grep/tests/skip-device`
- **Purpose / role:** Confirms `--devices=skip` is ignored for stdin but effective for named special files.
- **Key symbols / deps:** stdin tests plus FIFO+timeout case.
- **Risks / study notes:** Distinguishes stream mode from file traversal mode for device handling.

### FILE: `sources/base-system/grep/tests/skip-read`
- **Purpose / role:** Ensures grep avoids unnecessary reads in cases where result is predetermined.
- **Key symbols / deps:** option matrix (`-m0`, `-f /dev/null`, `-v ""`) across matchers and `-l/-L`.
- **Risks / study notes:** Good short-circuit behavior test for performance and side-effect minimization.

### FILE: `sources/base-system/grep/tests/spencer1`
- **Purpose / role:** Runs generated Spencer ERE tests (first corpus).
- **Key symbols / deps:** `spencer1.awk`, `spencer1.tests`, sources generated script.
- **Risks / study notes:** Ends with `Exit 1` unconditionally in shown content, which appears suspicious/intentional-legacy anomaly to verify.

### FILE: `sources/base-system/grep/tests/spencer1-locale`
- **Purpose / role:** Locale-variant execution of Spencer tests.
- **Key symbols / deps:** `spencer1-locale.awk`, passes extra locale from `LOCALE_FR_UTF8`.
- **Risks / study notes:** Extends conformance matrix to multiple locale definitions.

### FILE: `sources/base-system/grep/tests/spencer1-locale.awk`
- **Purpose / role:** Generates locale-parametrized shell assertions for Spencer vectors.
- **Key symbols / deps:** `test(locale)` function emits `LC_ALL=<locale> grep -E`.
- **Risks / study notes:** Useful for surfacing locale-specific regex-engine divergences.

### FILE: `sources/base-system/grep/tests/spencer1.awk`
- **Purpose / role:** Generator for basic Spencer ERE script.
- **Key symbols / deps:** `FS="@"`, `NF==3` cases, failure counter.
- **Risks / study notes:** Similar risk profile to other AWK generators: quoting/status propagation.

### FILE: `sources/base-system/grep/tests/spencer1.tests`
- **Purpose / role:** Spencer regression vector corpus (ERE semantics, errors, boundaries, repetitions).
- **Key symbols / deps:** `@`-separated expected status/data format.
- **Risks / study notes:** Large historical corpus catches broad parser/matcher edge behaviors.

### FILE: `sources/base-system/grep/tests/spencer2`
- **Purpose / role:** Runs second Spencer corpus using same generator.
- **Key symbols / deps:** `spencer1.awk` + `spencer2.tests`.
- **Risks / study notes:** Also ends with `Exit 1` in shown script; likely inherited oddity worth validating against actual upstream behavior.

### FILE: `sources/base-system/grep/tests/spencer2.tests`
- **Purpose / role:** Alternate/extended Spencer vector corpus with stricter/different expected outcomes.
- **Key symbols / deps:** extensive status/error/match dataset.
- **Risks / study notes:** Includes many nuanced BRE/ERE distinctions and locale/class edge expectations.

### FILE: `sources/base-system/grep/tests/stack-overflow`
- **Purpose / role:** Ensures deep-regex stack overflow is detected and reported cleanly (no segfault).
- **Key symbols / deps:** host/ASAN skips, `ulimit -s`, escalating pattern size loop, expected `grep: stack overflow`.
- **Risks / study notes:** Platform/tooling-sensitive; includes fallback acceptance for regex engines avoiding overflow path.

### FILE: `sources/base-system/grep/tests/status`
- **Purpose / role:** Basic exit-status contract checks (`0` match, `1` no match, `2` error).
- **Key symbols / deps:** file-missing scenarios, `-s`, mixed stdin/file argument order with `-q`.
- **Risks / study notes:** Ensures status precedence when matches and errors coexist.

### FILE: `sources/base-system/grep/tests/surrogate-pair`
- **Purpose / role:** Tests handling of non-BMP UTF-8 chars in data and matching.
- **Key symbols / deps:** UTF-8+MB requirements, checks exact output/no stderr.
- **Risks / study notes:** Guards against wchar-width/platform quirks and former segfaults.

### FILE: `sources/base-system/grep/tests/surrogate-search`
- **Purpose / role:** Tests non-BMP characters in pattern file (`--file=in`) across modes.
- **Key symbols / deps:** UTF-8 support probe via `^.$` on U+10000, then `-i/-E/-F` loop.
- **Risks / study notes:** Includes skip for platforms lacking corresponding wide-char support.

### FILE: `sources/base-system/grep/tests/symlink`
- **Purpose / role:** Validates recursive behavior (`-r` vs `-R`) with symlinks, loops, and dangling links.
- **Key symbols / deps:** generated symlink topology, sorted output comparison, expected status matrix.
- **Risks / study notes:** Important traversal-safety and semantics test; distinguishes logical vs physical recursion.

### FILE: `sources/base-system/grep/tests/tests`
- **Purpose / role:** Master regex vector dataset used by broader regex regression tooling (format documentation included).
- **Key symbols / deps:** flag schema (`b,&,C,i,n,#,p...`), newline/NUL encoding conventions (`N`,`Z`), expected captures.
- **Risks / study notes:** Not directly executable; serves as authoritative semantic corpus for generator-driven tests.

### FILE: `sources/base-system/grep/tests/triple-backref`
- **Purpose / role:** Regression for glibc backref bug (heap violations/malfunction) under complex backrefs.
- **Key symbols / deps:** timeout, warning note, pattern `(.?)(.?)(.?)\3\2\1`.
- **Risks / study notes:** Explicitly acknowledges upstream glibc bug; test still expects correct output despite historical malfunction.

### FILE: `sources/base-system/grep/tests/turkish-I`
- **Purpose / role:** Regression for missing newline/output corruption with Turkish dotted-I case-folding in UTF-8.
- **Key symbols / deps:** repeated U+0130 input, `grep -i ....`.
- **Risks / study notes:** Targets multibyte case-fold expansion behavior and output buffer correctness.

### FILE: `sources/base-system/grep/tests/turkish-I-without-dot`
- **Purpose / role:** Regression for Turkish dotless-I case-folding causing memory leakage/corrupt output.
- **Key symbols / deps:** `require_tr_utf8_locale_`, two crafted inputs (`IIIIIII`, mixed `I`/U+0130).
- **Risks / study notes:** Protects against offset-mapping bugs where lowercase byte lengths differ from originals.

### FILE: `sources/base-system/grep/tests/turkish-eyes`
- **Purpose / role:** Comprehensive Turkish `i/I/İ/ı` case-insensitive matching checks across `-E/-F/-G`, including `-o`.
- **Key symbols / deps:** locale sanity check, per-pattern expected extraction outputs.
- **Risks / study notes:** High semantic complexity; strong guard against locale-specific case-fold regressions.

### FILE: `sources/base-system/grep/tests/two-chars`
- **Purpose / role:** Regression for `-Ff` with duplicate single-char patterns.
- **Key symbols / deps:** locale loop, pattern file with repeated `0`.
- **Risks / study notes:** Script references `$zh` without local initialization (likely inherited env dependency); worth verifying harness context.

### FILE: `sources/base-system/grep/tests/two-files`
- **Purpose / role:** Ensures scanning multiple files of increasing size behaves correctly (ASAN false-positive regression context).
- **Key symbols / deps:** two tiny files, `grep x 1 2`, expect status `1` and empty output.
- **Risks / study notes:** Small but targeted memory-safety smoke check.

### FILE: `sources/base-system/grep/tests/unibyte-binary`
- **Purpose / role:** Tests binary/encoding-error handling in unibyte locales.
- **Key symbols / deps:** `require_unibyte_locale`, input with `\200`, accepts either strict or permissive locale interpretation.
- **Risks / study notes:** Portability-aware expected alternatives avoid false failures across unibyte locale definitions.

### FILE: `sources/base-system/grep/tests/unibyte-bracket-expr`
- **Purpose / role:** Exercises bracket-expression range bug in nontrivial unibyte locale mapping (KOI8-R).
- **Key symbols / deps:** loops bytes 128..255, pattern literal `[byte]` against same-byte file.
- **Risks / study notes:** Strong exhaustive check for byte/wchar mapping correctness in unibyte mode.

### FILE: `sources/base-system/grep/tests/unibyte-negated-circumflex`
- **Purpose / role:** Regression for incorrect parsing of `[^^-^]`.
- **Key symbols / deps:** unibyte locale requirement, simple positive match.
- **Risks / study notes:** Narrow parser edge case but useful for bracket tokenization correctness.

### FILE: `sources/base-system/grep/tests/utf8-bracket`
- **Purpose / role:** Checks bracket-expression matching in UTF-8 and C locales, including `-z` and backref forcing.
- **Key symbols / deps:** options `-qz`/`-qzE`, pattern set with ranges/negation, optional empty backref suffix.
- **Risks / study notes:** Combines NUL-mode and bracket semantics, good for cross-engine path coverage.

### FILE: `sources/base-system/grep/tests/version-pcre`
- **Purpose / role:** Verifies `grep --version` reports PCRE2 version string when built with PCRE.
- **Key symbols / deps:** config-header `HAVE_LIBPCRE` check; `grep -qP` on version output.
- **Risks / study notes:** Output-format contract test; can fail if wording changes upstream.

### FILE: `sources/base-system/grep/tests/warn-char-classes`
- **Purpose / role:** Ensures misuse `[:space:]` emits instructional diagnostic while valid forms don’t.
- **Key symbols / deps:** expected warning text, path-prefix normalization via `sed`, multiple near-miss valid patterns.
- **Risks / study notes:** Diagnostic quality test, not just status behavior; protects user-facing error guidance.

### FILE: `sources/base-system/grep/tests/word-delim-multibyte`
- **Purpose / role:** Tests word-boundary operators (`\<`, `\>`, `-w`, `\b`) with multibyte chars and locale differences.
- **Key symbols / deps:** accented-char input, C vs UTF-8 loop, bug-specific false-match case.
- **Risks / study notes:** Covers both classic and recent regressions; boundary logic is highly error-prone in MB contexts.

### FILE: `sources/base-system/grep/tests/word-multi-file`
- **Purpose / role:** Verifies `-w` behavior across multiple files and filename-prefixed output formatting.
- **Key symbols / deps:** small directory corpus, sorted recursive output vs direct file-list output.
- **Risks / study notes:** Ensures consistent word-match filtering and file-labeling semantics.

### FILE: `sources/base-system/grep/tests/word-multibyte`
- **Purpose / role:** Regression for `\w`/`\W` classification in multibyte locales.
- **Key symbols / deps:** locale availability probe for `zh_CN.UTF-8`, accented input.
- **Risks / study notes:** Confirms non-ASCII letter is word char; complements PCRE-side `\w` tests on default engine.

### FILE: `sources/base-system/grep/tests/write-error-msg`
- **Purpose / role:** Ensures write failures include meaningful errno-based “write error” diagnostics (line-buffered, default, `-q --help`).
- **Key symbols / deps:** `/dev/full`, large input generation, regex check over error outputs.
- **Risks / study notes:** Important UX and error-propagation contract; checks multiple output code paths.

### FILE: `sources/base-system/grep/tests/y2038-vs-32-bit`
- **Purpose / role:** Regression for date/time-related failures on 32-bit systems with post-2038 mtimes.
- **Key symbols / deps:** `touch -t 203901010000`, simple match, clean stderr requirement.
- **Risks / study notes:** Platform-sensitive; skips if `touch` can’t set timestamp.

### FILE: `sources/base-system/grep/tests/yesno`
- **Purpose / role:** Large interaction matrix for `-C`, `-v`, `-o`, `-m`, line/byte prefixes, group separators, and read-cutoff behavior.
- **Key symbols / deps:** synthetic `yesno.txt`, encoded expected fragments (`A..N`, `r*`, `X*`, `z*`), dynamic option loop.
- **Risks / study notes:** High-value behavioral spec for option composition; dense expected-string encoding can be hard to maintain.

### FILE: `sources/base-system/grep/tests/z-anchor-newline`
- **Purpose / role:** Regression for `-z` anchor handling where newline-containing text was incorrectly matched.
- **Key symbols / deps:** UTF-8+MB requirements, NUL-terminated input `a\nb\0`, range-vs-simple-class pattern pairs.
- **Risks / study notes:** Explicitly compares historically failing non-DFA-triggering ranges with always-correct DFA cases.

