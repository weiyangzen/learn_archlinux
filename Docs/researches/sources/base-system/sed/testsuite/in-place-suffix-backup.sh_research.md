# Research: sources/base-system/sed/testsuite/in-place-suffix-backup.sh

Source group: `group-004419-8589507ce0b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sed/testsuite/8bit.good`
- **Purpose:** Golden output fixture for 8-bit substitution test.
- **Important symbols/config:** Non-ASCII byte content; one line differs from input fixture at target replacement location.
- **Dependencies:** Compared by `compare` in `8bit.sh`.
- **Integration role:** Defines expected transformed stream after running `8bit-prog.sed`.
- **Risks:** Encoding/display ambiguity (mojibake in UTF-8 viewers) can hide byte-level intent.
- **Study notes:** Inspect with `od -tx1` when debugging instead of relying on terminal glyphs.

### FILE: `sources/base-system/sed/testsuite/8bit.inp`
- **Purpose:** Input fixture for 8-bit substitution regression test.
- **Important symbols/config:** Contains raw 8-bit text where one byte sequence is expected to be replaced.
- **Dependencies:** Read by `8bit.sh`.
- **Integration role:** Paired with `8bit.good` to verify byte-preserving substitution.
- **Risks:** Locale/editor recoding can corrupt fixture semantics.
- **Study notes:** Validate exact bytes before/after substitution with hex dumps.

### FILE: `sources/base-system/sed/testsuite/8bit.sh`
- **Purpose:** Runs legacy 8-bit substitution test.
- **Important symbols/config:** Creates `8bit-prog.sed` with escaped octets; uses `remove_cr_inplace`, `compare`, `print_ver_`.
- **Dependencies:** `testsuite/init.sh`, built `./sed`, fixtures `8bit.inp`/`8bit.good`.
- **Integration role:** Guards 8-bit-safe `s///` behavior independent of locale glyph rendering.
- **Risks:** Assumes octal-escaped script generation is interpreted consistently by shell/printf.
- **Study notes:** Focus on generated script bytes (`\302\347\317\302` -> `\306\374\313\334`).

### FILE: `sources/base-system/sed/testsuite/8to7.sh`
- **Purpose:** Validates `l` command escaping of non-ASCII bytes (`sed -e 'l;d'`).
- **Important symbols/config:** Programmatically builds binary input via octal `printf`; expected output in literal backslash-octal form.
- **Dependencies:** `init.sh` helpers, `remove_cr_inplace`, `compare`.
- **Integration role:** Ensures canonical printable form for 8-bit data and line endings.
- **Risks:** Heavily depends on portable `printf` octal semantics and exact `l` formatting.
- **Study notes:** Good reference for how GNU sed renders high bytes and wraps long `l` output lines.

### FILE: `sources/base-system/sed/testsuite/Coreutils.pm`
- **Purpose:** Perl mini test framework used by sed Perl tests.
- **Important symbols/config:** Exported `run_tests`, `triple_test`, `getlimits`; typed IO specs (`IN/OUT/ERR/AUX/CMP/EXIT/...`); substitutions (`OUT_SUBST`, `ERR_SUBST`); env controls (`ENV`, `ENV_DEL`).
- **Dependencies:** `FileHandle`, `File::Compare`, shell `diff`, external `getlimits`.
- **Integration role:** Provides declarative test execution and comparison engine for `.pl` tests like `debug.pl`.
- **Risks:** Uses `system $cmd_str` string form (shell interpolation risk if malformed specs); some FIXME paths unfinished; mutable global state (`$Global_count`).
- **Study notes:** Key flow: parse spec -> create temp files -> run command -> transform outputs -> compare -> cleanup.

### FILE: `sources/base-system/sed/testsuite/CuSkip.pm`
- **Purpose:** Standardized skip helper for Perl tests (exit code 77).
- **Important symbols/config:** `skip($msg)` emits to stderr and duplicated FD 9.
- **Dependencies:** Assumes FD 9 logging convention from harness/init config.
- **Integration role:** Enables “skip” semantics compatible with automake test harness.
- **Risks:** Hard-coded fd `9` can drift from harness if changed.
- **Study notes:** Simple module; mostly coupling glue to existing test FD policy.

### FILE: `sources/base-system/sed/testsuite/CuTmpdir.pm`
- **Purpose:** Creates/chdirs into temp test dir and cleans up robustly.
- **Important symbols/config:** `import` hook, `SAVE_TEMPS`, signal handlers (`INT TERM HUP`), `chmod_tree` via `File::Find`.
- **Dependencies:** `File::Temp`, `File::Find`, optional `Cwd`.
- **Integration role:** Isolates Perl tests from cwd pollution and permission issues.
- **Risks:** Cleanup depends on signal path and END block; taint-style prefix validation may skip unexpectedly.
- **Study notes:** Important for understanding temp file locations in Perl test debugging.

