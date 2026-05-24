# Research: sources/base-system/gawk/test/split_after_fpat.awk

Source group: `group-002185-27ea01481e89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/gawk/test/rebuf.awk`
- Purpose & integration: Regression for record-splitting with regex `RS="ti1\n(dwv,)?"`; verifies carry-forward behavior of last numeric value when records are empty.
- Key symbols/deps/risks/study notes: Uses `s` as sticky last value and `i` as counter; relies on `$1` after regex-RS tokenization. Historical bug context suggests buffer/RS edge behavior risk on large inputs.

### FILE: `sources/base-system/gawk/test/rebuf.in`
- Purpose & integration: Large fixture stream of `ti1` separators and optional `dwv,<num>` payload lines to trigger the historical rebuffering issue.
- Key data/risks/study notes: Contains long sequences of consecutive separators (empty logical records), critical for testing state retention and parser stability on big inputs.

### FILE: `sources/base-system/gawk/test/rebuf.ok`
- Purpose & integration: Expected output for `rebuf.awk`; confirms monotonic counter and correct sticky numeric propagation.
- Key data/risks/study notes: Guards against bug where `$1` sometimes became `dwv,<num>` text instead of numeric field.

### FILE: `sources/base-system/gawk/test/rebuild.awk`
- Purpose & integration: Tests field rebuild semantics after assigning `$1`.
- Key symbols/deps/risks/study notes: `$1="test"` must rebuild `$0`; `typeof($2)` must remain `strnum` for numeric-looking field text.

### FILE: `sources/base-system/gawk/test/rebuild.in`
- Purpose & integration: Minimal two-field input (`a 6.3`) for rebuild/type test.
- Key data/risks/study notes: Numeric text in second field is essential to type-tag expectation.

### FILE: `sources/base-system/gawk/test/rebuild.ok`
- Purpose & integration: Expected rebuilt record plus type output.
- Key data/risks/study notes: Confirms no accidental demotion/promotion of `$2` type during `$1` assignment.

### FILE: `sources/base-system/gawk/test/redfilnm.awk`
- Purpose & integration: Regression for `getline < file` in `END` block with repeated `close()`/reopen cycles.
- Key symbols/deps/risks/study notes: Depends on command-line `srcdir`; file path built as `srcdir "/redfilnm.in"`. Risk area is stale file state across END-phase loops.

### FILE: `sources/base-system/gawk/test/redfilnm.in`
- Purpose & integration: Single-line fixture repeatedly reopened by script.
- Key data/risks/study notes: Simplicity isolates file-descriptor lifecycle behavior.

### FILE: `sources/base-system/gawk/test/redfilnm.ok`
- Purpose & integration: Expected 9 repeated lines from 9 open/read/close cycles.
- Key data/risks/study notes: Any shortfall indicates failed close/reopen semantics.

### FILE: `sources/base-system/gawk/test/regeq.awk`
- Purpose & integration: Parser regression ensuring regex literals starting with `=` work inside `match()`.
- Key symbols/deps/risks/study notes: Expression `match($0, /=a/)`; historical parse ambiguity risk with assignment tokenization.

### FILE: `sources/base-system/gawk/test/regeq.in`
- Purpose & integration: One non-match and one match line for `/=a/`.
- Key data/risks/study notes: Position sensitivity validates return index semantics.

### FILE: `sources/base-system/gawk/test/regeq.ok`
- Purpose & integration: Expected `match()` indices `0` and `7`.
- Key data/risks/study notes: Confirms both parser acceptance and runtime match positioning.

### FILE: `sources/base-system/gawk/test/regex3minus.awk`
- Purpose & integration: Validates regex compiler rejection of malformed bracket range with triple `-`.
- Key symbols/deps/risks/study notes: Pattern `/[qrs---tuv]/` should fail at compile time.

### FILE: `sources/base-system/gawk/test/regex3minus.ok`
- Purpose & integration: Expected fatal compile error and exit code.
- Key data/risks/study notes: Locks diagnostics for invalid range endpoint handling.

### FILE: `sources/base-system/gawk/test/regexpbad.awk`
- Purpose & integration: Regression for bad bracket expression diagnostics.
- Key symbols/deps/risks/study notes: Uses `/^[^[]\x5b/`; tests parser/regex engine interaction around `[` and escape handling.

