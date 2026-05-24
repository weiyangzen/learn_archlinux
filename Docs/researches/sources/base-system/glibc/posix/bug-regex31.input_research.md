# Research: sources/base-system/glibc/posix/bug-regex31.input

Source group: `group-002545-07ecad2658ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/BOOST.tests`
- **Purpose:** Large regex conformance/stress corpus (adapted from Boost) consumed by `tst-boost`/`runptests`.
- **Important symbols/config:** Directive lines (`- ...`) switch syntax/flags (`REG_EXTENDED`, `REG_BASIC`, `REG_PERL`, `REG_ICASE`, `REG_STARTEND`, `REG_NO_POSIX_TEST`, `match_*` modes); test rows encode pattern, input, and expected capture offsets.
- **Dependencies/integration:** Parsed by glibc regex test drivers; validates behavior across POSIX/BRE/ERE/Perl-like extensions, locale-sensitive classes, anchors, backrefs, repeats.
- **Risks/study notes:** Mixed dialect expectations and commented “known bugs/corner cases” make maintenance fragile; changes in engine semantics can flip many historical expectations.

### `sources/base-system/glibc/posix/Depend`
- **Purpose:** Subdir-level build dependency declaration.
- **Important symbols/config:** Single dependency: `localedata`.
- **Dependencies/integration:** Ensures POSIX tests that require generated locales are sequenced after locale data.
- **Risks/study notes:** Minimal file, but critical for locale-dependent regex/fnmatch tests.

### `sources/base-system/glibc/posix/Makefile`
- **Purpose:** Main build/test orchestration for glibc `posix/` subdir.
- **Important symbols/config:** Declares exported headers, routines, tests, symbol-version compatibility tests, locale prerequisites, generated artifacts, per-file `CFLAGS`, test args/env, mtrace targets, install rules (`getconf`), and generated config headers.
- **Dependencies/integration:** Pulls `../Makeconfig`, `../Rules`, `../gen-locales.mk`; wires `tst-boost` to `BOOST.tests`, `tst-pcre` to `PCRE.tests`, generates `testcases.h`/`ptestcases.h` via sed scripts.
- **Risks/study notes:** Dense conditional logic (`build-shared`, thread library, PERL, run-built-tests) and many special-case targets can regress silently if refactored without matrix testing.

### `sources/base-system/glibc/posix/PCRE.tests`
- **Purpose:** Regex compatibility corpus adapted from PCRE 4.4 tests.
- **Important symbols/config:** Pattern blocks with expected captures and “Failers”; includes case-insensitive variants, backrefs, anchors, quantifiers, bracket class edge cases.
- **Dependencies/integration:** Input for `tst-pcre` harness in `Makefile`.
- **Risks/study notes:** Source corpus predates modern PCRE behavior; expectations are “modified to suit glibc regex”, so semantics are intentionally not 1:1 with upstream PCRE.

### `sources/base-system/glibc/posix/PTESTS`
- **Purpose:** POSIX regex requirements test vectors in delimiter-separated format.
- **Important symbols/config:** `start|end|pattern|string|` records; `#W` comments document known spec/expected-result ambiguities; includes GA* requirement groups.
- **Dependencies/integration:** Transformed into C data by `PTESTS2C.sed` for `runptests`.
- **Risks/study notes:** Contains deliberate spec-interpretation notes and expected-result corrections; easy to misread without accompanying comments.

### `sources/base-system/glibc/posix/PTESTS2C.sed`
- **Purpose:** Converts `PTESTS` text format to C initializers.
- **Important symbols/config:** Drops `##` lines, maps comments/warnings to structured entries, parses `|` fields, escapes backslashes and CRs.
- **Dependencies/integration:** Used by Makefile to generate `ptestcases.h`.
- **Risks/study notes:** Sed parsing is brittle to delimiter/content changes; file explicitly reserves `|` as delimiter.

### `sources/base-system/glibc/posix/TESTS`
- **Purpose:** Compact regex regression list for `runtests`.
- **Important symbols/config:** `expect:pattern:string` lines, including compile-error cases (`2:`), match/non-match, many pathological constructs and locale/class cases.
- **Dependencies/integration:** Converted by `TESTS2C.sed` to `testcases.h`.
- **Risks/study notes:** Includes control-byte and tricky escaping content; format is terse and easy to break with editor normalization.