### FILE: `sources/base-system/sed/testsuite/backref-anchor.sh`
- **Purpose:** Regression for backreference+anchor regex bug (glibc-inherited behavior).
- **Important symbols/config:** Two ERE substitutions validating no-match and partial-match variants.
- **Dependencies:** `init.sh`, `compare`.
- **Integration role:** Protects regex engine correctness around `^...$` with backrefs.
- **Risks:** Edge behavior can vary if regex backend changes.
- **Study notes:** Useful minimal reproducer for anchored backref matching.

### FILE: `sources/base-system/sed/testsuite/badenc.sh`
- **Purpose:** Tests `z` command clearing pattern space containing invalid UTF-8 bytes.
- **Important symbols/config:** Requires `en_US.UTF-8`; input includes invalid octet `\320`; script uses `H;g;s/\n//;p;z;x`.
- **Dependencies:** Locale helper `require_en_utf8_locale_`.
- **Integration role:** Verifies robust multibyte error handling and `z` semantics.
- **Risks:** Locale availability gates test; behavior differs from `s/.*//` intentionally.
- **Study notes:** Demonstrates why `z` is needed over regex-clearing under invalid multibyte data.

### FILE: `sources/base-system/sed/testsuite/binary.sed`
- **Purpose:** Full sed-implemented stack machine for binary arithmetic/conversions.
- **Important symbols/config:** Command loop `:cmd`; stack encoded in pattern space; ops `b d < > & | ^ ~ D P x r R c l p q`.
- **Dependencies:** GNU sed features, heavy regex/rewrite logic.
- **Integration role:** Stress/feature test for complex sed scripting and branch/substitute behavior.
- **Risks:** High complexity, brittle to subtle regex/engine changes; difficult maintainability.
- **Study notes:** Compare with `binary2.sed`/`binary3.sed` to learn alternative state layouts (pattern vs hold space).

### FILE: `sources/base-system/sed/testsuite/binary.sh`
- **Purpose:** Runs three binary calculator implementations and compares identical output.
- **Important symbols/config:** Shared input script performing IP/mask bit operations; compares `out1/out2/out3` to same expected file.
- **Dependencies:** `binary.sed`, `binary2.sed`, `binary3.sed`.
- **Integration role:** Cross-validates equivalent sed algorithms.
- **Risks:** If all three share same logical bug, cross-check may still pass for narrow fixture.
- **Study notes:** Good harness pattern for multi-implementation equivalence checks.

### FILE: `sources/base-system/sed/testsuite/binary2.sed`
- **Purpose:** Binary calculator variant optimized for speed.
- **Important symbols/config:** Stack in hold space, current command in pattern space; `:cmd` parser; same operator set.
- **Dependencies:** GNU sed branching/substitution semantics.
- **Integration role:** Performance-oriented alternative baseline for `binary.sh`.
- **Risks:** Command parser permissiveness (`:bad` fallback) can silently skip unknown chars.
- **Study notes:** Cleaner separation of command parsing vs stack state than `binary.sed`.

### FILE: `sources/base-system/sed/testsuite/binary3.sed`
- **Purpose:** Size-optimized binary calculator variant for sed command-count-constrained environments.
- **Important symbols/config:** Stores stack+current command in hold space with trailing command markers.
- **Dependencies:** Same arithmetic regex tables and loops as other binary scripts.
- **Integration role:** Regression coverage for compact-state scripting patterns.
- **Risks:** Dense state encoding makes debugging hardest of the three.
- **Study notes:** Useful for studying sed script compression techniques.

### FILE: `sources/base-system/sed/testsuite/bre-star-star.sh`
- **Purpose:** Verifies GNU BRE extension `a**` (equivalent to `a*`) and POSIX rejection under `--posix`.
- **Important symbols/config:** Tests BRE, ERE, and POSIX-mode error text.
- **Dependencies:** Locale forced to `C`; `returns_` helper.
- **Integration role:** Confirms extension behavior and strict-mode boundary.
- **Risks:** Error message string matching is brittle across wording changes.
- **Study notes:** Clear example of extension-vs-POSIX dual testing.

### FILE: `sources/base-system/sed/testsuite/bsd-wrapper.sh`
- **Purpose:** Wraps execution of legacy BSD sed regression script and compares produced `sed.out`.
- **Important symbols/config:** Calls `bsd.sh`, compares against `bsd.good`.
- **Dependencies:** Legacy script and large expected transcript.
- **Integration role:** Preserves broad behavioral compatibility checks from BSD suite.
- **Risks:** Large golden file makes pinpointing failures noisy.
- **Study notes:** Start failures by locating failing “Test X.Y:NNN” markers in `sed.out`.

