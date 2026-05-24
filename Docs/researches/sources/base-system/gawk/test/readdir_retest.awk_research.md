# Research: sources/base-system/gawk/test/readdir_retest.awk

Source group: `group-002184-997ba3070388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/gawk/test/profile5.ok`
- **Purpose:** Golden output for a large `gawk --profile` case; effectively captures a heavily macro/library-driven AWK runtime plus parser/profile formatting behavior.
- **Important symbols/config:** Extensive `_lib_*` dispatch model (`_addlib`, `_lib_CMDLN`, `_lib_APPLY`), object graph helpers (`_t*`), file/registry/shell wrappers (`_file*`, `_rdreg`, `_cmd`), Windows defaults (`CON`, `\r\n`, backslash paths), logging flags (`_ERRLOG_*`), temporary-path lifecycle.
- **Dependencies:** External Windows commands/tools (`dir`, `reg query`, `wmic`, console `MODE`, helper EXEs like `_filever.exe`, `_share.exe`, `_shortcut.exe`), gawk features (arrays-of-arrays, indirect calls `@f`, `PROCINFO`).
- **Integration role:** Stress fixture for profiling pretty-printer + parser + runtime compatibility with complex/legacy AWK code.
- **Risks:** Very platform-specific assumptions; brittle to formatting changes in profile output; warning lines at end indicate regex escape portability issues.
- **Study notes:** Treat as a regression corpus, not maintainable application code; compare semantically only where possible.

### FILE: `sources/base-system/gawk/test/profile6.awk`
- **Purpose:** Test unary minus and expression adjacency in `print`.
- **Important symbols/config:** `print -(-x)`, string concat via `Q`, chained parenthesized negatives.
- **Dependencies:** Core expression parser.
- **Integration role:** Guards precedence/concatenation parsing.
- **Risks:** Sensitive to parser changes around unary/binary `-`.
- **Study notes:** Pairs with `profile6.ok` (profile-format expectation).

### FILE: `sources/base-system/gawk/test/profile6.ok`
- **Purpose:** Expected profiler-formatted BEGIN block for `profile6.awk`.
- **Important symbols/config:** Execution counts (`1`) and normalized spacing.
- **Dependencies:** `--profile` output formatter.
- **Integration role:** Regression target for profile rendering stability.
- **Risks:** Cosmetic formatting differences can fail test.
- **Study notes:** Not runtime output; it is profile text.

### FILE: `sources/base-system/gawk/test/profile7.awk`
- **Purpose:** Arithmetic precedence/associativity checks.
- **Important symbols/config:** `/`, `%`, `*`, `+`, `-`, parentheses, left-associative subtraction.
- **Dependencies:** Numeric evaluator.
- **Integration role:** Parser/evaluator correctness coverage.
- **Risks:** Float/integer semantics differences across builds.
- **Study notes:** Works with profile output, not value assertions directly.

### FILE: `sources/base-system/gawk/test/profile7.ok`
- **Purpose:** Expected profile-form output for `profile7.awk`.
- **Important symbols/config:** Preserved parenthesization and line counters.
- **Dependencies:** Profiler pretty-printer.
- **Integration role:** Ensures canonicalized profile code stays stable.
- **Risks:** Formatting churn.
- **Study notes:** Same pattern as other `profile*.ok`.

### FILE: `sources/base-system/gawk/test/profile8.awk`
- **Purpose:** Minimal control-flow syntax cases.
- **Important symbols/config:** `if/else`, `while`, `do...while`, `for(;;)`.
- **Dependencies:** Statement parser.
- **Integration role:** Ensures empty-block constructs parse.
- **Risks:** Low; mostly grammar regression guard.
- **Study notes:** Tiny but high parser-signal test.

### FILE: `sources/base-system/gawk/test/profile8.ok`
- **Purpose:** Canonical profile pretty-print for control-flow blocks.
- **Important symbols/config:** Expanded braces/newlines.
- **Dependencies:** Profile formatter.
- **Integration role:** Formatting regression sentinel.
- **Risks:** Whitespace-only differences.
- **Study notes:** Confirms normalized block layout.

### FILE: `sources/base-system/gawk/test/profile9.awk`
- **Purpose:** Classic sum script with comments; checks comment/blank-line handling.
- **Important symbols/config:** Pattern-action `{ sum += $1 }`, `END { print sum }`.
- **Dependencies:** Lexer/parser, comment handling.
- **Integration role:** Ensures comments survive profile output in expected placement.
- **Risks:** Comment-preservation format drift.
- **Study notes:** Useful for human-readable profiling output quality.