### `sources/base-system/glibc/posix/TESTS2C.sed`
- **Purpose:** Converts `TESTS` entries into C structs.
- **Important symbols/config:** Escapes backslashes, captures three colon-separated fields.
- **Dependencies/integration:** Generates `testcases.h` for `runtests`.
- **Risks/study notes:** Assumes exactly two field separators; embedded colons rely on escaping discipline upstream.

### `sources/base-system/glibc/posix/Versions`
- **Purpose:** Symbol version script for POSIX-related libc exports.
- **Important symbols/config:** `GLIBC_2.0`..`GLIBC_2.35` plus `GLIBC_PRIVATE`; maps APIs (`exec*`, `regex`, `spawn*`, `glob*`, `wait*`) and internal aliases.
- **Dependencies/integration:** Governs ABI/compat behavior at link/runtime across architectures and historical releases.
- **Risks/study notes:** ABI-sensitive; moving symbols between versions or duplicate-version blocks can break compatibility.

### `sources/base-system/glibc/posix/_Fork.c`
- **Purpose:** Generic fallback `_Fork` implementation.
- **Important symbols/config:** Returns `-1` with `ENOSYS`; `libc_hidden_def`, `stub_warning`.
- **Dependencies/integration:** Used where sysdeps do not provide real `_Fork`.
- **Risks/study notes:** Stub behavior is expected but can surprise consumers if sysdep override is missing.

### `sources/base-system/glibc/posix/_exit.c`
- **Purpose:** Generic fallback `_exit`/`_Exit`.
- **Important symbols/config:** Masks status to 8 bits then calls `abort`; hidden/rtld hidden defs; weak alias `_Exit`; `stub_warning`.
- **Dependencies/integration:** Placeholder for platforms lacking real syscall backend.
- **Risks/study notes:** Not true process-termination semantics; indicates incomplete port if reached.

### `sources/base-system/glibc/posix/alarm.c`
- **Purpose:** Generic `alarm` stub.
- **Important symbols/config:** Sets `ENOSYS`, returns `0`; `libc_hidden_def`, `stub_warning`.
- **Dependencies/integration:** Overridden by sysdeps on supported targets.
- **Risks/study notes:** Callers may mis-handle “no error return channel” semantics when running on stubbed target.

### `sources/base-system/glibc/posix/annexc.c`
- **Purpose:** Header/macro audit tool for POSIX Annex C-like checks.
- **Important symbols/config:** Large per-header required (`*_syms`) and allowed-pattern (`*_maybe`) tables; preprocesses headers with compiler, validates macro namespace; uses temporary `/tmp/annexc.XXXXXX`.
- **Dependencies/integration:** Built/run as `annexc`/`annexc.out` test-special target.
- **Risks/study notes:** Shell-command construction + temporary-file flow + huge allowlists are maintenance-heavy; some lists contain obvious typos/duplicates worth audit.

### `sources/base-system/glibc/posix/bsd-getpgrp.c`
- **Purpose:** BSD-compatible `getpgrp(pid)` wrapper.
- **Important symbols/config:** Calls internal `__getpgid`; avoids `unistd.h` due conflicting POSIX prototype.
- **Dependencies/integration:** Provides legacy symbol interface (`__bsd_getpgrp` in version map).
- **Risks/study notes:** Prototype mismatch hazards are intentionally managed by local extern declarations.

### `sources/base-system/glibc/posix/bug-ga1.c`
- **Purpose:** Regression test for `getaddrinfo` IPv6 literal crash.
- **Important symbols/config:** AF_INET6 hints; only verifies non-crash/non-hang.
- **Dependencies/integration:** Part of POSIX test suite (`bug-ga1`).
- **Risks/study notes:** Does not assert resolver correctness, only safety.

### `sources/base-system/glibc/posix/bug-ga2.c`
- **Purpose:** Leak regression for repeated `getaddrinfo/freeaddrinfo`.
- **Important symbols/config:** 100-loop lookup of `www.gnu.org:http`; `mtrace`; `FAIL_EXIT1`.
- **Dependencies/integration:** Uses support test driver; paired with `bug-ga2-mem.out` mtrace processing.
- **Risks/study notes:** Network-dependent lookup can add environmental flakiness.

