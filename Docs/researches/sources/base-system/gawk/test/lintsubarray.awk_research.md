# Research: sources/base-system/gawk/test/lintsubarray.awk

Source group: `group-002179-83bdf48117a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/gawk/test/lintexp.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintexp.awk)
- Purpose: Verifies `--lint` numeric-type diagnostics for `exp()` across `strnum` vs pure string values.
- Important symbols/configuration: `split("0|0a", f, "|")`, `f[1]` (`"0"`), `f[2]` (`"0a"`), explicit coercions `+0`, and comment markers for expected warning points.
- Dependencies/integration role: Consumed by gawk test harness with stderr compared to `.ok`; exercises internal current-type tracking (`NUMCUR`) behavior.
- Risks/study notes: Test depends on subtle type-state rules; small evaluator changes can shift warning line numbers/messages.

## [sources/base-system/gawk/test/lintexp.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintexp.ok)
- Purpose: Golden expected warnings for `lintexp.awk`.
- Important symbols/configuration: Two warnings at script lines 5 and 8 for non-numeric args to `exp`.
- Dependencies/integration role: Baseline stderr fixture for regression detection.
- Risks/study notes: Message text and line mapping are strict; wording changes can fail tests even if semantics are unchanged.

## [sources/base-system/gawk/test/lintindex.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintindex.awk)
- Purpose: Checks lint warnings when `index()` receives numeric (non-string) arguments.
- Important symbols/configuration: `x=537`, `y=3`, repeated `index(x,y)`, and runtime assertion `if (z != 2) print "oops"`.
- Dependencies/integration role: Validates warning persistence after string coercion path (`STRCUR` comment).
- Risks/study notes: Confirms both diagnostics and runtime correctness (`index("537","3")==2`).

## [sources/base-system/gawk/test/lintindex.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintindex.ok)
- Purpose: Golden warnings for `lintindex.awk`.
- Important symbols/configuration: Four warnings total, two per call (first and second argument).
- Dependencies/integration role: Ensures repeated calls still emit both argument warnings.
- Risks/study notes: Any deduplication optimization in warning logic could break expected output.

## [sources/base-system/gawk/test/lintint.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintint.awk)
- Purpose: Same pattern as `lintexp.awk`, but for `int()` numeric-argument linting.
- Important symbols/configuration: `split("0|0a",...)`, forced coercions with `+0`, and two expected warning locations.
- Dependencies/integration role: Covers another math builtin to ensure consistent lint policy.
- Risks/study notes: Protects against function-specific drift in argument-type checks.

## [sources/base-system/gawk/test/lintint.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintint.ok)
- Purpose: Expected lint stderr for `lintint.awk`.
- Important symbols/configuration: Two non-numeric argument warnings at lines 5 and 8.
- Dependencies/integration role: Regression oracle for `int()` diagnostics.
- Risks/study notes: Sensitive to source line shifts and exact warning phrasing.

## [sources/base-system/gawk/test/lintlength.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintlength.awk)
- Purpose: Validates lint behavior for `length()` called with numeric values.
- Important symbols/configuration: `x=5`, first `length(x)`, then `y=(x "")` to trigger string-current state, then second `length(x)`.
- Dependencies/integration role: Checks warning still appears after expression-level string coercion.
- Risks/study notes: Encodes nuanced type-tag semantics that can regress during refactors.

## [sources/base-system/gawk/test/lintlength.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintlength.ok)
- Purpose: Golden warnings for `lintlength.awk`.
- Important symbols/configuration: Two warnings (`length: received non-string argument`) at lines 3 and 5.
- Dependencies/integration role: Expected stderr fixture.
- Risks/study notes: Tight coupling to message text and line numbers.

## [sources/base-system/gawk/test/lintold.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintold.awk)
- Purpose: Stress test for `--lint-old` compatibility diagnostics against old awk.
- Important symbols/configuration: Uses old-awk-incompatible features (`delete`, `in` outside `for`, `**=`, `^=`, multidim subscripts, multiple `BEGIN/END`, regexp `FS`, `\b\f\r` escapes).
- Dependencies/integration role: Feeds `lintold.ok` with a mix of warnings and normal output (`1`, `done`).
- Risks/study notes: Multi-feature script catches parser + runtime compatibility checks; warning timing across phases matters.

## [sources/base-system/gawk/test/lintold.in](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintold.in)
- Purpose: Input fixture for `lintold.awk`.
- Important symbols/configuration: Empty input.
- Dependencies/integration role: Ensures test focuses on `BEGIN/END` and feature warnings rather than record processing.
- Risks/study notes: Empty fixture is intentional; accidental content would alter output.

## [sources/base-system/gawk/test/lintold.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintold.ok)
- Purpose: Expected mixed stderr/stdout for `lintold.awk`.
- Important symbols/configuration: Many old-awk warnings, then output `1`, late warning about regexp `FS`, then `done`.
- Dependencies/integration role: High-coverage oracle for `--lint-old`.
- Risks/study notes: Order-sensitive; includes runtime output interleaved with diagnostics.

## [sources/base-system/gawk/test/lintplus.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus.awk)
- Purpose: Tests lint warning for `+` applied to two string values.
- Important symbols/configuration: `substr("abc",2,2) + "d"` then `print y`.
- Dependencies/integration role: Verifies arithmetic-operator type warnings and numeric coercion result.
- Risks/study notes: Demonstrates that expression evaluates to numeric `0` despite warning.

## [sources/base-system/gawk/test/lintplus.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus.ok)
- Purpose: Expected output for `lintplus.awk`.
- Important symbols/configuration: One warning plus printed value `0`.
- Dependencies/integration role: Fixture for operator-type linting.
- Risks/study notes: Captures both stderr and stdout behavior.

## [sources/base-system/gawk/test/lintplus2.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus2.awk)
- Purpose: Minimal ternary expression case around `+` to verify no spurious lint output.
- Important symbols/configuration: `1 > 2 ? 1 + 1 : 2` in `BEGIN`, no `print`.
- Dependencies/integration role: Likely parser/lint edge-case guard for unreachable branch handling.
- Risks/study notes: Easy to misread as dead code test; actual harness mode determines observable output.

## [sources/base-system/gawk/test/lintplus2.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus2.ok)
- Purpose: Golden artifact for `lintplus2.awk`.
- Important symbols/configuration: Contains the same source text block as the script.
- Dependencies/integration role: Indicates this test is not a simple runtime stdout comparison (likely pretty-print or similar mode in harness).
- Risks/study notes: Keep harness context in mind before modifying; behavior is mode-dependent.

## [sources/base-system/gawk/test/lintplus3.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus3.awk)
- Purpose: Tests `+` warnings with field values across `strnum` and `string`, while showing `typeof`.
- Important symbols/configuration: Two actions printing sum and `typeof($1/$2)` in different order.
- Dependencies/integration role: Exercises per-record warning emission and gawk extension warning for `typeof`.
- Risks/study notes: Demonstrates first record numeric-like strings avoid warning; second record alphabetic strings trigger warning.

## [sources/base-system/gawk/test/lintplus3.in](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus3.in)
- Purpose: Input to drive both numeric-string and non-numeric-string paths.
- Important symbols/configuration: Two lines: `1 2` and `a b`.
- Dependencies/integration role: Essential for dual-path lint verification.
- Risks/study notes: Any field separator or locale change could alter `typeof` classification.

## [sources/base-system/gawk/test/lintplus3.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintplus3.ok)
- Purpose: Expected warnings and prints for `lintplus3.awk`.
- Important symbols/configuration: Extension warning for `typeof`; arithmetic warning only at `FNR=2`; outputs include `strnum`/`string` types.
- Dependencies/integration role: Oracle for record-specific lint context formatting.
- Risks/study notes: Includes filename/FNR context in warnings, so harness invocation details matter.

## [sources/base-system/gawk/test/lintset.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintset.awk)
- Purpose: Validates runtime assignment to `LINT` from `strnum`-ish value enables linting.
- Important symbols/configuration: `split("0a", f)`, `LINT = f[1]`, then `exp("0")` expected to warn.
- Dependencies/integration role: Covers dynamic lint-control path, not just command-line options.
- Risks/study notes: Relies on truthiness/type conversion of `LINT` assignment value.

## [sources/base-system/gawk/test/lintset.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintset.ok)
- Purpose: Expected warning output for `lintset.awk`.
- Important symbols/configuration: One `exp` non-numeric warning at line 4.
- Dependencies/integration role: Regression check for `LINT` variable semantics.
- Risks/study notes: Sensitive to when lint state becomes active within `BEGIN`.

## [sources/base-system/gawk/test/lintsubarray.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintsubarray.awk)
- Purpose: Tests lint diagnostics for gawk subarrays (true multidimensional arrays) and uninitialized nested access.
- Important symbols/configuration: `a[1][2] = 42`, then `q = a[2][3]`.
- Dependencies/integration role: Extension warning coverage plus uninitialized-element warning formatting.
- Risks/study notes: Behavior differs from flattened `a[i,j]` indexing; test guards gawk-specific array model.

## [sources/base-system/gawk/test/lintsubarray.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintsubarray.ok)
- Purpose: Expected diagnostics for `lintsubarray.awk`.
- Important symbols/configuration: Two extension warnings and one uninitialized reference warning with rendered key path.
- Dependencies/integration role: Oracle for nested-array warning text.
- Risks/study notes: Key rendering format (`a["2"]["3"]`) is part of compatibility surface.

## [sources/base-system/gawk/test/linttypeof.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/linttypeof.awk)
- Purpose: Compares safe optional-arg detection via `typeof` versus `length(optional)==0`.
- Important symbols/configuration: `foo` uses `typeof(optional)=="untyped"`; `bar` uses `length(optional)`; both called with and without third arg.
- Dependencies/integration role: Demonstrates extension warning (`typeof`) and uninitialized-argument warning behavior.
- Risks/study notes: `bar` pattern is intentionally noisy/risky under lint; good study example of optional parameter handling.

## [sources/base-system/gawk/test/linttypeof.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/linttypeof.ok)
- Purpose: Expected outputs/warnings for `linttypeof.awk`.
- Important symbols/configuration: `typeof` extension warning, `foo` outputs, uninitialized argument warning in `bar`, then `length` non-string warning.
- Dependencies/integration role: Captures semantic difference between the two optional-arg idioms.
- Risks/study notes: Mixed warning/output ordering matters.

## [sources/base-system/gawk/test/lintwarn.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintwarn.awk)
- Purpose: Broad lint/error stress script covering many invalid/portable constructs.
- Important symbols/configuration: `BEGINFILE` misuse of `getline`, `nextfile/next` in `BEGIN`, bare `length`, `switch/case/default` duplicates, regex constants in expressions/args, duplicate function params, empty `@include`, ambiguous redirection target, undefined function call.
- Dependencies/integration role: High-density diagnostic coverage for parser + semantic checks + extension notices.
- Risks/study notes: Intentionally triggers fatal/nonfatal mix; comment notes `delete(a)` extension policy change (10/2025), so version drift is expected risk.

## [sources/base-system/gawk/test/lintwarn.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/lintwarn.ok)
- Purpose: Canonical expected diagnostics and exit code for `lintwarn.awk`.
- Important symbols/configuration: Extensive warnings/errors list plus `EXIT CODE: 1`; includes global warnings for undefined/unused functions.
- Dependencies/integration role: Regression baseline for diagnostic completeness, severity, and ordering.
- Risks/study notes: Very brittle to wording/order changes; useful as canary after parser/lint subsystem edits.

## [sources/base-system/gawk/test/litoct.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/litoct.awk)
- Purpose: Checks regexp octal escape interpretation (`\52`).
- Important symbols/configuration: Pattern `/a\52b/` against each record.
- Dependencies/integration role: Verifies lexer/regexp engine escape semantics.
- Risks/study notes: Distinguishes literal `*` handling from repetition operator context.

## [sources/base-system/gawk/test/litoct.in](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/litoct.in)
- Purpose: Input fixture for octal-regexp test.
- Important symbols/configuration: Single line `ab`.
- Dependencies/integration role: Chosen to show non-match when pattern effectively expects `a*b`.
- Risks/study notes: Minimal fixture; any added lines may obscure intent.

## [sources/base-system/gawk/test/litoct.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/litoct.ok)
- Purpose: Expected output for `litoct.awk`.
- Important symbols/configuration: `no match`.
- Dependencies/integration role: Stdout oracle.
- Risks/study notes: Confirms octal escape is not treated as plain text sequence.

## [sources/base-system/gawk/test/localenl.ok](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/localenl.ok)
- Purpose: Expected pass messages for locale-dependent newline/regexp test script.
- Important symbols/configuration: `LC_ALL=C`, `POSIX`, `en_US.ISO-8859-1`, `en_US.UTF-8`.
- Dependencies/integration role: Baseline for `localenl.sh`.
- Risks/study notes: Locale availability varies by system; harness may skip/fail outside prepared environments.

## [sources/base-system/gawk/test/localenl.sh](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/localenl.sh)
- Purpose: Reproduces and guards a historical UTF-8 locale regexp bug around `\n` inside negated character classes.
- Important symbols/configuration: Iterates locales via `LC_ALL`; uses `gawk --posix` with `RS="\0"` and multiple `match()` checks; exits nonzero on any miss.
- Dependencies/integration role: Shell-driven integration test across locale + regex engine behavior.
- Risks/study notes: Depends on locale installation and shell environment; good reference for cross-locale regex validation strategy.

## [sources/base-system/gawk/test/longsub.awk](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/longsub.awk)
- Purpose: Tests `sub()` behavior with greedy anchored regexp on very long input.
- Important symbols/configuration: `sub("^.*AA", "BB"); print`.
- Dependencies/integration role: Likely stress/robustness coverage for long-line substitution paths.
- Risks/study notes: Potential hotspot for regex/backtracking/performance regressions.

## [sources/base-system/gawk/test/longsub.in](/home/sansha/Github/learn_archlinux/sources/base-system/gawk/test/longsub.in)
- Purpose: Long single-record stress input for `longsub.awk`.
- Important symbols/configuration: Starts with many `A` characters followed by an extremely long run of `0`s.
- Dependencies/integration role: Drives edge-case memory/regex/substitution execution on oversized lines.
- Risks/study notes: Large fixture can expose buffer limits, O(n^2) behavior, or truncation bugs.