### FILE: `sources/base-system/sed/testsuite/bsd.good`
- **Purpose:** Golden output transcript for full BSD regression run.
- **Important symbols/config:** Structured sections (`Test N.M:ID`) covering args, addresses, grouping, a/c/d/i, branching, printing, substitutions.
- **Dependencies:** Produced by `bsd.sh`.
- **Integration role:** High-coverage behavioral oracle for legacy sed semantics.
- **Risks:** Huge fixture; small formatting differences can create large diffs.
- **Study notes:** Treat as protocol log; map failures back to generator function in `bsd.sh`.

### FILE: `sources/base-system/sed/testsuite/bsd.sh`
- **Purpose:** Legacy NetBSD-derived sed regression driver (adapted for GNU sed tests).
- **Important symbols/config:** Functions `test_args`, `test_addr`, `test_group`, `test_acid`, `test_branch`, `test_pattern`, `test_print`, `test_subst`, `test_error`; `mark` numbering.
- **Dependencies:** POSIX shell tools, `awk`, temp files `lines*`, script files.
- **Integration role:** Exercises wide command surface and historical corner cases.
- **Risks:** Old script style; mixes undefined/implementation-specific expectations; some tests commented out.
- **Study notes:** Great behavioral catalog; read by test category, not linearly.

### FILE: `sources/base-system/sed/testsuite/bug32082.sh`
- **Purpose:** Valgrind regression for invalid backreference handling (uninitialized reads pre-4.6).
- **Important symbols/config:** Two scenarios (`--posix` and non-posix), expected outputs differ; checks valgrind stderr quirks.
- **Dependencies:** `require_valgrind_`.
- **Integration role:** Memory-safety guard around regex/backref compilation/execution paths.
- **Risks:** Contains likely typo `compare /dev/null err` (actual files are `err-posix`/`err-no-posix`), so script behavior should be re-checked.
- **Study notes:** Review together with `regexp.c` backref safety checks referenced in comments.

### FILE: `sources/base-system/sed/testsuite/bug32271-1.sh`
- **Purpose:** Regression for stray NUL appended by certain `s///` numeric-modifier path.
- **Important symbols/config:** `sed -e 's/$/a/2'` on single-line input should be no-op and not binary-corrupt.
- **Dependencies:** `od` diagnostics only on failure.
- **Integration role:** Guards buffer-copy correctness in substitution engine.
- **Risks:** Only one minimal case; may miss related variants.
- **Study notes:** Failure triage uses hex dumps (`od -tx1`) for clarity.

### FILE: `sources/base-system/sed/testsuite/bug32271-2.sh`
- **Purpose:** Valgrind regression for uninitialized-memory access in regex substitution path.
- **Important symbols/config:** Uses long 40-char lines to trigger bug; command `N; s/$//m2`.
- **Dependencies:** `require_valgrind_`, post-filtering valgrind lines from stderr.
- **Integration role:** Memory-safety test tied to multiline substitution internals.
- **Risks:** Bug workaround grep references `err-no-posix` (not created here), likely stale copy/paste.
- **Study notes:** Candidate for cleanup audit due to inconsistent variable names.

### FILE: `sources/base-system/sed/testsuite/bug80573.sh`
- **Purpose:** Leak regression (one-byte leak in contrived `x` + `s///e` case, pre-4.9).
- **Important symbols/config:** Valgrind full leak-check with definite leaks as errors.
- **Dependencies:** `require_valgrind_`.
- **Integration role:** Keeps `e`-command execution and buffer lifetime leak-free.
- **Risks:** Requires reliable valgrind leak reporting; environment-dependent noise possible.
- **Study notes:** Compact reproducer for `s///e` memory accounting.

### FILE: `sources/base-system/sed/testsuite/cmd-0r.sh`
- **Purpose:** Tests GNU `0rFILE` command semantics and invalid range usage.
- **Important symbols/config:** Validates plain `0r`, `0,/REGEXP/r`, invalid `0,4r`, and `-i` behavior.
- **Dependencies:** `returns_`, `compare_`.
- **Integration role:** Addresses command parser/executor semantics for line-0 address extension.
- **Risks:** Error message text matching sensitive to wording changes.
- **Study notes:** Good reference for `0` address constraints.