### `sources/base-system/glibc/posix/bug-getopt1.c`
- **Purpose:** BZ11039 regression (`getopt` missing-arg + leading `+` mode).
- **Important symbols/config:** Redirects `stderr` to temp file; checks return codes and that no diagnostic is printed.
- **Dependencies/integration:** `test-skeleton` based.
- **Risks/study notes:** Relies on `stderr` truncation/ftell semantics.

### `sources/base-system/glibc/posix/bug-getopt2.c`
- **Purpose:** BZ11039 regression for invalid option diagnostics when optstring starts with `+`.
- **Important symbols/config:** Verifies `?` is returned and diagnostic *is* printed; tests `optind=0` and `optind=1`.
- **Dependencies/integration:** Same temp-file stderr harness pattern.
- **Risks/study notes:** Subtle `optind` initialization behavior is implementation-sensitive.

### `sources/base-system/glibc/posix/bug-getopt3.c`
- **Purpose:** BZ11040 regression for `getopt_long` with `W;` semantics and punctuation args.
- **Important symbols/config:** Uses long options table and expected stderr/no-stderr outcomes per step.
- **Dependencies/integration:** `getopt_long` path coverage in POSIX tests.
- **Risks/study notes:** Encodes nuanced GNU `-W` behavior; easy to regress during parser cleanup.

### `sources/base-system/glibc/posix/bug-getopt4.c`
- **Purpose:** BZ11041 regression (`optional_argument` long option resolution via `-W`).
- **Important symbols/config:** Ensures resolved option `'a'` with `optarg == NULL` and no stderr output.
- **Dependencies/integration:** Two invocation forms (`--a`, `-W a`).
- **Risks/study notes:** Checks both parsing and side effects (`optarg`).

### `sources/base-system/glibc/posix/bug-getopt5.c`
- **Purpose:** BZ11041 ambiguity handling with multiple long options sharing short code.
- **Important symbols/config:** `a1`/`a2` both map to `'a'`; verifies clean resolution using `:W;`.
- **Dependencies/integration:** Continuation of bug-getopt4 scenario with ambiguity.
- **Risks/study notes:** Behavior can differ across getopt implementations; this locks glibc expectation.

### `sources/base-system/glibc/posix/bug-glob2.c`
- **Purpose:** Memory-management and error-path regression for `glob` with alternate dir funcs.
- **Important symbols/config:** In-memory fake filesystem, custom `gl_opendir/readdir/stat/...`, long-name stress, `mtrace`.
- **Dependencies/integration:** Uses `GLOB_ALTDIRFUNC`, checks `GLOB_ABORTED` and `GLOB_NOMATCH`, then `globfree`.
- **Risks/study notes:** Complex mock FS logic and manual dirent sizing are easy to break; valuable for leak/double-free coverage.

### `sources/base-system/glibc/posix/bug-glob3.c`
- **Purpose:** Edge-case behavior for empty pattern in `glob`.
- **Important symbols/config:** Asserts `GLOB_NOMATCH` with no `NOCHECK`, and one empty result with `GLOB_NOCHECK`.
- **Dependencies/integration:** Small sanity test for output counters/pathv.
- **Risks/study notes:** `gl_pathc` initialization assumptions can hide bugs if struct reuse changes.

### `sources/base-system/glibc/posix/bug-regex1.c`
- **Purpose:** Locale-sensitive compile/match sanity with non-ASCII byte in bracket expression.
- **Important symbols/config:** Uses legacy GNU regex API (`re_compile_pattern`, `re_match`), tests `C`, `C.UTF-8`, `de_DE.ISO-8859-1`.
- **Dependencies/integration:** Exercises syntax `RE_SYNTAX_POSIX_EGREP | RE_DEBUG`.
- **Risks/study notes:** Uses byte escapes directly; locale encoding assumptions are central.

### `sources/base-system/glibc/posix/bug-regex10.c`
- **Purpose:** Regression for `re_match` with non-zero start offset.
- **Important symbols/config:** Checks match length and register offsets from start position.
- **Dependencies/integration:** Legacy GNU regex API coverage.
- **Risks/study notes:** Off-by-one bugs in register bookkeeping are primary target.

### `sources/base-system/glibc/posix/bug-regex11.c`
- **Purpose:** Broad positive-match regression set (captures, backrefs, anchors, BRE/ERE nuances).
- **Important symbols/config:** Array-driven `regcomp/regexec` checks with exact `regmatch_t` expectations; includes `REG_NOSUB` cases.
- **Dependencies/integration:** Core regex correctness test with `mtrace`.
- **Risks/study notes:** High semantic surface area; a single engine change can fan out to many failures.