### FILE: `sources/base-system/gawk/test/profile9.ok`
- **Purpose:** Expected profiled rendering of `profile9.awk`.
- **Important symbols/config:** Blank lines inserted around blocks/comments.
- **Dependencies:** Profiling output generator.
- **Integration role:** Protects comment/block layout behavior.
- **Risks:** Fragile to formatter tweaks.
- **Study notes:** Structural, not semantic-output, verification.

### FILE: `sources/base-system/gawk/test/prt1eval.awk`
- **Purpose:** Verify function call in `print` evaluates once and returns incremented value.
- **Important symbols/config:** `tst()` mutates `sum`; `OFMT="%.0f"`.
- **Dependencies:** Function call evaluation order + numeric formatting.
- **Integration role:** Runtime expression-evaluation regression test.
- **Risks:** Hidden if format defaults change.
- **Study notes:** Minimal side-effect test.

### FILE: `sources/base-system/gawk/test/prt1eval.ok`
- **Purpose:** Expected output for `prt1eval.awk`.
- **Important symbols/config:** Single line `1`.
- **Dependencies:** None beyond script semantics.
- **Integration role:** Golden result.
- **Risks:** None significant.
- **Study notes:** Confirms one evaluation.

### FILE: `sources/base-system/gawk/test/prtoeval.awk`
- **Purpose:** Ensure argument evaluation side-effects in `print` happen before final print line output.
- **Important symbols/config:** Function prints `<in function>` then returns string.
- **Dependencies:** Evaluation order and output buffering.
- **Integration role:** Detects print/eval order regressions.
- **Risks:** If buffering/ordering changes.
- **Study notes:** Good for sequencing semantics.

### FILE: `sources/base-system/gawk/test/prtoeval.ok`
- **Purpose:** Golden output order for `prtoeval.awk`.
- **Important symbols/config:** Two lines, function side-effect first.
- **Dependencies:** Runtime output ordering.
- **Integration role:** Confirms sequencing.
- **Risks:** None.
- **Study notes:** Direct oracle.

### FILE: `sources/base-system/gawk/test/pty1.awk`
- **Purpose:** Repro test for historical PTY + coprocess bug with interactive tty read/write.
- **Important symbols/config:** `PROCINFO[c,"pty"]=1`, `|& getline`, send input via coprocess.
- **Dependencies:** PTY implementation, process/session handling.
- **Integration role:** Regression for deadlock/hang fix (historically mentions `setsid`).
- **Risks:** Environment-dependent (`/dev/tty` availability).
- **Study notes:** Keep isolated from non-interactive CI edge cases.

### FILE: `sources/base-system/gawk/test/pty1.ok`
- **Purpose:** Expected successful PTY interaction transcript.
- **Important symbols/config:** `123` then `x is abc`.
- **Dependencies:** PTY correctness.
- **Integration role:** Pass/fail oracle for bug reproduction.
- **Risks:** Platform variance.
- **Study notes:** Indicates hang resolved.

### FILE: `sources/base-system/gawk/test/pty2.awk`
- **Purpose:** PTY coprocess with `tr` lowercase transform.
- **Important symbols/config:** `PROCINFO[cmd,"pty"]=1`, roundtrip via `|&`.
- **Dependencies:** PTY pipeline behavior.
- **Integration role:** Simpler PTY data-path regression.
- **Risks:** Command availability and locale effects.
- **Study notes:** Often paired with octal-dump expected output.

### FILE: `sources/base-system/gawk/test/pty2.ok`
- **Purpose:** Expected transformed output representation.
- **Important symbols/config:** Octal-dump style `a b c d \n`.
- **Dependencies:** Harness likely post-processes output.
- **Integration role:** Asserts exact byte-level result.
- **Risks:** Toolchain formatting mismatch.
- **Study notes:** Output format implies external inspection step.

### FILE: `sources/base-system/gawk/test/rand-mpfr.ok`
- **Purpose:** Golden random sequence for MPFR-backed mode.
- **Important symbols/config:** Fixed integer list.
- **Dependencies:** RNG + MPFR integration.
- **Integration role:** Determinism check under MPFR path.
- **Risks:** Algorithm/seed changes invalidate fixture.
- **Study notes:** Compare with `rand-mpfr1.ok`.