### FILE: `sources/base-system/sed/testsuite/cmd-R.sh`
- **Purpose:** Tests uppercase `R` command (read one line per invocation).
- **Important symbols/config:** Covers normal file, missing file (silent), EOF after first/second read, empty file.
- **Dependencies:** basic file fixtures.
- **Integration role:** Ensures incremental read semantics differ from lowercase `r`.
- **Risks:** Behavior around missing files is GNU-specific and can be misunderstood.
- **Study notes:** Includes both EOF code paths (`before get_delim` vs from `get_delim`).

### FILE: `sources/base-system/sed/testsuite/cmd-l.sh`
- **Purpose:** Tests `l` command wrapping width control.
- **Important symbols/config:** Default width, `COLS`, `-l N`, GNU `lN`, POSIX rejection of `lN`.
- **Dependencies:** relies on exact escaping/wrap formatting.
- **Integration role:** Guards output formatting and command parsing options.
- **Risks:** Terminal-width assumptions are bypassed via deterministic input; still sensitive to format tweaks.
- **Study notes:** Demonstrates how sed subtracts one from `COLS` to avoid tty wrapping.

### FILE: `sources/base-system/sed/testsuite/colon-with-no-label.sh`
- **Purpose:** Regression to reject bare `:` without label.
- **Important symbols/config:** Expects compile error `":" lacks a label`.
- **Dependencies:** `returns_`, `compare`.
- **Integration role:** Parser correctness for label syntax.
- **Risks:** Strict string match on diagnostic.
- **Study notes:** Minimal parser-level sanity test.

### FILE: `sources/base-system/sed/testsuite/command-endings.sh`
- **Purpose:** Verifies allowed command separators/endings (`;`, `}`, `#`, newline, EOF) across many command forms.
- **Important symbols/config:** Iterative program list; separate newline-based scripts `nl1..nl10`.
- **Dependencies:** `compare`.
- **Integration role:** Covers `read_end_of_cmd` and related parser finishing logic.
- **Risks:** Broad matrix but still excludes `r/R/w/e` filename-reading rules (explicitly noted).
- **Study notes:** Strong parser-acceptance corpus for regression expansion.

### FILE: `sources/base-system/sed/testsuite/comment-n.sh`
- **Purpose:** Tests first-line `#n` silent-mode activation rules.
- **Important symbols/config:** Distinguishes valid `#n` at first two chars vs non-trigger variants; tests across `-e` and `-f`.
- **Dependencies:** fixture scripts `prog1..prog4`.
- **Integration role:** Protects historically subtle startup parsing behavior.
- **Risks:** Ordering of `-e`/`-f` matters and is easy to break in option parsing refactors.
- **Study notes:** Useful for understanding precedence between inline and file scripts.

### FILE: `sources/base-system/sed/testsuite/compile-errors.sh`
- **Purpose:** Exhaustive checks of compile-time diagnostics and exit statuses.
- **Important symbols/config:** Tests many error classes (`EXCESS_*`, `BAD_STEP`, `BAD_BANG`, POSIX command restrictions, braces/labels, unterminated `y`, etc.).
- **Dependencies:** `returns_`, exact error fixtures.
- **Integration role:** Locks down parser error taxonomy and message stability.
- **Risks:** Duplicated section (`:` address test repeated); very message-text brittle.
- **Study notes:** Best map from user-facing diagnostics to compile.c error branches.