### `sources/base-system/glibc/posix/bug-regex12.c`
- **Purpose:** Negative-match regression set.
- **Important symbols/config:** Ensures certain patterns must not match (including ERE caret anchor treatment).
- **Dependencies/integration:** Complements bug-regex11 by asserting non-matches.
- **Risks/study notes:** Guards against over-permissive parser/executor behavior.

### `sources/base-system/glibc/posix/bug-regex13.c`
- **Purpose:** Syntax-specific behavior tests (escaped list chars, nested duplication, `{0}` semantics).
- **Important symbols/config:** Uses `re_set_syntax` and `re_search` expected start index.
- **Dependencies/integration:** Legacy API syntax matrix.
- **Risks/study notes:** Nested quantifier behavior is subtle and historically bug-prone.

### `sources/base-system/glibc/posix/bug-regex14.c`
- **Purpose:** Repeated `re_comp`/`re_exec` regression (stability/leaks).
- **Important symbols/config:** `_REGEX_RE_COMP` API, looped 100 times, `mtrace`.
- **Dependencies/integration:** Legacy interface compatibility.
- **Risks/study notes:** Ensures old API wrappers remain robust.

### `sources/base-system/glibc/posix/bug-regex15.c`
- **Purpose:** Resource regression in `regcomp` for pathological pattern.
- **Important symbols/config:** Compiles one complex ERE; uses `TEST_DATA_LIMIT`.
- **Dependencies/integration:** `test-skeleton` harness.
- **Risks/study notes:** Designed to catch excessive CPU/memory behavior.

### `sources/base-system/glibc/posix/bug-regex16.c`
- **Purpose:** Validate specific error strings from `re_compile_pattern`.
- **Important symbols/config:** Expects exact messages for invalid collating/equivalence/class names.
- **Dependencies/integration:** Legacy API diagnostics test.
- **Risks/study notes:** Message-string matching can be brittle across localization/message refactors.

### `sources/base-system/glibc/posix/bug-regex17.c`
- **Purpose:** German UTF-8 case/class regression set.
- **Important symbols/config:** `REG_ICASE`, bracket classes, and bug 9697 cases with non-ASCII letters/symbols.
- **Dependencies/integration:** Runs under `de_DE.UTF-8`.
- **Risks/study notes:** Locale tables/casefold updates can shift outcomes.

### `sources/base-system/glibc/posix/bug-regex18.c`
- **Purpose:** Turkish case-folding and multibyte capture regression set.
- **Important symbols/config:** Dotless/dotted I behavior with `REG_ICASE`; extended captures.
- **Dependencies/integration:** Locale `tr_TR.UTF-8`.
- **Risks/study notes:** Turkish I rules are a classic source of i18n regressions.

### `sources/base-system/glibc/posix/bug-regex19.c`
- **Purpose:** Large boundary/word-anchor behavior matrix across locales and multibyte substitutions.
- **Important symbols/config:** Uses GNU regex syntax flags, forward/restart search checks, generated UTF-8 replacements, GCC diagnostic suppressions.
- **Dependencies/integration:** Uses `support` helpers (`xsetlocale`), tests in `de_DE.*` and `C.UTF-8`.
- **Risks/study notes:** Very broad combinatorics; excellent for boundary bugs, but hard to debug when failing.

### `sources/base-system/glibc/posix/bug-regex2.c`
- **Purpose:** Leak/stability regression for repeated `regexec`.
- **Important symbols/config:** Compile once, execute 20 times, `mtrace`, `regfree`.
- **Dependencies/integration:** Basic allocator hygiene test.
- **Risks/study notes:** Small but valuable for lifecycle correctness.

### `sources/base-system/glibc/posix/bug-regex20.c`
- **Purpose:** Tests UTF-8 optimization path selection and correctness (forward/backward, with/without ICASE).
- **Important symbols/config:** Peeks into internal `re_dfa_t.mb_cur_max` via `regex_internal.h`; large matrix of patterns/strings and expected optimization flag.
- **Dependencies/integration:** Internal-structure-dependent test; locale `de_DE.UTF-8`.
- **Risks/study notes:** Tightly coupled to regex internals; refactors can break test even if externally correct.