### FILE: `sources/base-system/gawk/test/rand-mpfr1.ok`
- **Purpose:** Secondary/duplicate oracle for MPFR random determinism.
- **Important symbols/config:** Same sequence as `rand-mpfr.ok`.
- **Dependencies:** Same RNG path.
- **Integration role:** Cross-check consistency in another scenario.
- **Risks:** Duplicate maintenance drift.
- **Study notes:** Signals expected equivalence.

### FILE: `sources/base-system/gawk/test/rand.awk`
- **Purpose:** Seeded RNG reproducibility test (`srand(2)`).
- **Important symbols/config:** Generates 19 values via `int(100*rand())`.
- **Dependencies:** Core RNG behavior.
- **Integration role:** Baseline deterministic RNG regression.
- **Risks:** RNG algorithm updates break expected output.
- **Study notes:** Classic fixed-seed oracle generator.

### FILE: `sources/base-system/gawk/test/rand.ok`
- **Purpose:** Expected seeded random sequence for `rand.awk`.
- **Important symbols/config:** Specific 19-number list.
- **Dependencies:** RNG determinism.
- **Integration role:** Golden output.
- **Risks:** Platform/compiler RNG differences if implementation diverges.
- **Study notes:** Must track intentional RNG changes carefully.

### FILE: `sources/base-system/gawk/test/randtest.ok`
- **Purpose:** Empty expected stdout for `randtest.sh` (success path).
- **Important symbols/config:** No content.
- **Dependencies:** Shell script exit status used for verdict.
- **Integration role:** Confirms “silent pass”.
- **Risks:** Hidden failures if stderr not captured in harness.
- **Study notes:** Primary signal is exit code.

### FILE: `sources/base-system/gawk/test/randtest.sh`
- **Purpose:** Statistical autocorrelation test for `rand()` quality.
- **Important symbols/config:** `NSAMPLES`, `NRUNS`, sigma threshold, lag (`tau`) sweep; fails if correlation exceeds threshold.
- **Dependencies:** `ksh/bash` features (`$RANDOM` optional), `$AWK` executable.
- **Integration role:** Detects subtle RNG correlation bug regressions.
- **Risks:** Statistical flakiness, shell portability, runtime cost.
- **Study notes:** Threshold-based test, not strict deterministic output.

### FILE: `sources/base-system/gawk/test/range1.awk`
- **Purpose:** Range-pattern behavior `/foo/,/bar/`.
- **Important symbols/config:** Range pattern action `{ print }`.
- **Dependencies:** Pattern state machine.
- **Integration role:** Validates inclusive start/end range semantics.
- **Risks:** Edge-case interpretation differences.
- **Study notes:** Tiny but core awk behavior.

### FILE: `sources/base-system/gawk/test/range1.in`
- **Purpose:** Input fixture for range test.
- **Important symbols/config:** `foobar`, `junk`.
- **Dependencies:** Used by `range1.awk`.
- **Integration role:** Triggers start and end on same record.
- **Risks:** None.
- **Study notes:** Verifies single-line inclusion semantics.

### FILE: `sources/base-system/gawk/test/range1.ok`
- **Purpose:** Expected output for `range1.awk`.
- **Important symbols/config:** Only `foobar`.
- **Dependencies:** Range evaluation.
- **Integration role:** Oracle for same-line start/end behavior.
- **Risks:** None.
- **Study notes:** Confirms range closes immediately.

### FILE: `sources/base-system/gawk/test/range2.awk`
- **Purpose:** Regex range-class byte test (`/^[\300-\337]/` against `"a"`).
- **Important symbols/config:** POSIX bracket range with octal escapes.
- **Dependencies:** Regex engine character-class handling.
- **Integration role:** Regression around high-byte range matching.
- **Risks:** Locale/encoding sensitivity.
- **Study notes:** Expected false in this context.

### FILE: `sources/base-system/gawk/test/range2.ok`
- **Purpose:** Expected result for `range2.awk`.
- **Important symbols/config:** `0`.
- **Dependencies:** Regex engine.
- **Integration role:** Oracle for non-match.
- **Risks:** Locale changes.
- **Study notes:** Keep locale controlled in harness.

### FILE: `sources/base-system/gawk/test/re_test.awk`
- **Purpose:** Typed regexp (`@/.../`) comparison/match semantics test.
- **Important symbols/config:** `typeof(...)=="regexp"`, operators `==`, `~`, `<=`, `<` across regexp and string values.
- **Dependencies:** Typed regexp feature and coercion rules.
- **Integration role:** Guards modern regexp-typed value behavior.
- **Risks:** Semantics can be subtle; coercion changes break many lines.
- **Study notes:** Valuable for language-spec conformance.