### FILE: `sources/base-system/sed/testsuite/compile-tests.sh`
- **Purpose:** Less-common compile-path tests beyond strict errors.
- **Important symbols/config:** `/dev/stderr` emulation behavior (GNU vs `--posix`), label parsing variants, char-class edge parsing, `v` command, brace/comment command endings, unterminated trailing `a\`.
- **Dependencies:** host `/dev/stderr` availability checks.
- **Integration role:** Validates nuanced parser/feature toggles and compatibility modes.
- **Risks:** Some expectations are implementation-specific and platform-conditional.
- **Study notes:** Complements `compile-errors.sh` with positive/conditional cases.

### FILE: `sources/base-system/sed/testsuite/convert-number.sh`
- **Purpose:** Tests numeric escape conversion (`\d`, `\o`, `\x`) in replacement text.
- **Important symbols/config:** Documents digit limits (3 for `\d`/`\o`, 2 for `\x`), wraparound behaviors, invalid-sequence fallback semantics.
- **Dependencies:** byte-precise expected outputs; `od` debugging on failure.
- **Integration role:** Guards `convert_number()` semantics in compile path.
- **Risks:** Some expected behavior marked “(?)”/implementation-specific; may not be standardized.
- **Study notes:** Excellent spec-by-example for escape parsing quirks.

### FILE: `sources/base-system/sed/testsuite/dc.sed`
- **Purpose:** Large arbitrary-precision RPN calculator implemented entirely in sed.
- **Important symbols/config:** Custom VM markers (`|`, `~`, registers), many command handlers (`print`, `number`, `binop`, `mul`, `div`, `sqrt`, etc.).
- **Dependencies:** GNU sed `-n` script execution; extensive regex-based arithmetic encoding.
- **Integration role:** Extreme stress test of sed execution engine and script expressiveness.
- **Risks:** Highly nontrivial; regressions hard to localize; legacy assumptions about sed limits.
- **Study notes:** Read as interpreter architecture (tokenize/dispatch/state) rather than line-by-line regex initially.

### FILE: `sources/base-system/sed/testsuite/dc.sh`
- **Purpose:** Runs `dc.sed` with two known computations (Easter 2002, sqrt(2) in base16 precision).
- **Important symbols/config:** Builds `easter.dc`, `sqrt2-inp`, compares fixed outputs.
- **Dependencies:** external script `dc.sed`.
- **Integration role:** Functional smoke tests for giant calculator script.
- **Risks:** Narrow scenario coverage relative to `dc.sed` feature set.
- **Study notes:** Good entry point before deeper `dc.sed` internals.

### FILE: `sources/base-system/sed/testsuite/debug-label.sh`
- **Purpose:** Regression for `--debug` crash when labels compiled before debug mode was enabled.
- **Important symbols/config:** Compares `-f prog --debug` vs `--debug -f prog`.
- **Dependencies:** grep on debug output.
- **Integration role:** Protects debug metadata handling and null label name paths.
- **Risks:** Output format changes can break greps.
- **Study notes:** Tests CLI ordering effects on compilation metadata.

### FILE: `sources/base-system/sed/testsuite/debug.pl`
- **Purpose:** Perl-driven matrix test of `--debug` parsing/execution across many commands/addresses.
- **Important symbols/config:** Generates test specs programmatically; uses `OUT_SUBST` to ignore unstable debug text; duplicates tests with/without input.
- **Dependencies:** `Coreutils.pm` test harness; Perl modules.
- **Integration role:** Broad parser/executor coverage for debug mode without snapshotting full verbose output.
- **Risks:** By blanking output lines, it primarily checks non-crash/non-error, not exact debug semantics.
- **Study notes:** Pattern for robust testing of unstable diagnostic formats.

### FILE: `sources/base-system/sed/testsuite/distrib.inp`
- **Purpose:** Fixture email message input for distribution/header-rewrite sed script.
- **Important symbols/config:** Realistic RFC822-like headers and body text.
- **Dependencies:** Consumed by `distrib.sh`.
- **Integration role:** Provides complex multi-header transformation input.
- **Risks:** Long lines and historical formatting; accidental edits break many downstream expectations.
- **Study notes:** Useful corpus for header normalization examples.

### FILE: `sources/base-system/sed/testsuite/distrib.sh`
- **Purpose:** Legacy C News header-munging regression using generated `distrib.sed`.
- **Important symbols/config:** Rewrites/masks specific headers, injects news headers at header/body boundary, transforms `From:` and `Message-Id`.
- **Dependencies:** `distrib.inp`, generated expected `distrib-exp`.
- **Integration role:** End-to-end test of complex addressing, branching, and multiline header logic.
- **Risks:** Very specific policy logic; expected output tied to exact formatting spaces/case.
- **Study notes:** Good nontrivial sed program for mail/news gateway transformations.

### FILE: `sources/base-system/sed/testsuite/envvar-check`
- **Purpose:** Fails test run when environment variables that perturb behavior are set.
- **Important symbols/config:** Unsets/checks large variable list; handles shells without reliable `unset`.
- **Dependencies:** Sourced by `TESTS_ENVIRONMENT` in `local.mk`.
- **Integration role:** Stabilizes tests against user/session environment noise.
- **Risks:** May flag variables intentionally needed in unusual CI setups.
- **Study notes:** Critical first step for reproducible harness behavior.

### FILE: `sources/base-system/sed/testsuite/eval.sh`
- **Purpose:** Exercises `e` command and `s///e`/`s///ep`/`s///pe` behaviors.
- **Important symbols/config:** Script runs nested `sed` commands via eval; preserves specific output ordering with `p`, `i---`, hold-space ops.
- **Dependencies:** shell command execution availability; assumes `sed` in `PATH`.
- **Integration role:** Regression for command-evaluation semantics and print ordering.
- **Risks:** Security-sensitive behavior by design; fragile if command output delimiting changes.
- **Study notes:** Strong reference for subtle differences between `e`, `ep`, and `pe`.