### `sources/base-system/glibc/posix/bug-regex21.c`
- **Purpose:** Leak regression when `regcomp` repeatedly fails.
- **Important symbols/config:** Compiles intentionally invalid ERE 32 times; expects failure and frees state.
- **Dependencies/integration:** `mtrace`-instrumented negative compile path.
- **Risks/study notes:** Ensures cleanup on parser errors, not just successful compiles.

### `sources/base-system/glibc/posix/bug-regex22.c`
- **Purpose:** Regression for `re.translate` table interaction with `\w/\W` and class parsing.
- **Important symbols/config:** Custom lowercase translation map; verifies search positions and invalid-length compile handling.
- **Dependencies/integration:** Legacy GNU API + locale `de_DE.ISO-8859-1`.
- **Risks/study notes:** Non-default translation path is niche and easy to regress unnoticed.

### `sources/base-system/glibc/posix/bug-regex23.c`
- **Purpose:** Ensure invalid UTF-8 input does not segfault `regexec`.
- **Important symbols/config:** Compile email-like pattern; execute on malformed byte sequence.
- **Dependencies/integration:** Safety test under `de_DE.UTF-8`.
- **Risks/study notes:** Does not assert semantic match result, only robustness.

### `sources/base-system/glibc/posix/bug-regex24.c`
- **Purpose:** Capture-group correctness regression for palindrome-like backref pattern.
- **Important symbols/config:** Checks 10 `regmatch_t` groups against expected substrings; clang warning suppression around pointer arithmetic.
- **Dependencies/integration:** `test-skeleton` with timeout.
- **Risks/study notes:** Very sensitive to submatch bookkeeping changes.

### `sources/base-system/glibc/posix/bug-regex25.c`
- **Purpose:** `re_search` behavior in non-UTF multibyte locale (EUC-JP variant).
- **Important symbols/config:** Locale `ja_JP.eucJP`; tests end-anchor `$` with multibyte strings.
- **Dependencies/integration:** Legacy API path for non-UTF multibyte handling.
- **Risks/study notes:** Locale name/codeset availability can vary per test environment.

### `sources/base-system/glibc/posix/bug-regex26.c`
- **Purpose:** Dotless-i robustness test in UTF-8 with ICASE grep syntax.
- **Important symbols/config:** Compiles `"insert into"` and searches binary-ish buffer containing `U+0131`.
- **Dependencies/integration:** Legacy API stress under `en_US.UTF-8`.
- **Risks/study notes:** Mostly crash/robustness oriented; low semantic assertions.

### `sources/base-system/glibc/posix/bug-regex27.c`
- **Purpose:** Verify `REG_NEWLINE` effect on `.` and negated bracket expressions.
- **Important symbols/config:** Small test table with expected `REG_NOMATCH` vs match.
- **Dependencies/integration:** POSIX `regcomp/regexec` behavior check.
- **Risks/study notes:** Clarifies flag-dependent newline semantics.

### `sources/base-system/glibc/posix/bug-regex28.c`
- **Purpose:** Validate `RE_HAT_LISTS_NOT_NEWLINE` and `RE_DOT_NEWLINE` interaction in GNU syntax API.
- **Important symbols/config:** Syntax variants (`EGREP`, `EGREP_NL`), includes `\S/\W` invariance checks, `support/check` assertions.
- **Dependencies/integration:** Uses `re_compile_pattern`/`re_search` and support driver.
- **Risks/study notes:** Documents historical subtlety where internal rewriting could have changed behavior.

### `sources/base-system/glibc/posix/bug-regex29.c`
- **Purpose:** Error-code regression for malformed counted repeats.
- **Important symbols/config:** Expects `REG_BADBR` and prints diagnostics via `regerror`.
- **Dependencies/integration:** `test-skeleton` harness.
- **Risks/study notes:** Tight check on parser diagnostics category.

### `sources/base-system/glibc/posix/bug-regex3.c`
- **Purpose:** Case-fold compile regression for bracket ranges under `REG_ICASE`.
- **Important symbols/config:** Compiles `[a-bA-B]` with `REG_ICASE`.
- **Dependencies/integration:** Simple parser sanity test.
- **Risks/study notes:** Minimal but useful for range/case parser edge.