### FILE: `sources/base-system/gawk/test/re_test.ok`
- **Purpose:** Full expected matrix output for `re_test.awk`.
- **Important symbols/config:** Explicit truth-table style results.
- **Dependencies:** Typed regexp runtime.
- **Integration role:** Precise oracle for comparison semantics.
- **Risks:** Any coercion change causes broad diff.
- **Study notes:** High-signal regression file.

### FILE: `sources/base-system/gawk/test/readall.ok`
- **Purpose:** Expected output after `writeall`/`readall` roundtrip.
- **Important symbols/config:** Scalars, namespace variable (`guide::answer`), nested arrays, type checks.
- **Dependencies:** Extension/runtime support for state serialization.
- **Integration role:** End-to-end persistence correctness.
- **Risks:** Iteration order of arrays can vary; fixture assumes stable behavior here.
- **Study notes:** Validate both values and reconstructed structure.

### FILE: `sources/base-system/gawk/test/readall1.awk`
- **Purpose:** Populate variables/arrays and invoke `writeall(ofile)`.
- **Important symbols/config:** Mixed scalar types, nested arrays, namespace var.
- **Dependencies:** `writeall` availability (likely extension/builtin).
- **Integration role:** Producer half of serialization roundtrip test.
- **Risks:** Missing extension leads hard failure.
- **Study notes:** Sets canonical dataset for subsequent read.

### FILE: `sources/base-system/gawk/test/readall2.awk`
- **Purpose:** Consume `readall(ifile)` and verify restored state via prints.
- **Important symbols/config:** `printarray` recursive helper, `typeof(m)`, iteration over `m`.
- **Dependencies:** `readall` and array-of-arrays support.
- **Integration role:** Consumer/verification half of roundtrip.
- **Risks:** Array iteration nondeterminism could affect output order.
- **Study notes:** Focuses on fidelity, not just presence.

### FILE: `sources/base-system/gawk/test/readbuf.awk`
- **Purpose:** Deliberately malformed AWK source for parser error test.
- **Important symbols/config:** Unterminated action block.
- **Dependencies:** Parser diagnostics.
- **Integration role:** Negative test for syntax error reporting.
- **Risks:** Error text can vary by version.
- **Study notes:** Used with exact error oracle.

### FILE: `sources/base-system/gawk/test/readbuf.ok`
- **Purpose:** Expected parse error output and exit code.
- **Important symbols/config:** Message includes location and “unexpected newline...”; `EXIT CODE: 1`.
- **Dependencies:** Diagnostic formatting.
- **Integration role:** Ensures consistent failure mode.
- **Risks:** Message wording drift across versions/locales.
- **Study notes:** Often requires locale-stable test env.

### FILE: `sources/base-system/gawk/test/readdir.awk`
- **Purpose:** Smoke test loading `readdir` extension.
- **Important symbols/config:** `@load "readdir"` and pass-through action.
- **Dependencies:** Dynamic extension loader.
- **Integration role:** Confirms extension can be loaded in test runtime.
- **Risks:** Build without extensions.
- **Study notes:** Minimal harness companion for readfile tests too.

### FILE: `sources/base-system/gawk/test/readdir0.awk`
- **Purpose:** Normalize and compare filesystem metadata from extension output vs `ls` output.
- **Important symbols/config:** Reads `extout`, `dirlist`, `longlist`; tracks inode/type; handles unknown file-type filesystems.
- **Dependencies:** External `ls` formatting assumptions; text parsing.
- **Integration role:** Cross-validation helper for readdir extension behavior.
- **Risks:** Highly OS/`ls`-format dependent; acknowledged non-general parser.
- **Study notes:** Best viewed as test harness glue, not reusable parser.

### FILE: `sources/base-system/gawk/test/readdir_retest.awk`
- **Purpose:** Validate field reparsing after `$0` reassignment.
- **Important symbols/config:** Captures first record, prints `$1..$4`, resets `$0`, prints again.
- **Dependencies:** Field split/reparse semantics.
- **Integration role:** Regression for `$0`/field synchronization.
- **Risks:** Depends on input shape having enough fields.
- **Study notes:** Good for internals touching record cache.