### FILE: `sources/base-system/sed/testsuite/execute-tests.sh`
- **Purpose:** Covers less-common execution-time behaviors.
- **Important symbols/config:** Tests `D`, `P`, `e`, `q/Q`, huge numeric addresses, `r/W`, `T`, `F`, multi-file filename reporting.
- **Dependencies:** helpers `returns_`, `compare_`.
- **Integration role:** Complements parser tests with runtime semantics/edge paths.
- **Risks:** Some cases rely on GNU-specific extensions and exact stderr behavior.
- **Study notes:** Good runtime counterpart to `compile-tests.sh`.

### FILE: `sources/base-system/sed/testsuite/follow-symlinks-stdin.sh`
- **Purpose:** Ensures `--follow-symlinks` does not interfere with stdin processing.
- **Important symbols/config:** Pipe input into sed with option enabled.
- **Dependencies:** none beyond basic sed.
- **Integration role:** Guards option parsing/IO path interaction.
- **Risks:** Minimal coverage but catches a class of unintended global option side effects.
- **Study notes:** Simple regression sentinel.

### FILE: `sources/base-system/sed/testsuite/follow-symlinks.sh`
- **Purpose:** Comprehensive test of `--follow-symlinks` behavior.
- **Important symbols/config:** Validates `F` command filename reporting through symlink chains, static-buffer regression case, missing file diagnostics, absolute links, loops, long-path symlink handling.
- **Dependencies:** symlink-capable filesystem; `sed -i`; `readlink` semantics.
- **Integration role:** Exercises path resolution and inplace-edit symlink policy.
- **Risks:** Platform differences in symlink error strings/errno text.
- **Study notes:** Useful for path-resolution code (`follow_symlinks()` behavior hints in comments).

### FILE: `sources/base-system/sed/testsuite/get-mb-cur-max.c`
- **Purpose:** Helper binary that prints `MB_CUR_MAX` for a locale if settable.
- **Important symbols/config:** `setlocale(LC_ALL, argv[1])`; exits success/failure.
- **Dependencies:** `libsed` support (`progname.h`), C locale APIs.
- **Integration role:** Used by shell tests to detect single-byte vs multibyte locale behavior.
- **Risks:** Locale availability/system locale database differences.
- **Study notes:** Tiny but central to locale-conditional test branches.

### FILE: `sources/base-system/sed/testsuite/help-version.sh`
- **Purpose:** General `--help`/`--version` behavior checker (coreutils-style harness script).
- **Important symbols/config:** `built_programs`, expected failure statuses when writing to `/dev/full`, many per-program setup helpers.
- **Dependencies:** Broad command availability; environment vars (`VERSION`, `EXEEXT`, etc.).
- **Integration role:** In sed suite, effectively checks built sed program integrates with shared conventions.
- **Risks:** Large generic script has many branches irrelevant to sed-only build; environment-sensitive.
- **Study notes:** Understand only sed-relevant paths unless debugging shared harness behavior.

### FILE: `sources/base-system/sed/testsuite/help.sh`
- **Purpose:** Verifies sed help output contains contact line and that usage prelude matches no-args usage.
- **Important symbols/config:** Normalizes first line path component before compare.
- **Dependencies:** `grep`, sed itself for filtering.
- **Integration role:** Keeps user-facing help formatting and usage consistency stable.
- **Risks:** Textual help changes require fixture logic update.
- **Study notes:** Distinguishes explicit `--help` (includes email footer) from implicit usage error output.

### FILE: `sources/base-system/sed/testsuite/in-place-hyphen.sh`
- **Purpose:** Confirms `-` is treated as literal filename under `-i`, not stdin.
- **Important symbols/config:** Creates file `./-`, runs `sed -i ... -`.
- **Dependencies:** `remove_selinux_warning_` helper.
- **Integration role:** Protects argument/file resolution in inplace mode.
- **Risks:** Easy to regress when refactoring input source selection.
- **Study notes:** Important CLI edge case for scripts editing oddly named files.

### FILE: `sources/base-system/sed/testsuite/in-place-suffix-backup.sh`
- **Purpose:** Tests backup suffix resolution patterns for `-i`.
- **Important symbols/config:** Cases: simple suffix, `*` substitution patterns, pathological `***`, suffix resolving to original filename.
- **Dependencies:** `returns_`, SELinux-warning filter.
- **Integration role:** Verifies backup filename algorithm and error handling.
- **Risks:** Filesystem path behavior and rename error text can vary.
- **Study notes:** Good map of GNU sed’s wildcard backup suffix semantics.