### `sources/base-system/glibc/posix/bug-regex30.c`
- **Purpose:** Cyrillic range/case-insensitive matching regression.
- **Important symbols/config:** UTF-8 Russian letters; tests `REG_ICASE` with range endpoints.
- **Dependencies/integration:** Runs in `de_DE.UTF-8` locale to exercise generic Unicode handling.
- **Risks/study notes:** Range semantics in multibyte locales are fragile.

### `sources/base-system/glibc/posix/bug-regex31.c`
- **Purpose:** Compile-failure fuzzer-like harness reading patterns from stdin.
- **Important symbols/config:** Each input line should fail `regcomp(REG_EXTENDED)`; prints unexpected successes.
- **Dependencies/integration:** Coupled with `bug-regex31.input`; `mtrace` enabled.
- **Risks/study notes:** Good parser hardening coverage for malformed patterns.

### `sources/base-system/glibc/posix/bug-regex31.input`
- **Purpose:** Input corpus for `bug-regex31`.
- **Important symbols/config:** Four malformed bracket/paren patterns.
- **Dependencies/integration:** Fed to `bug-regex31` in test runner.
- **Risks/study notes:** Small corpus; easy to extend for new parser crashers.

### `sources/base-system/glibc/posix/bug-regex32.c`
- **Purpose:** BZ12811 regression for incomplete UTF-8 at buffer end.
- **Important symbols/config:** `REG_ICASE` compile of `.*ab`; executes on string ending with incomplete multibyte byte; expects `REG_NOMATCH`.
- **Dependencies/integration:** Locale `de_DE.UTF-8`; `test-skeleton`.
- **Risks/study notes:** Validates graceful failure on truncated codepoint.

### `sources/base-system/glibc/posix/bug-regex33.c`
- **Purpose:** EUC-JP false-positive regression set (including BZ13637 context).
- **Important symbols/config:** Manually allocated fastmap required to trigger past bug; several crafted byte strings with expected match/no-match positions.
- **Dependencies/integration:** Locale `ja_JP.EUC-JP`; legacy `re_search`.
- **Risks/study notes:** Byte-level tests are precise but hard to maintain without encoding annotations.

### `sources/base-system/glibc/posix/bug-regex34.c`
- **Purpose:** UTF-8 buffer-overflow regression for pattern `[^x]x`.
- **Important symbols/config:** Myanmar UTF-8 sample string; runs `re_search`.
- **Dependencies/integration:** Locale `en_US.UTF-8`; safety-only test.
- **Risks/study notes:** No explicit assertion besides non-crash.

### `sources/base-system/glibc/posix/bug-regex35.c`
- **Purpose:** Collating-symbol bracket expression support regression (`[[.ch.]]`).
- **Important symbols/config:** Compiles and executes in `cs_CZ.UTF-8`.
- **Dependencies/integration:** Locale-collation-dependent POSIX feature test.
- **Risks/study notes:** Locale data quality directly affects outcome.

### `sources/base-system/glibc/posix/bug-regex36.c`
- **Purpose:** Ensure no leak on parse error (`regcomp` invalid repetition).
- **Important symbols/config:** `mtrace`; compile malformed BRE-ish expression then `regfree`.
- **Dependencies/integration:** Memory-check companion target in Makefile.
- **Risks/study notes:** Main value is allocator cleanup on failure path.

### `sources/base-system/glibc/posix/bug-regex37.c`
- **Purpose:** BZ21163 regression for invalid ERE backreference diagnosis.
- **Important symbols/config:** Expects `REG_ESUBREG` from `regcomp`.
- **Dependencies/integration:** Uses `support/check` + test driver.
- **Risks/study notes:** Locks exact error class for parser correctness.

### `sources/base-system/glibc/posix/bug-regex38.c`
- **Purpose:** BZ18986 regression for invalid backreference in alternation.
- **Important symbols/config:** Pattern `"0|()0|\\1|0"` must yield `REG_ESUBREG`.
- **Dependencies/integration:** Same support harness pattern as bug-regex37.
- **Risks/study notes:** Prevents silent acceptance of invalid backrefs.

### `sources/base-system/glibc/posix/bug-regex39.c`
- **Purpose:** 2026 regression for sed-related regex bug 68725.
- **Important symbols/config:** Compile `^(.?)(.?).?\\2\\1$`; assert `"ab"` is `REG_NOMATCH`.
- **Dependencies/integration:** Support test driver.
- **Risks/study notes:** Encodes subtle backref/capture ordering correctness.