### FILE: `sources/base-system/gawk/test/readfile2.awk`
- **Purpose:** Test `readfile` mode and BEGINFILE/ENDFILE hooks.
- **Important symbols/config:** `@load "readfile"`, `PROCINFO["readfile"]=1`, custom `basename()`.
- **Dependencies:** `readfile` extension and lifecycle events.
- **Integration role:** Ensures whole-file-as-record behavior works across files.
- **Risks:** Extension not compiled/loaded.
- **Study notes:** Confirms filename-based framing output.

### FILE: `sources/base-system/gawk/test/readfile2.ok`
- **Purpose:** Expected output showing each input file read as a single record.
- **Important symbols/config:** “Start of/End of” markers and full file body in one `<...>` record.
- **Dependencies:** Readfile mode semantics.
- **Integration role:** Golden oracle for file-boundary hooks + single-record read.
- **Risks:** Newline normalization differences.
- **Study notes:** Strong evidence of entire-file record handling.

### FILE: `sources/base-system/gawk/test/rebrackloc.awk`
- **Purpose:** Regex bracket-literal edge cases.
- **Important symbols/config:** Patterns like `/([][])/`, `/[]]/`, `/[\[]/`, `/[[]/`, `/[][]/`, and grouped variants.
- **Dependencies:** Regex parser correctness for literal `[` and `]`.
- **Integration role:** Prevents regressions in bracket-expression parsing.
- **Risks:** Regex-engine portability differences.
- **Study notes:** Compact high-value regex grammar test.

### FILE: `sources/base-system/gawk/test/rebrackloc.in`
- **Purpose:** Input triggering bracket-related regex cases.
- **Important symbols/config:** Lines with `[` and `]`.
- **Dependencies:** Used by `rebrackloc.awk`.
- **Integration role:** Minimal reproducer data.
- **Risks:** None.
- **Study notes:** Designed to disambiguate left/right bracket matching.

### FILE: `sources/base-system/gawk/test/rebrackloc.ok`
- **Purpose:** Expected match trace for each regex clause.
- **Important symbols/config:** `re1..re8` tagged outputs with NR.
- **Dependencies:** Regex engine behavior.
- **Integration role:** Exact oracle for bracket-literal semantics.
- **Risks:** Locale unlikely to matter; parser behavior does.
- **Study notes:** Use to pinpoint which pattern semantics regressed.

### FILE: `sources/base-system/gawk/test/rebt8b1.awk`
- **Purpose:** Historical bug corpus for 8-bit character behavior inside bracketed regex with quantifiers.
- **Important symbols/config:** Embedded bug report text plus test program using `[an�]*n`, `[a�]+n`, etc.
- **Dependencies:** 8-bit regex handling, backtracking correctness.
- **Integration role:** Regression for legacy regex bug with specific high-byte chars.
- **Risks:** Encoding/locale of source file (`iso-8859-1`) can alter behavior.
- **Study notes:** Keep raw bytes intact; avoid editor recoding.

### FILE: `sources/base-system/gawk/test/rebt8b1.ok`
- **Purpose:** Expected corrected outputs for the above bug case.
- **Important symbols/config:** Shows formerly-failing patterns now matching like baseline.
- **Dependencies:** Regex engine fix persistence.
- **Integration role:** Golden proof of bug resolution.
- **Risks:** Encoding mismatch in fixture comparison.
- **Study notes:** Compare bytewise when possible.

### FILE: `sources/base-system/gawk/test/rebt8b2.awk`
- **Purpose:** Exhaustive sweep test across octal `\000`–`\377` for `[anX]*n` behavior.
- **Important symbols/config:** Generates pattern per byte; special-case backslash (`\134`); prints `match/no-match`.
- **Dependencies:** Regex compilation/matching over full byte range.
- **Integration role:** Broad regression net around the same 8-bit bracket bug family.
- **Risks:** Very large output; encoding/locale and regex engine char model sensitivity.
- **Study notes:** Useful for narrowing problematic byte ranges.

### FILE: `sources/base-system/gawk/test/rebt8b2.ok`
- **Purpose:** Golden exhaustive output for `rebt8b2.awk`.
- **Important symbols/config:** Expected replacement string and match status for each byte.
- **Dependencies:** Deterministic regex semantics over 8-bit input.
- **Integration role:** High-granularity oracle for regression detection.
- **Risks:** Large fixture hard to maintain; tiny engine changes create huge diffs.
- **Study notes:** Diff tooling and byte-preserving locale are essential.