### FILE: `sources/base-system/sed/testsuite/inplace-hold.sh`
- **Purpose:** Legacy regression for inplace editing across multiple files with script `x`.
- **Important symbols/config:** `sed -i x file1 file2` empties files due hold/pattern exchange behavior on single-line input.
- **Dependencies:** none beyond compare.
- **Integration role:** Ensures inplace loop handles state reset between files correctly.
- **Risks:** Semantics are non-obvious; failures can look surprising but intentional.
- **Study notes:** Check per-file cycle initialization during inplace execution.

### FILE: `sources/base-system/sed/testsuite/inplace-selinux.sh`
- **Purpose:** Tests SELinux context behavior for inplace edits with and without `--follow-symlinks`.
- **Important symbols/config:** Requires SELinux enabled and sed built with SELinux support; uses `chcon`, `ls -Z`.
- **Dependencies:** SELinux utilities and policy allowing label changes.
- **Integration role:** Guards security-context preservation/selection policy.
- **Risks:** Highly environment-dependent; often skipped.
- **Study notes:** Distinguishes context source: symlink vs target file under follow mode.

### FILE: `sources/base-system/sed/testsuite/invalid-mb-seq-UMR.sh`
- **Purpose:** Valgrind regression for uninitialized memory read when inserting invalid multibyte sequence.
- **Important symbols/config:** Japanese EUC locale checks; replacement uses case-conversion escape with invalid byte (`\xb2`).
- **Dependencies:** `require_valgrind_`, locale validation helpers.
- **Integration role:** Memory-safety coverage for multibyte case-mapping path.
- **Risks:** Locale and valgrind reliability issues can cause skips/flakes.
- **Study notes:** Good template for locale-qualified valgrind regressions.

### FILE: `sources/base-system/sed/testsuite/local.mk`
- **Purpose:** Automake local test harness configuration for sed testsuite.
- **Important symbols/config:** `T` test list, `TESTS_ENVIRONMENT`, Perl runner setup (`Coreutils`, `CuSkip`, `CuTmpdir`), `check_PROGRAMS`, locale/env exports.
- **Dependencies:** Automake harness, build vars, helper binaries.
- **Integration role:** Central wiring for which tests run and with what environment.
- **Risks:** Misordered env setup can destabilize many tests; conditional test inclusion (`TEST_SYMLINKS`, `HAVE_PERL`) affects coverage.
- **Study notes:** First file to inspect when tests unexpectedly skip or differ in CI.

### FILE: `sources/base-system/sed/testsuite/mac-mf.good`
- **Purpose:** Golden output for Macintosh Makefile rewrite transformation.
- **Important symbols/config:** Contains transformed path separators, macro syntax, and some preserved non-ASCII bytes.
- **Dependencies:** Compared by `mac-mf.sh`.
- **Integration role:** Expected result of running `mac-mf.sed` on `mac-mf.inp`.
- **Risks:** Legacy encoding and platform-specific syntax can be accidentally normalized by editors.
- **Study notes:** Byte- and punctuation-sensitive fixture; avoid auto-formatters.

### FILE: `sources/base-system/sed/testsuite/mac-mf.inp`
- **Purpose:** Input Makefile.in fixture before MPW-targeted rewriting.
- **Important symbols/config:** Autoconf-style vars (`$(...)`, POSIX paths, suffix rules).
- **Dependencies:** Consumed by `mac-mf.sed`.
- **Integration role:** Source specimen for testing massive text-rewrite pipeline.
- **Risks:** Long, legacy file with many edge tokens; small edits ripple widely.
- **Study notes:** Compare diff vs `.good` to understand each rewrite rule intent.

### FILE: `sources/base-system/sed/testsuite/mac-mf.sed`
- **Purpose:** Legacy sed script converting Unix-style Makefile syntax to MPW/Mac-style format.
- **Important symbols/config:** Many global rewrites: dependency chars, variable syntax, path separators, object suffixes, option marker substitutions (includes 8-bit bytes for `\Option-*`).
- **Dependencies:** Assumes specific input conventions from Kerberos Makefile fragments.
- **Integration role:** Historical stress test for large chained substitutions and portability quirks.
- **Risks:** Very brittle; order-dependent substitutions; embedded non-ASCII bytes.
- **Study notes:** Treat as transformation pipeline; analyze rule groups in comments rather than individual regexes first.

### FILE: `sources/base-system/sed/testsuite/mac-mf.sh`
- **Purpose:** Runs `mac-mf.sed` against `mac-mf.inp` and compares with `mac-mf.good`.
- **Important symbols/config:** Uses `remove_cr_inplace` before compare.
- **Dependencies:** external fixtures and script.
- **Integration role:** End-to-end regression for complex legacy rewrite script.
- **Risks:** CRLF normalization and encoding issues can dominate diffs.
- **Study notes:** If failing, diff in binary-safe mode.