### `sources/base-system/glibc/posix/bug-regex4.c`
- **Purpose:** `re_search_2` split-buffer regression across locales.
- **Important symbols/config:** Tests searches spanning two buffers and null first buffer.
- **Dependencies/integration:** Legacy API compatibility in `C` and `C.UTF-8`.
- **Risks/study notes:** Split-buffer APIs are less-used and prone to edge bugs.

### `sources/base-system/glibc/posix/bug-regex5.c`
- **Purpose:** Locale collation table introspection sanity (Danish ISO-8859-1).
- **Important symbols/config:** Reads `_NL_COLLATE_*` internals via `nl_langinfo`, expects exactly 6 collating elements.
- **Dependencies/integration:** Depends on internal locale interfaces.
- **Risks/study notes:** Highly data/version-sensitive; asserts specific locale-data shape.

### `sources/base-system/glibc/posix/bug-regex6.c`
- **Purpose:** URL regex capture validation across locales.
- **Important symbols/config:** Fixed expected `regmatch_t` array for complex URI regex.
- **Dependencies/integration:** `regcomp/regexec` in `C`, `C.UTF-8`, `de_DE.UTF-8`.
- **Risks/study notes:** Strong submatch assertions catch engine regressions in grouping/optional segments.

### `sources/base-system/glibc/posix/bug-regex7.c`
- **Purpose:** Regression for register-array allocation/sentinel behavior in `re_search`/`re_match`.
- **Important symbols/config:** Starts with `regs.start/end=NULL`, checks auto-allocation and `-1` sentinel fill.
- **Dependencies/integration:** Legacy API memory contract test.
- **Risks/study notes:** Prevents UAF/uninitialized-read style bugs in submatch arrays.

### `sources/base-system/glibc/posix/bug-regex8.c`
- **Purpose:** Validate `STOP` parameter handling for `re_match_2`/`re_search_2`.
- **Important symbols/config:** Anchors/word-boundaries with truncated stop range; expected -1 or exact match length.
- **Dependencies/integration:** Split-buffer API boundary-condition test.
- **Risks/study notes:** Critical for no-overread semantics in bounded matching.

### `sources/base-system/glibc/posix/bug-regex9.c`
- **Purpose:** Regex memory + empty-alternative capture regression.
- **Important symbols/config:** Pattern with `||`; validates match offsets of empty subgroup over repeated runs.
- **Dependencies/integration:** `mtrace` and repeated `regexec`.
- **Risks/study notes:** Protects against corner-case capture indexing bugs.

### `sources/base-system/glibc/posix/confstr.c`
- **Purpose:** Implementation of `confstr(3)`/`__confstr` for POSIX/GNU configuration strings.
- **Important symbols/config:** Handles `_CS_*` names, environment-width groups via `posix-envs.def` macros, `_CS_GNU_LIBC_VERSION`, `_CS_GNU_LIBPTHREAD_VERSION`, LFS flags, `_CS_PATH`; validates with `EINVAL`.
- **Dependencies/integration:** Uses `__sysconf`, `posix-conf-vars.h`, `version.h`; exported as weak alias `confstr`.
- **Risks/study notes:** Macro-driven logic is dense; compile-time feature macros and runtime `sysconf` interplay is easy to misconfigure.

### `sources/base-system/glibc/posix/cpio.h`
- **Purpose:** POSIX extended cpio format constants.
- **Important symbols/config:** `MAGIC` and `C_*` mode bits/file-type constants.
- **Dependencies/integration:** Public header for tools/libs needing cpio metadata constants.
- **Risks/study notes:** Stable definitions; mostly ABI/API surface, low algorithmic risk.

### `sources/base-system/glibc/posix/environ.c`
- **Purpose:** Defines process environment globals.
- **Important symbols/config:** `__environ`, weak aliases `environ` and `_environ`, plus `__environ_array_list` and `__environ_counter`.
- **Dependencies/integration:** Foundation for exec/setenv and environment mutation internals.
- **Risks/study notes:** Global state; thread-safety and ABI aliasing constraints are significant.