### FILE: `sources/base-system/gawk/test/regexpbad.ok`
- Purpose & integration: Expected “unbalanced [” error.
- Key data/risks/study notes: Ensures robust error reporting instead of crash/misparse.

### FILE: `sources/base-system/gawk/test/regexpbrack.awk`
- Purpose & integration: Pattern-only script checking acceptance of tricky leading `]` and punctuation in bracket expressions.
- Key symbols/deps/risks/study notes: Two regex rules, no actions; compile/scan stability test.

### FILE: `sources/base-system/gawk/test/regexpbrack.in`
- Purpose & integration: Empty input for compile-only/acceptance behavior.
- Key data/risks/study notes: No runtime dependence; focuses on parse validity.

### FILE: `sources/base-system/gawk/test/regexpbrack.ok`
- Purpose & integration: Empty expected output.
- Key data/risks/study notes: Any stderr/runtime output indicates regression.

### FILE: `sources/base-system/gawk/test/regexpbrack2.awk`
- Purpose & integration: Tests `gsub` with complex character classes containing `]`, `[` and `^` placement.
- Key symbols/deps/risks/study notes: Two class variants on separate records; escape correctness is the risk focus.

### FILE: `sources/base-system/gawk/test/regexpbrack2.in`
- Purpose & integration: Inputs containing escaped punctuation tokens for substitution.
- Key data/risks/study notes: Same base text on both lines isolates class-definition difference.

### FILE: `sources/base-system/gawk/test/regexpbrack2.ok`
- Purpose & integration: Expected all marked tokens removed to spaces.
- Key data/risks/study notes: Confirms both class variants behave equivalently in this case.

### FILE: `sources/base-system/gawk/test/regexpbrack3.awk`
- Purpose & integration: Validates negated class behavior at end-of-string check.
- Key symbols/deps/risks/study notes: `"12.4alpha9" ~ /^.*[^0-9]/` should match because trailing char before end is non-digit.

### FILE: `sources/base-system/gawk/test/regexpbrack3.ok`
- Purpose & integration: Expected `match`.
- Key data/risks/study notes: Guards negated class correctness.

### FILE: `sources/base-system/gawk/test/regexprange.awk`
- Purpose & integration: Confirms character-class range `[a-dx-z]` over uppercase/lowercase alphabet.
- Key symbols/deps/risks/study notes: Iterative `split` arrays and match checks; locale/case behavior is implicit dependency.

### FILE: `sources/base-system/gawk/test/regexprange.ok`
- Purpose & integration: Expected only `a-d` and `x-z` lowercase true.
- Key data/risks/study notes: Locks ASCII-range semantics and case sensitivity.

### FILE: `sources/base-system/gawk/test/regexpuparrow.awk`
- Purpose & integration: Tests regex `RS` handling for `.^` and `RT` behavior.
- Key symbols/deps/risks/study notes: `RS=".^"` then `gsub(/.^/,...)`; edge case is `^` interpretation in regex RS context.

### FILE: `sources/base-system/gawk/test/regexpuparrow.in`
- Purpose & integration: Two-line text with literal `.^` sequence.
- Key data/risks/study notes: Exercises potential overlap between literal dot/caret and anchors.

### FILE: `sources/base-system/gawk/test/regexpuparrow.ok`
- Purpose & integration: Expected single record output and empty `RT`.
- Key data/risks/study notes: Verifies RS did not split unexpectedly.

### FILE: `sources/base-system/gawk/test/regexsub.awk`
- Purpose & integration: Type-stability regression for `gsub`/`gensub` on strong regex (`@/.../`) and numeric values.
- Key symbols/deps/risks/study notes: Uses `typeof`, mutable regex vars, numeric/string conversion checks. Critical risk: unintended type mutation or aliasing side effects.

### FILE: `sources/base-system/gawk/test/regexsub.ok`
- Purpose & integration: Canonical output proving which operations mutate value/type.
- Key data/risks/study notes: Important assertions: regex stays `regexp` under `gsub`; numeric target can become string after substitution; `gensub` always returns string.

### FILE: `sources/base-system/gawk/test/reginttrad.awk`
- Purpose & integration: Traditional interval quantifier check `/b{2,}/`.
- Key symbols/deps/risks/study notes: Two sample strings, only one should match; validates quantifier parsing/runtime.

### FILE: `sources/base-system/gawk/test/reginttrad.ok`
- Purpose & integration: Expected single match line.
- Key data/risks/study notes: Confirms interval operator is active and precise.

### FILE: `sources/base-system/gawk/test/regnul1.awk`
- Purpose & integration: Regression for NUL (`\0`) matching consistency across APIs/operators.
- Key symbols/deps/risks/study notes: Helper functions compare `match/split/patsplit/gsub/sub/gensub`, `~`, and `switch case`. Prior bug had mismatch for `~`/`switch`.

### FILE: `sources/base-system/gawk/test/regnul1.ok`
- Purpose & integration: Expected all checks pass (`+`).
- Key data/risks/study notes: Ensures uniform regexp engine path for NUL handling.

### FILE: `sources/base-system/gawk/test/regnul2.awk`
- Purpose & integration: Extended NUL/dynamic-regex coverage with control test cases.
- Key symbols/deps/risks/study notes: `_chmd(t,r)` tests same function matrix with dynamic pattern string, including `^\0$`.

### FILE: `sources/base-system/gawk/test/regnul2.ok`
- Purpose & integration: Expected pass/fail/pass blocks for three test cases.
- Key data/risks/study notes: Final block validates dynamic regex NUL now matches with `~` too.

### FILE: `sources/base-system/gawk/test/regrange.awk`
- Purpose & integration: Regression for edge bracket/range syntax combinations including collating symbols.
- Key symbols/deps/risks/study notes: Pattern strings evaluated dynamically (`char[i] ~ pat[i]`); protects regex parser corner cases.

### FILE: `sources/base-system/gawk/test/regrange.ok`
- Purpose & integration: Expected all six test matches true.
- Key data/risks/study notes: Confirms accepted interpretation of unusual ranges.

### FILE: `sources/base-system/gawk/test/regtest.sh`
- Purpose & integration: Legacy shell harness for `reg/*.awk` family.
- Key symbols/deps/risks/study notes: Uses `$AWK` default `../gawk`, compares `.out` to `.good`. Fragile if directory layout differs.

### FILE: `sources/base-system/gawk/test/regx8bit.awk`
- Purpose & integration: 8-bit/locale-sensitive regex checks for accented characters and word-boundary `\y`.
- Key symbols/deps/risks/study notes: Many assertions commented out; active subset tests matching and display of non-ASCII chars. Locale dependency is major risk.

### FILE: `sources/base-system/gawk/test/regx8bit.ok`
- Purpose & integration: Expected successful matches for active checks.
- Key data/risks/study notes: Encoded output can vary across locales/terminals; fixture locks expected baseline.

### FILE: `sources/base-system/gawk/test/reindops.awk`
- Purpose & integration: Checks regex interpretation of leading `+` in bracketed range context vs POSIX behavior.
- Key symbols/deps/risks/study notes: Uses `$1 !~ /^+[2-9]/` as behavior probe.

### FILE: `sources/base-system/gawk/test/reindops.in`
- Purpose & integration: Input begins with `+44` to trigger probe.
- Key data/risks/study notes: Designed to distinguish GNU regex legacy from POSIX-conformant parsing.

### FILE: `sources/base-system/gawk/test/reindops.ok`
- Purpose & integration: Expected POSIX-path message.
- Key data/risks/study notes: Detects regression to older interpretation.

### FILE: `sources/base-system/gawk/test/reint.awk`
- Purpose & integration: Basic interval quantifier match position test.
- Key symbols/deps/risks/study notes: `match($0, /a{3}/)` should locate first `aaa`.

### FILE: `sources/base-system/gawk/test/reint.in`
- Purpose & integration: Contains `aaa` in sentence for index check.
- Key data/risks/study notes: Position is deterministic.

### FILE: `sources/base-system/gawk/test/reint.ok`
- Purpose & integration: Expected index `13`.
- Key data/risks/study notes: Verifies 1-based index semantics intact.

### FILE: `sources/base-system/gawk/test/reint2.awk`
- Purpose & integration: Tests grouped interval expression in a rule context.
- Key symbols/deps/risks/study notes: Pattern `/^([[:digit:]]+[[:space:]]+){2}/` should match lines with at least two number+space groups.

### FILE: `sources/base-system/gawk/test/reint2.in`
- Purpose & integration: `1 2 3` satisfies the anchored grouped repetition.
- Key data/risks/study notes: Input chosen to prove acceptance, not failure path.

### FILE: `sources/base-system/gawk/test/reint2.ok`
- Purpose & integration: Expected line echoed by default print-on-match.
- Key data/risks/study notes: Confirms parser and matcher both accept interval-in-group.

### FILE: `sources/base-system/gawk/test/reparse.awk`
- Purpose & integration: Ensures field recomputation after `gsub` and explicit `$0=$0`.
- Key symbols/deps/risks/study notes: Prints `$1`, full `$0`, and first 3 fields to verify parse state transition.

### FILE: `sources/base-system/gawk/test/reparse.in`
- Purpose & integration: Contains `x` separators to be replaced with spaces.
- Key data/risks/study notes: Validates interaction between text mutation and field splitting.

### FILE: `sources/base-system/gawk/test/reparse.ok`
- Purpose & integration: Expected sequence proving successful reparsing.
- Key data/risks/study notes: Guards stale-field bugs after record rewrite.

### FILE: `sources/base-system/gawk/test/resplit.awk`
- Purpose & integration: Tests changing `FS` mid-stream and forcing resplit with `$0=$0`.
- Key symbols/deps/risks/study notes: Switches FS to `:` then prints `$2`.

### FILE: `sources/base-system/gawk/test/resplit.in`
- Purpose & integration: Mixed colon/space input to verify first record split only by new FS.
- Key data/risks/study notes: Expected `$2` = `b`.

### FILE: `sources/base-system/gawk/test/resplit.ok`
- Purpose & integration: Expected single token `b`.
- Key data/risks/study notes: Confirms resplitting uses updated FS.

### FILE: `sources/base-system/gawk/test/revout.awk`
- Purpose & integration: Extension test for `revoutput` output filter on `/dev/stdout`.
- Key symbols/deps/risks/study notes: `@load "revoutput"` and `REVOUT=1`; dependency on extension loader.

### FILE: `sources/base-system/gawk/test/revout.ok`
- Purpose & integration: Expected reversed output string.
- Key data/risks/study notes: Validates extension hook on standard output path.

### FILE: `sources/base-system/gawk/test/revtwoway.awk`
- Purpose & integration: Two-way coprocess extension test (`revtwoway`) via `|&`.
- Key symbols/deps/risks/study notes: Sends line to `/magic/mirror`, reads reply with `getline`, prints `RT`; depends on extension-provided pseudo-command.

### FILE: `sources/base-system/gawk/test/revtwoway.ok`
- Purpose & integration: Expected mirrored line and newline RT formatting.
- Key data/risks/study notes: Confirms duplex pipe semantics and RT capture.

### FILE: `sources/base-system/gawk/test/rri1.awk`
- Purpose & integration: Regex range behavior with non-ASCII input line.
- Key symbols/deps/risks/study notes: Pattern `/[d-f]/` should not match given fixture.

### FILE: `sources/base-system/gawk/test/rri1.in`
- Purpose & integration: Text lacking `d/e/f` but containing high-bit character.
- Key data/risks/study notes: Ensures no false positives from locale/encoding interactions.

### FILE: `sources/base-system/gawk/test/rri1.ok`
- Purpose & integration: Expected no output.
- Key data/risks/study notes: Silence is assertion.

### FILE: `sources/base-system/gawk/test/rs.awk`
- Purpose & integration: Paragraph mode (`RS=""`) baseline.
- Key symbols/deps/risks/study notes: Prints first two fields per paragraph record.

### FILE: `sources/base-system/gawk/test/rs.in`
- Purpose & integration: Multi-paragraph whitespace-separated fixture.
- Key data/risks/study notes: Includes varying blank-line counts.

### FILE: `sources/base-system/gawk/test/rs.ok`
- Purpose & integration: Expected first two fields from each paragraph.
- Key data/risks/study notes: Confirms paragraph parsing and trailing-field handling.

### FILE: `sources/base-system/gawk/test/rscompat.awk`
- Purpose & integration: RS compatibility test with plain string `RS="bar"`.
- Key symbols/deps/risks/study notes: Verifies split points and resulting fields without regex semantics.

### FILE: `sources/base-system/gawk/test/rscompat.in`
- Purpose & integration: Two lines containing `bar` delimiters.
- Key data/risks/study notes: Designed to expose partial-token leftovers.

### FILE: `sources/base-system/gawk/test/rscompat.ok`
- Purpose & integration: Expected fragmented outputs around `bar`.
- Key data/risks/study notes: Locks historical RS string behavior.

### FILE: `sources/base-system/gawk/test/rsgetline.awk`
- Purpose & integration: Regression for interaction of regex `RS` and explicit `getline`.
- Key symbols/deps/risks/study notes: Prints `$0`/`RT`, then `a=getline`, then new `$0`/`RT`; verifies state advances correctly.

### FILE: `sources/base-system/gawk/test/rsgetline.in`
- Purpose & integration: `1,2,` stream for comma-regex RS.
- Key data/risks/study notes: Trailing separator is important edge case.

### FILE: `sources/base-system/gawk/test/rsgetline.ok`
- Purpose & integration: Expected first record then successful `getline` to second record.
- Key data/risks/study notes: Confirms no premature EOF (`a` should be `1`).

### FILE: `sources/base-system/gawk/test/rsglstdin.ok`
- Purpose & integration: Alternate expected output for same RS/getline scenario (stdin variant).
- Key data/risks/study notes: Mirrors `rsgetline.ok` for another harness path.

### FILE: `sources/base-system/gawk/test/rsnul1nl.awk`
- Purpose & integration: Paragraph mode print-through for single paragraph.
- Key symbols/deps/risks/study notes: `RS=""`; verifies newline preservation in output record.

### FILE: `sources/base-system/gawk/test/rsnul1nl.in`
- Purpose & integration: Leading blank line then text paragraph.
- Key data/risks/study notes: Checks initial blank handling.

### FILE: `sources/base-system/gawk/test/rsnul1nl.ok`
- Purpose & integration: Expected paragraph content only.
- Key data/risks/study notes: Ensures no synthetic extra lines.

### FILE: `sources/base-system/gawk/test/rsnulbig.ok`
- Purpose & integration: Expected numeric result for large paragraph/RS stress test (script not shown here).
- Key data/risks/study notes: Indicates large-buffer boundary condition coverage.

### FILE: `sources/base-system/gawk/test/rsnulbig2.ok`
- Purpose & integration: Expected numeric result for second large-RS scenario.
- Key data/risks/study notes: Likely companion boundary assertion.

### FILE: `sources/base-system/gawk/test/rsnullre.awk`
- Purpose & integration: Tests null-matching regex RS `RS="()"`.
- Key symbols/deps/risks/study notes: Prints both `$0` and `RT` to inspect split behavior when RS can match empty string.

### FILE: `sources/base-system/gawk/test/rsnullre.in`
- Purpose & integration: Simple `foo` input.
- Key data/risks/study notes: Minimal fixture isolates RS-null semantics.

### FILE: `sources/base-system/gawk/test/rsnullre.ok`
- Purpose & integration: Expected full content in one record and empty RT.
- Key data/risks/study notes: Prevents pathological infinite-split behavior.

### FILE: `sources/base-system/gawk/test/rsnulw.awk`
- Purpose & integration: Paragraph mode with field introspection (`NF`, `$i`, `RT`).
- Key symbols/deps/risks/study notes: Validates whitespace trimming/splitting under `RS=""`.

### FILE: `sources/base-system/gawk/test/rsnulw.in`
- Purpose & integration: One paragraph with leading/trailing spaces.
- Key data/risks/study notes: Exercises field normalization rules.

### FILE: `sources/base-system/gawk/test/rsnulw.ok`
- Purpose & integration: Expected `NF=3` and fields `a b c`.
- Key data/risks/study notes: Confirms outer spaces excluded from fields.

### FILE: `sources/base-system/gawk/test/rsstart1.awk`
- Purpose & integration: Regression for `^` anchor behavior in regex RS (`RS="^A"`).
- Key symbols/deps/risks/study notes: Prints `NR` only; historical issue matched internal buffer starts, not file start semantics.

### FILE: `sources/base-system/gawk/test/rsstart1.in`
- Purpose & integration: Very long repeated `Axxxxxx` dataset for buffer-boundary exposure.
- Key data/risks/study notes: Size is intentional to exercise rebuffering.

### FILE: `sources/base-system/gawk/test/rsstart1.ok`
- Purpose & integration: Expected `NR=2`.
- Key data/risks/study notes: Captures current defined behavior for this anchor-in-RS case.

### FILE: `sources/base-system/gawk/test/rsstart2.awk`
- Purpose & integration: Companion test with `RS="^Ax*\n"`.
- Key symbols/deps/risks/study notes: Also prints `NR`; contrasts with `rsstart1` anchor granularity.

### FILE: `sources/base-system/gawk/test/rsstart2.in`
- Purpose & integration: Same long repeated data pattern.
- Key data/risks/study notes: Reuses stress corpus for consistency.

### FILE: `sources/base-system/gawk/test/rsstart2.ok`
- Purpose & integration: Expected `NR=2`.
- Key data/risks/study notes: Tracks accepted behavior for anchored consuming RS.

### FILE: `sources/base-system/gawk/test/rsstart3.ok`
- Purpose & integration: Expected output for third RS-start variant (script not shown here).
- Key data/risks/study notes: `2` indicates same behavior class as `rsstart1/2`.

### FILE: `sources/base-system/gawk/test/rstest1.awk`
- Purpose & integration: Split behavior in paragraph mode with custom FS `:`.
- Key symbols/deps/risks/study notes: `split("a:b\nc:d",a)` result count and token length verify newline participation.

### FILE: `sources/base-system/gawk/test/rstest1.ok`
- Purpose & integration: Expected `3` fields and length `3` for second token.
- Key data/risks/study notes: Encodes RS/FS interaction semantics.

### FILE: `sources/base-system/gawk/test/rstest2.awk`
- Purpose & integration: Escape-character FS test in paragraph mode.
- Key symbols/deps/risks/study notes: `FS="\\"`, `$0="a\\b"`, print `$1`; checks literal backslash separator parsing.

### FILE: `sources/base-system/gawk/test/rstest2.ok`
- Purpose & integration: Expected `a`.
- Key data/risks/study notes: Guards escape handling in field splitting.

### FILE: `sources/base-system/gawk/test/rstest3.awk`
- Purpose & integration: Regression for prior internal error when `RS=""` and pipe `getline`.
- Key symbols/deps/risks/study notes: Executes command pipeline read in `BEGIN`; no output expected.

### FILE: `sources/base-system/gawk/test/rstest3.ok`
- Purpose & integration: Empty expected output (success is non-crash).
- Key data/risks/study notes: Stability/crash-prevention test.

### FILE: `sources/base-system/gawk/test/rstest4.awk`
- Purpose & integration: Regression for uninitialized variable corruption after mixed pipe reads and `RS=""`.
- Key symbols/deps/risks/study notes: Reads from `echo`, prints `y` and uninitialized `x`.

### FILE: `sources/base-system/gawk/test/rstest4.ok`
- Purpose & integration: Expected `y=<a>` and `x=<>`.
- Key data/risks/study notes: Ensures no stray binary bytes leak into uninitialized vars.

### FILE: `sources/base-system/gawk/test/rstest5.awk`
- Purpose & integration: Follow-up regression for repeated paragraph-mode pipe `getline`.
- Key symbols/deps/risks/study notes: Multiple command reads then prints uninitialized `x`; checks state isolation between reads.

### FILE: `sources/base-system/gawk/test/rstest5.ok`
- Purpose & integration: Expected `foo`, `baz`, `bar`, and empty `x`.
- Key data/risks/study notes: Confirms no memory contamination across sequential pipes.

### FILE: `sources/base-system/gawk/test/rstest6.awk`
- Purpose & integration: RS-not-found behavior with `RS="XYZ"`.
- Key symbols/deps/risks/study notes: Entire input should be one record.

### FILE: `sources/base-system/gawk/test/rstest6.in`
- Purpose & integration: Simple text lacking delimiter.
- Key data/risks/study notes: Non-matching RS path only.

### FILE: `sources/base-system/gawk/test/rstest6.ok`
- Purpose & integration: Expected original content unchanged.
- Key data/risks/study notes: Confirms fallback to single-record behavior.

### FILE: `sources/base-system/gawk/test/rswhite.awk`
- Purpose & integration: Paragraph mode preservation of leading spaces within record body.
- Key symbols/deps/risks/study notes: Prints `<$0>` wrapper for visual whitespace checks.

### FILE: `sources/base-system/gawk/test/rswhite.in`
- Purpose & integration: Input starts with indentation then newline.
- Key data/risks/study notes: Checks that internal leading spaces survive.

### FILE: `sources/base-system/gawk/test/rswhite.ok`
- Purpose & integration: Expected wrapped multiline text preserving initial spaces.
- Key data/risks/study notes: Prevents over-trimming regression.

### FILE: `sources/base-system/gawk/test/rtlen.ok`
- Purpose & integration: Expected `length(RT)` outputs for paragraph-mode stream separators.
- Key data/risks/study notes: Companion to `rtlen.sh`; asserts exact terminator lengths.

### FILE: `sources/base-system/gawk/test/rtlen.sh`
- Purpose & integration: Pipeline harness generating controlled blank-line patterns and measuring `length(RT)` under `RS=""`.
- Key symbols/deps/risks/study notes: Depends on shell pipe and same awk binary for producer/consumer.

### FILE: `sources/base-system/gawk/test/rtlen01.ok`
- Purpose & integration: Expected RT lengths for three minimal single-record variants.
- Key data/risks/study notes: Verifies edge cases at EOF with 0/1/2 trailing newlines.

### FILE: `sources/base-system/gawk/test/rtlen01.sh`
- Purpose & integration: Script emitting three independent cases for `rtlen01.ok`.
- Key symbols/deps/risks/study notes: Uses default `AWK` fallback and paragraph-mode RT length introspection.

### FILE: `sources/base-system/gawk/test/rtlenmb.ok`
- Purpose & integration: Expected RT lengths for multibyte variant (script not shown).
- Key data/risks/study notes: Indicates MB/byte-length consistency expectations.

### FILE: `sources/base-system/gawk/test/rwarray.awk`
- Purpose & integration: Extension regression for `rwarray` binary serialization/deserialization of mixed-type associative arrays.
- Key symbols/deps/risks/study notes: `@load "rwarray"`, `writea/reada`, `asorti`, `typeof`, bool via `mkbool(1)`, strong regex values. Uses external `cmp` and cleanup via `system`.

### FILE: `sources/base-system/gawk/test/rwarray.in`
- Purpose & integration: Large word list used to populate array before round-trip serialization.
- Key data/risks/study notes: Broad key diversity helps catch ordering/type persistence issues.

### FILE: `sources/base-system/gawk/test/rwarray.ok`
- Purpose & integration: Expected successful write/read and equality check.
- Key data/risks/study notes: Does not print per-entry diffs; relies on `cmp` pass/fail and no type warnings.

### FILE: `sources/base-system/gawk/test/sandbox1.awk`
- Purpose & integration: Sandbox-mode enforcement test for ARGV mutation.
- Key symbols/deps/risks/study notes: Appends safe args first, then forbidden filename `/dev/null` expected to fatal.

### FILE: `sources/base-system/gawk/test/sandbox1.ok`
- Purpose & integration: Expected fatal sandbox diagnostic with exit code 2.
- Key data/risks/study notes: Protects sandbox boundary against file injection via ARGV.

### FILE: `sources/base-system/gawk/test/scalar.awk`
- Purpose & integration: Type error regression: scalar used as array after scalar context use.
- Key symbols/deps/risks/study notes: `sub(...,a)` sets scalar; `a[1]` must fatal.

### FILE: `sources/base-system/gawk/test/scalar.ok`
- Purpose & integration: Expected fatal “scalar as array”.
- Key data/risks/study notes: Ensures strict runtime type checks.

### FILE: `sources/base-system/gawk/test/sclforin.awk`
- Purpose & integration: Error path for `for (i in j)` where `j` is scalar.
- Key symbols/deps/risks/study notes: Must reject associative iteration over non-array.

### FILE: `sources/base-system/gawk/test/sclforin.ok`
- Purpose & integration: Expected fatal scalar-as-array error.
- Key data/risks/study notes: Covers `for in` specific path.

### FILE: `sources/base-system/gawk/test/sclifin.awk`
- Purpose & integration: Error path for `"foo" in j` when `j` is scalar.
- Key symbols/deps/risks/study notes: Membership operator type safety test.

### FILE: `sources/base-system/gawk/test/sclifin.ok`
- Purpose & integration: Expected fatal scalar-as-array error.
- Key data/risks/study notes: Complements loop-based check with `in` operator check.

### FILE: `sources/base-system/gawk/test/setrec0.awk`
- Purpose & integration: Ensures function argument copy captures original field even if `$0` reassigned inside function.
- Key symbols/deps/risks/study notes: `reassign("larry",$1)` then prints `y`; should remain original first field.

### FILE: `sources/base-system/gawk/test/setrec0.in`
- Purpose & integration: Single-token input for clear `$1` expectation.
- Key data/risks/study notes: Isolates argument evaluation timing.

### FILE: `sources/base-system/gawk/test/setrec0.ok`
- Purpose & integration: Expected `hello`.
- Key data/risks/study notes: Confirms pass-by-value semantics for scalar arg.

### FILE: `sources/base-system/gawk/test/setrec1.awk`
- Purpose & integration: Similar argument-timing test in `BEGIN` with synthetic `$0`.
- Key symbols/deps/risks/study notes: `$0=substr("geronimo",5,3)` sets `nim`; function reassigns `$0` but prints prior `$1`.

### FILE: `sources/base-system/gawk/test/setrec1.ok`
- Purpose & integration: Expected `nim`.
- Key data/risks/study notes: Confirms field extraction before in-function `$0` mutation.

### FILE: `sources/base-system/gawk/test/shadow.awk`
- Purpose & integration: Lint/warning test for function parameters shadowing globals.
- Key symbols/deps/risks/study notes: Globals `A,C,D,Z` set in `BEGIN`; params with same names should warn.

### FILE: `sources/base-system/gawk/test/shadow.ok`
- Purpose & integration: Expected warnings plus normal function output.
- Key data/risks/study notes: Validates diagnostics without affecting execution.

### FILE: `sources/base-system/gawk/test/shadowbuiltin.awk`
- Purpose & integration: Ensures user parameter name can shadow builtin function name without breaking other builtins.
- Key symbols/deps/risks/study notes: Parameter named `gensub`; still calls `lshift()` successfully.

### FILE: `sources/base-system/gawk/test/shadowbuiltin.ok`
- Purpose & integration: Expected `5` and `2`.
- Key data/risks/study notes: Confirms lexical namespace behavior.

### FILE: `sources/base-system/gawk/test/shortest-match.awk`
- Purpose & integration: Demonstration/regression for non-greedy quantifiers (`+?`) vs greedy (`+`) with capture offsets.
- Key symbols/deps/risks/study notes: Uses strong regex literals `@/.../`, `match(..., offsets)`, `gensub`, helper `dump()` for subgroup start/length mapping.

### FILE: `sources/base-system/gawk/test/shortest-match.ok`
- Purpose & integration: Detailed expected substitutions and capture offsets for five scenarios.
- Key data/risks/study notes: High-value oracle for shortest-match engine behavior and subgroup boundary correctness.

### FILE: `sources/base-system/gawk/test/sigpipe1.awk`
- Purpose & integration: SIGPIPE robustness across `system`, output pipe, and input pipe with command that terminates early.
- Key symbols/deps/risks/study notes: Uses `yes | true`; tests that broken-pipe conditions don’t crash awk script.

### FILE: `sources/base-system/gawk/test/sigpipe1.ok`
- Purpose & integration: Expected progress messages only.
- Key data/risks/study notes: Absence of errors is primary assertion.

### FILE: `sources/base-system/gawk/test/sort1.awk`
- Purpose & integration: Comprehensive sorting behavior matrix for `asort` and `PROCINFO["sorted_in"]`, including nested arrays and `IGNORECASE`.
- Key symbols/deps/risks/study notes: Exercises built-in sort modes (`@ind_*`, `@val_*`, `@val_type_*`) and source/destination aliasing. Risks: ordering stability, type precedence, case-fold interactions.

### FILE: `sources/base-system/gawk/test/sort1.ok`
- Purpose & integration: Full expected orderings for each sort mode under `IGNORECASE=0/1`.
- Key data/risks/study notes: Primary oracle for regressions in comparator semantics and nested traversal order.

### FILE: `sources/base-system/gawk/test/sortempty.awk`
- Purpose & integration: Edge case `asort()` on empty array.
- Key symbols/deps/risks/study notes: Should return `0` without error.

### FILE: `sources/base-system/gawk/test/sortempty.ok`
- Purpose & integration: Expected `0`.
- Key data/risks/study notes: Confirms empty-input stability.

### FILE: `sources/base-system/gawk/test/sortfor.awk`
- Purpose & integration: Verifies `for (i in a)` order controlled by `PROCINFO["sorted_in"]` for ascending then descending index order.
- Key symbols/deps/risks/study notes: Builds frequency map from input list; prints keys twice with opposite order.

### FILE: `sources/base-system/gawk/test/sortfor.in`
- Purpose & integration: Large corpus of test names as keys.
- Key data/risks/study notes: Includes duplicates/varied tokens to stress deterministic ordering.

### FILE: `sources/base-system/gawk/test/sortfor.ok`
- Purpose & integration: Expected full ascending block followed by descending block.
- Key data/risks/study notes: Ensures sorted iteration remains deterministic across large key sets.

### FILE: `sources/base-system/gawk/test/sortfor2.awk`
- Purpose & integration: Regression for numeric index sorting persistence when iterating copied arrays.
- Key symbols/deps/risks/study notes: Sets `PROCINFO["sorted_in"]="@ind_num_asc"`, copies `A` to `B`, iterates both.

### FILE: `sources/base-system/gawk/test/sortfor2.in`
- Purpose & integration: Numeric-like string keys `1.0`, `2.0`.
- Key data/risks/study notes: Designed to expose accidental lexical ordering.

### FILE: `sources/base-system/gawk/test/sortfor2.ok`
- Purpose & integration: Expected numeric ascending output.
- Key data/risks/study notes: Confirms comparator still applied after extra loops.

### FILE: `sources/base-system/gawk/test/sortglos.awk`
- Purpose & integration: Glossary/table extraction script with optional sorting path (`srt` flag) used as behavior test.
- Key symbols/deps/risks/study notes: Tracks pre/table/post sections via state flags `pr/po`, stores entries in multidimensional arrays. In provided fixture, sort path appears inactive.

### FILE: `sources/base-system/gawk/test/sortglos.in`
- Purpose & integration: Texinfo-like sample with `@table @asis` block and trailing content.
- Key data/risks/study notes: Structured markers drive state-machine transitions.

### FILE: `sources/base-system/gawk/test/sortglos.ok`
- Purpose & integration: Expected simplified table boundary output plus counters.
- Key data/risks/study notes: Counters (`npre/nite/npos`) act as sanity checks on parser flow.

### FILE: `sources/base-system/gawk/test/sortu.awk`
- Purpose & integration: Custom comparator tests for index/value sorting, numeric vs string precedence, and deterministic tie-breaking.
- Key symbols/deps/risks/study notes: Defines `comp_num_str`, `comp_val_num`, `comp_val_str`, `comp_val_idx`; reuses `asort1/asort2`; tests with `IGNORECASE` toggled.

### FILE: `sources/base-system/gawk/test/sortu.ok`
- Purpose & integration: Expected outputs for each comparator/mode combination.
- Key data/risks/study notes: Verifies custom comparator API contract and case-sensitivity effects.

### FILE: `sources/base-system/gawk/test/sourcesplit.ok`
- Purpose & integration: Expected parse error output for malformed source split (script not shown).
- Key data/risks/study notes: Anchors diagnostic text and exit code.

### FILE: `sources/base-system/gawk/test/space.ok`
- Purpose & integration: Expected fatal error when source filename is a single space.
- Key data/risks/study notes: CLI/source-file handling edge case.

### FILE: `sources/base-system/gawk/test/spacere.awk`
- Purpose & integration: Character-class semantics test for `[[:space:]]` vs `[[:blank:]]` over control chars.
- Key symbols/deps/risks/study notes: Builds map of whitespace/control chars, pipes output to external `sort` for deterministic order.

### FILE: `sources/base-system/gawk/test/spacere.ok`
- Purpose & integration: Expected truth table of class membership.
- Key data/risks/study notes: Clarifies that `blank` is subset (`space`, `tab`) while `space` includes more controls.

### FILE: `sources/base-system/gawk/test/split_after_fpat.awk`
- Purpose & integration: Regression ensuring `split()` behavior remains normal after setting `FPAT` and after field parsing.
- Key symbols/deps/risks/study notes: `FPAT="\"[^\"]*\""`, prints `$1`, then `split("hi there",a)` inside function.

### FILE: `sources/base-system/gawk/test/split_after_fpat.in`
- Purpose & integration: Input with quoted fragment embedded in text.
- Key data/risks/study notes: Confirms FPAT-based field extraction.

### FILE: `sources/base-system/gawk/test/split_after_fpat.ok`
- Purpose & integration: Expected quoted first field, then `split` count/parts.
- Key data/risks/study notes: Ensures FPAT does not corrupt later `split` semantics.

### FILE: `sources/base-system/gawk/test/splitany.awk`
- Purpose & integration: Tests `split` on regex matching any character (`/./`) and resulting empty fields.
- Key symbols/deps/risks/study notes: Iterates `a[i]` after split; all entries expected empty due to delimiter consuming all chars.

### FILE: `sources/base-system/gawk/test/splitany.in`
- Purpose & integration: `a.a.a` input for predictable six delimiter matches.
- Key data/risks/study notes: Confirms count and empties behavior.

### FILE: `sources/base-system/gawk/test/splitany.ok`
- Purpose & integration: Expected indices with blank values.
- Key data/risks/study notes: Validates split semantics on all-consuming separators.

### FILE: `sources/base-system/gawk/test/splitarg4.awk`
- Purpose & integration: Deep regression for `split(string,array,fieldsep,seps)` fourth-arg separator capture, including array clearing and index bookkeeping.
- Key symbols/deps/risks/study notes: Uses helper utilities (`zip`, `cat`, `minidx/maxidx`, portable `del`) and multiple separators (`"c"`, `""`, `"::ab+"`). Risk focus: separator array contents/indices across calls.

### FILE: `sources/base-system/gawk/test/splitarg4.in`
- Purpose & integration: Diverse lines covering chars, whitespace, empties, and repeated patterns.
- Key data/risks/study notes: Crafted to trigger many separator-capture edge cases.

### FILE: `sources/base-system/gawk/test/splitarg4.ok`
- Purpose & integration: Large oracle dump of reconstructed strings and `seps` array states.
- Key data/risks/study notes: High-sensitivity fixture for regressions in split 4th-arg behavior and array cleanup semantics.

### FILE: `sources/base-system/gawk/test/splitargv.awk`
- Purpose & integration: Ensures `split()` on command-line `ARGV` entries during `BEGIN` does not disturb normal input processing.
- Key symbols/deps/risks/study notes: Loops over `ARGV[1..ARGC-1]`, splits each on `.`, then main block prints input unchanged; regression scope is argument handling side effects.