### FILE: `sources/base-system/sed/testsuite/madding.good`
- **Purpose:** Golden output for very long-line substitution stress test.
- **Important symbols/config:** Same long paragraph as input but with final textual change (`Vanity, dude.`).
- **Dependencies:** Compared in `madding.sh`.
- **Integration role:** Verifies huge pattern/replace handling without truncation or corruption.
- **Risks:** Single-character fixture differences hidden in very long lines.
- **Study notes:** Use targeted diff/grep around tail phrase.

### FILE: `sources/base-system/sed/testsuite/madding.inp`
- **Purpose:** Long single-paragraph input fixture from *Far From the Madding Crowd* excerpt.
- **Important symbols/config:** Extremely long line stresses internal buffers.
- **Dependencies:** Used by `madding.sed`.
- **Integration role:** Exercises large pattern-space and replacement handling.
- **Risks:** Line length/encoding changes can invalidate stress characteristics.
- **Study notes:** Good corpus for buffer-limit regression checks.

### FILE: `sources/base-system/sed/testsuite/madding.sed`
- **Purpose:** One giant `s///` replacing entire huge paragraph to modified variant.
- **Important symbols/config:** Delimiter `/`; pattern and replacement both massive.
- **Dependencies:** `madding.inp`.
- **Integration role:** Deliberate overfill stress for fixed-buffer vulnerabilities.
- **Risks:** Hard to maintain/read; trivial typo breaks full match.
- **Study notes:** Canonical “very long regex/replacement” torture case.

### FILE: `sources/base-system/sed/testsuite/madding.sh`
- **Purpose:** Wrapper executing `madding.sed` on input and checking expected output.
- **Important symbols/config:** Standard init/compare flow.
- **Dependencies:** `madding.sed`, `.inp`, `.good`.
- **Integration role:** Preserves long-line substitution regression in automated suite.
- **Risks:** Mostly fixture integrity risks.
- **Study notes:** Simple harness; focus debugging on sed script/fixtures.

### FILE: `sources/base-system/sed/testsuite/mb-bad-delim.sh`
- **Purpose:** Tests acceptance/rejection of non-slash delimiters in multibyte locales.
- **Important symbols/config:** Distinguishes valid multibyte delimiter (reject), incomplete multibyte (reject), invalid sequence byte (accept as single-byte); compares C vs UTF-8 behavior.
- **Dependencies:** `require_en_utf8_locale_`, helper binary `get-mb-cur-max`.
- **Integration role:** Guards delimiter parsing in `s`/`y` against multibyte boundary bugs.
- **Risks:** Locale-dependent and partly implementation-specific expectations.
- **Study notes:** Useful for understanding sed policy: delimiter must be single-byte character, but invalid multibyte octet may still count as one byte.

### FILE: `sources/base-system/sed/testsuite/mb-charclass-non-utf8.sh`
- **Purpose:** Tests parsing with stateful non-UTF8 multibyte locale (Shift-JIS), especially bracket bytes inside multibyte chars.
- **Important symbols/config:** Uses bytes where trailing byte equals `[`/`]`; checks `y///` and char-class parsing.
- **Dependencies:** `require_ja_shiftjis_locale_`, locale validation helper.
- **Integration role:** Protects `snarf_char_class` and multibyte handling in non-UTF8 environments.
- **Risks:** Locale availability/quality heavily platform-specific.
- **Study notes:** Critical for bugs where parser confuses multibyte payload with syntax delimiters.

### FILE: `sources/base-system/sed/testsuite/mb-match-slash.sh`
- **Purpose:** Regression for slash parsing after incomplete multibyte byte.
- **Important symbols/config:** Tests in `s`, address regex, and `y`.
- **Dependencies:** UTF-8 locale requirement.
- **Integration role:** Guards `match_slash()` correctness in multibyte compile paths.
- **Risks:** Locale gating.
- **Study notes:** Minimal reproducer set for “unterminated command/regex” false positives.

### FILE: `sources/base-system/sed/testsuite/mb-y-translate.sh`
- **Purpose:** Comprehensive multibyte `y///` translation tests (valid, invalid, incomplete sequences; length mismatch handling).
- **Important symbols/config:** Uses Greek letters encoded via octal bytes; dual-locale checks (`C` vs UTF-8); tests error reporting and translation outputs.
- **Dependencies:** UTF-8 locale and `get-mb-cur-max` helper.
- **Integration role:** Ensures translation-table length accounting and byte handling across locale modes.
- **Risks:** Some behavior intentionally implementation-specific for invalid sequences.
- **Study notes:** Best focused suite for `y` semantics under multibyte conditions.