### `sources/base-system/glibc/posix/execl.c`
- **Purpose:** Varargs wrapper for `execve` using current environment.
- **Important symbols/config:** Counts args with `INT_MAX` overflow guard (`E2BIG`), builds VLA `argv`, calls `__execve(path, argv, __environ)`.
- **Dependencies/integration:** Depends on `__environ` and `__execve`; marked hidden def.
- **Risks/study notes:** Deliberately avoids heap allocation for async-signal/vfork safety; VLA size depends on user arg count.

### `sources/base-system/glibc/posix/execle.c`
- **Purpose:** Varargs wrapper for `execve` with explicit `envp`.
- **Important symbols/config:** Same argc counting/overflow checks as `execl`, extracts trailing `envp`.
- **Dependencies/integration:** Calls `__execve`.
- **Risks/study notes:** Same VLA and varargs correctness sensitivity as `execl`.

### `sources/base-system/glibc/posix/execlp.c`
- **Purpose:** Varargs wrapper for PATH-searching `execvpe`.
- **Important symbols/config:** Arg count guard, VLA argv, calls `__execvpe(file, argv, __environ)`.
- **Dependencies/integration:** Integrates with PATH-search logic in `execvpe.c`.
- **Risks/study notes:** Non-async-safe API but still avoids malloc due vfork concerns.

### `sources/base-system/glibc/posix/execv.c`
- **Purpose:** Simple `execv` wrapper.
- **Important symbols/config:** Delegates to `__execve(path, argv, __environ)`.
- **Dependencies/integration:** Thin bridge between POSIX API and internal backend.
- **Risks/study notes:** Behavior fully depends on `__execve` implementation for target.

### `sources/base-system/glibc/posix/execve.c`
- **Purpose:** Generic fallback `__execve`/`execve`.
- **Important symbols/config:** Validates null args (`EINVAL`), otherwise returns `ENOSYS`; `stub_warning`.
- **Dependencies/integration:** Base stub replaced by sysdeps on real platforms.
- **Risks/study notes:** If not overridden, all exec paths fail; important porting indicator.

### `sources/base-system/glibc/posix/execveat.c`
- **Purpose:** Generic fallback for `execveat`.
- **Important symbols/config:** Null checks then `ENOSYS`; weak alias `execveat`, `stub_warning`.
- **Dependencies/integration:** Used by callers needing dirfd-relative exec when no sysdep support.
- **Risks/study notes:** Same stub caveat as `execve`.

### `sources/base-system/glibc/posix/execvp.c`
- **Purpose:** `execvp` PATH-search wrapper.
- **Important symbols/config:** Calls `__execvpe(file, argv, __environ)`.
- **Dependencies/integration:** Public API front for `execvpe` core.
- **Risks/study notes:** Semantics and error mapping inherited from `execvpe` loop.

### `sources/base-system/glibc/posix/execvpe.c`
- **Purpose:** Core PATH-searching exec implementation (`__execvpe`, `__execvpex`).
- **Important symbols/config:** Handles direct-path case, PATH iteration with bounded stack buffer, error filtering (`EACCES`, `ENOENT`, etc.), optional script fallback via `_PATH_BSHELL` on `ENOEXEC`.
- **Dependencies/integration:** Central backend for `execvp`/`execlp`/`execvpe`; calls `__execve`; uses `CS_PATH`, `NAME_MAX`, `PATH_MAX`, `__libc_alloca_cutoff`.
- **Risks/study notes:** Security/compat-critical code path; script fallback and PATH/error semantics are delicate and widely depended on.

### `sources/base-system/glibc/posix/fexecve.c`
- **Purpose:** Generic fallback for fd-based exec.
- **Important symbols/config:** Validates fd/argv/envp then returns `ENOSYS`; `stub_warning`.
- **Dependencies/integration:** Placeholder until sysdep implementation.
- **Risks/study notes:** If active, APIs expecting fd-exec support will fail universally.

### `sources/base-system/glibc/posix/flexmember.h`
- **Purpose:** Utility macros for safe size computation with flexible array members.
- **Important symbols/config:** `FLEXALIGNOF(type)` and `FLEXSIZEOF(type, member, n)` with pre/post-C11 alignment handling.
- **Dependencies/integration:** Header-only helper used by allocation sites to avoid under-allocation/misalignment.
- **Risks/study notes:** Macro arithmetic overflow/alignment assumptions are subtle; central for hardening against heap layout bugs.

