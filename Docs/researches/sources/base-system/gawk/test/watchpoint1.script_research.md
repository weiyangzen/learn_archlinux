# Research: sources/base-system/gawk/test/watchpoint1.script

Source group: `group-002186-aeb4872f0544`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/test/splitargv.in`
- Purpose/keys: Input program text for `splitargv` regression; exercises `split(ARGV[idx], temp, ".")` during `BEGIN`.
- Deps/integration/risks/study: Fed to test harness as stdin while script inspects `ARGC/ARGV`; risk is argument-handling differences across awk modes.

### `sources/base-system/gawk/test/splitargv.ok`
- Purpose/keys: Golden output equals the input script, proving command-line arg splitting had no side effects on record printing.
- Deps/integration/risks/study: Used for exact diff; failures often indicate parser/runtime interaction around `ARGV` mutation.

### `sources/base-system/gawk/test/splitarr.awk`
- Purpose/keys: Regression for `split()` when source and destination share array `a`; checks overwrite semantics and separator from `a[2]`.
- Deps/integration/risks/study: Pure builtin test; fragile area is aliasing/self-reference behavior in array writes.

### `sources/base-system/gawk/test/splitarr.ok`
- Purpose/keys: Expected result `4 l phanti 2` confirms split count/content and second split behavior after mutation.
- Deps/integration/risks/study: Exact output contract for array aliasing correctness.

### `sources/base-system/gawk/test/splitdef.awk`
- Purpose/keys: Verifies default `split(data,a)` uses `FS` (not `FIELDWIDTHS`) for delimiter mode.
- Deps/integration/risks/study: Depends on field-splitting precedence rules; catches regressions in parser state about `FS/FIELDWIDTHS`.

### `sources/base-system/gawk/test/splitdef.ok`
- Purpose/keys: `n = 6, a[3] = as` validates `:`-based split.
- Deps/integration/risks/study: Diff target for split-default semantics.

### `sources/base-system/gawk/test/splitvar.awk`
- Purpose/keys: Tests variable regex/string separator `sep="=+"` in `split($0,a,sep)`.
- Deps/integration/risks/study: Integrates regex compilation from variable values; risk in dynamic regex caching.

### `sources/base-system/gawk/test/splitvar.in`
- Purpose/keys: Single line with repeated `=` runs to force regex quantifier behavior.
- Deps/integration/risks/study: Input fixture for dynamic-separator split test.

### `sources/base-system/gawk/test/splitvar.ok`
- Purpose/keys: Expected field count `4`.
- Deps/integration/risks/study: Guards regex separator expansion correctness.

### `sources/base-system/gawk/test/splitwht.awk`
- Purpose/keys: Compares `split(str,a," ")` vs `split(str,b,/ /)` around whitespace collapsing semantics.
- Deps/integration/risks/study: Depends on awk special-case for literal `" "`; common portability pitfall.

### `sources/base-system/gawk/test/splitwht.ok`
- Purpose/keys: `4` then `5` proves string-space and regex-space are intentionally different.
- Deps/integration/risks/study: Regression anchor for whitespace tokenization rules.

### `sources/base-system/gawk/test/splitwht2.awk`
- Purpose/keys: Tests zero-width split separators (`/^/`, `"^"`, typed `@/^/`) on non-empty string.
- Deps/integration/risks/study: Covers typed regex path and zero-length match handling; risk is infinite-loop/empty-fragment bugs.

### `sources/base-system/gawk/test/splitwht2.ok`
- Purpose/keys: All cases return one field (`ABCDE` unchanged).
- Deps/integration/risks/study: Confirms gawk avoids pathological splitting on anchors.

### `sources/base-system/gawk/test/sprintfc.awk`
- Purpose/keys: Verifies `sprintf("%c", $1)` on numeric and non-numeric input.
- Deps/integration/risks/study: Exercises char-conversion coercion rules in format engine.

### `sources/base-system/gawk/test/sprintfc.in`
- Purpose/keys: Inputs `65`, `66`, `foo`.
- Deps/integration/risks/study: Fixture for numeric and string coercion path.

### `sources/base-system/gawk/test/sprintfc.ok`
- Purpose/keys: `A/B` for numeric codes, `f` for string input start.
- Deps/integration/risks/study: Locks down `%c` conversion compatibility.

### `sources/base-system/gawk/test/status-close.awk`
- Purpose/keys: Checks `system()`, pipe `close(cmd)` exit statuses, and `getline` from command pipeline.
- Deps/integration/risks/study: Depends on shell semantics and process status propagation; high OS sensitivity.

### `sources/base-system/gawk/test/status-close.ok`
- Purpose/keys: Expected statuses `4`, `3`, `5` and captured line `boo`.
- Deps/integration/risks/study: Regression target for close-status return correctness.

### `sources/base-system/gawk/test/strcat1.awk`
- Purpose/keys: Tests string concatenation through function arguments (`pass-by-value`) and nested calls.
- Deps/integration/risks/study: Confirms no accidental by-reference mutation for scalars.

### `sources/base-system/gawk/test/strcat1.ok`
- Purpose/keys: `acb` validates concatenation order and call flow.
- Deps/integration/risks/study: Simple guard for expression evaluation order.

### `sources/base-system/gawk/test/strfieldnum.awk`
- Purpose/keys: Uses string field index syntax `$"2"`; checks coercion to numeric field reference.
- Deps/integration/risks/study: Parser/runtime field-index conversion edge case.

### `sources/base-system/gawk/test/strfieldnum.in`
- Purpose/keys: `a b c` fixture.
- Deps/integration/risks/study: Input for field extraction semantics.

### `sources/base-system/gawk/test/strfieldnum.ok`
- Purpose/keys: Expected output `b`.
- Deps/integration/risks/study: Confirms string-to-field-number conversion.

### `sources/base-system/gawk/test/strftfld.awk`
- Purpose/keys: Splits `strftime($1)` and prints split count.
- Deps/integration/risks/study: Validates no default-space splitting surprises for format containing spaces.

### `sources/base-system/gawk/test/strftfld.in`
- Purpose/keys: Format tokens `%F %T`.
- Deps/integration/risks/study: Fixture for date formatting + split interaction.

### `sources/base-system/gawk/test/strftfld.ok`
- Purpose/keys: `1` indicates single field in produced formatted string under this use.
- Deps/integration/risks/study: Regression guard for strftime handling path used in split.

### `sources/base-system/gawk/test/strftime.awk`
- Purpose/keys: Robust race-safe test comparing external `date` output with `strftime`; writes dynamic expected files.
- Deps/integration/risks/study: Depends on `DATECMD`, shell pipe, clock timing, `OUTPUT` variable; risk is flakiness on slow systems.

### `sources/base-system/gawk/test/strftlng.awk`
- Purpose/keys: Stress test long format strings for `strftime(format,0)` buffer behavior.
- Deps/integration/risks/study: Exercises large output generation and buffer boundaries.

### `sources/base-system/gawk/test/strftlng.ok`
- Purpose/keys: Repeated epoch timestamp lines expected.
- Deps/integration/risks/study: Golden output for long-format stability.

### `sources/base-system/gawk/test/strnum1.awk`
- Purpose/keys: Historical bug repro: numeric-string cache invalidation after concatenation (`"8"` -> `"88"`).
- Deps/integration/risks/study: Critical numeric/string dual-typed value semantics regression.

### `sources/base-system/gawk/test/strnum1.ok`
- Purpose/keys: Requires `8` then `88`.
- Deps/integration/risks/study: Prevents stale numeric interpretation bug recurrence.

### `sources/base-system/gawk/test/strnum2.awk`
- Purpose/keys: Checks display of numeric-string (`strnum`) before/after forced numeric conversion with `+0`.
- Deps/integration/risks/study: Touches `OFMT`/`CONVFMT` and value tagging behavior.

### `sources/base-system/gawk/test/strnum2.ok`
- Purpose/keys: Original textual form preserved on all prints.
- Deps/integration/risks/study: Ensures formatting does not rewrite strnum lexical form.

### `sources/base-system/gawk/test/strsubscript.awk`
- Purpose/keys: Tests string subscript `"10"` compared numerically in `if (i < 2)`.
- Deps/integration/risks/study: Validates comparison coercion for array indices.

### `sources/base-system/gawk/test/strsubscript.ok`
- Purpose/keys: Prints `10`.
- Deps/integration/risks/study: Confirms index conversion semantics.

### `sources/base-system/gawk/test/strtod.awk`
- Purpose/keys: Builds hex-like strings (`"0x"$1`) and tests truthiness of tokens.
- Deps/integration/risks/study: Exercises `strtod` numeric parsing boundaries and boolean coercion.

### `sources/base-system/gawk/test/strtod.in`
- Purpose/keys: Inputs with zero-like numeric forms.
- Deps/integration/risks/study: Fixture for numeric recognition edge cases.

### `sources/base-system/gawk/test/strtod.ok`
- Purpose/keys: Only `345` considered non-zero; `0x345 + 0` yields `0`.
- Deps/integration/risks/study: Documents accepted numeric grammar.

### `sources/base-system/gawk/test/strtonum.awk`
- Purpose/keys: Verifies `strtonum` base detection for hex/octal/decimal and numeric input passthrough.
- Deps/integration/risks/study: Builtin conversion contract test.

### `sources/base-system/gawk/test/strtonum.ok`
- Purpose/keys: `19`, `11`, `13`, `13`.
- Deps/integration/risks/study: Locks numeric base behavior.

### `sources/base-system/gawk/test/strtonum1.awk`
- Purpose/keys: Shows difference between arithmetic coercion (`x+0`) and `strtonum(x)` for `"011"`.
- Deps/integration/risks/study: Important for octal interpretation consistency.

### `sources/base-system/gawk/test/strtonum1.ok`
- Purpose/keys: `11` vs `9`.
- Deps/integration/risks/study: Guards strtonum-specific parsing path.

### `sources/base-system/gawk/test/stupid1.awk`
- Purpose/keys: Accesses `SYMTAB` with a variable name and reads symbol value.
- Deps/integration/risks/study: Introspection semantics; ensures lookup of existing symbol works without crash.

### `sources/base-system/gawk/test/stupid1.ok`
- Purpose/keys: `before/after` printed.
- Deps/integration/risks/study: Confirms branch executes and SYMTAB membership works.

### `sources/base-system/gawk/test/stupid2.awk`
- Purpose/keys: Touches `SYMTAB[n]` and symbol `varname` without output.
- Deps/integration/risks/study: Minimal non-crash coverage for lazy symbol creation path.

### `sources/base-system/gawk/test/stupid2.ok`
- Purpose/keys: Empty output expected.
- Deps/integration/risks/study: Golden no-op behavior.

### `sources/base-system/gawk/test/stupid3.awk`
- Purpose/keys: `typeof` transition for parameter passed as untyped identifier then evaluated.
- Deps/integration/risks/study: Subtle untyped/unassigned state machine regression check.

### `sources/base-system/gawk/test/stupid3.ok`
- Purpose/keys: `untyped` then `unassigned`.
- Deps/integration/risks/study: Expected lifecycle of unresolved identifiers in params.

### `sources/base-system/gawk/test/stupid4.awk`
- Purpose/keys: Similar `typeof` lifecycle test on local parameter through evaluation.
- Deps/integration/risks/study: Complements previous with simpler flow.

### `sources/base-system/gawk/test/stupid4.ok`
- Purpose/keys: `untyped`, then `unassigned`.
- Deps/integration/risks/study: Guards parameter state transition consistency.

### `sources/base-system/gawk/test/stupid5.awk`
- Purpose/keys: Pass untyped global into function, assign to `y`, inspect `typeof(x)` inside function.
- Deps/integration/risks/study: Tests shadowing and uninitialized argument behavior.

### `sources/base-system/gawk/test/stupid5.ok`
- Purpose/keys: `untyped` then `unassigned`.
- Deps/integration/risks/study: Expected argument materialization semantics.

### `sources/base-system/gawk/test/subamp.awk`
- Purpose/keys: `sub(/[[:lower:]]/, "&")` checks replacement `&` means matched text.
- Deps/integration/risks/study: Regex replacement escaping baseline.

### `sources/base-system/gawk/test/subamp.in`
- Purpose/keys: `aaa` fixture.
- Deps/integration/risks/study: Single-token substitution case.

### `sources/base-system/gawk/test/subamp.ok`
- Purpose/keys: Output unchanged `aaa` (first `a` replaced with itself).
- Deps/integration/risks/study: Guards `&` replacement semantics.

### `sources/base-system/gawk/test/subback.awk`
- Purpose/keys: Systematically tests backslash depth in `sub` and `gensub` replacements.
- Deps/integration/risks/study: High-risk escaping logic; catches parser/runtime escape regressions.

### `sources/base-system/gawk/test/subback.in`
- Purpose/keys: Single `B` input.
- Deps/integration/risks/study: Minimal fixture for replacement-table sweep.

### `sources/base-system/gawk/test/subback.ok`
- Purpose/keys: Matrix output for 0..11 backslash levels.
- Deps/integration/risks/study: Canonical expected escaping behavior.

### `sources/base-system/gawk/test/subi18n.awk`
- Purpose/keys: Historical multibyte bug repro for `sub()` and wide-string cache invalidation.
- Deps/integration/risks/study: Locale/MBS-sensitive; references internal `WSTRCUR` fix context.

### `sources/base-system/gawk/test/subi18n.ok`
- Purpose/keys: Two clean extracted values.
- Deps/integration/risks/study: Confirms fix for UTF-8 corruption/truncation bug.

### `sources/base-system/gawk/test/subsepnm.awk`
- Purpose/keys: Tests numeric `SUBSEP=10` in multidimensional index flattening.
- Deps/integration/risks/study: Array key serialization behavior.

### `sources/base-system/gawk/test/subsepnm.ok`
- Purpose/keys: Output `100`.
- Deps/integration/risks/study: Guards non-default SUBSEP handling.

### `sources/base-system/gawk/test/subslash.awk`
- Purpose/keys: Compound assignment `/=` to array element.
- Deps/integration/risks/study: Confirms lvalue evaluation and numeric conversion in arrays.

### `sources/base-system/gawk/test/subslash.ok`
- Purpose/keys: `a[2] = 2.500000`.
- Deps/integration/risks/study: Regression for compound operator correctness.

### `sources/base-system/gawk/test/substr.awk`
- Purpose/keys: Boundary tests for `substr` (0/negative/float start and len, empty strings, overrun).
- Deps/integration/risks/study: Core string slicing semantics and coercion rules.

### `sources/base-system/gawk/test/substr.ok`
- Purpose/keys: Golden outputs include intentional blanks.
- Deps/integration/risks/study: Sensitive to off-by-one and POSIX conformance.

### `sources/base-system/gawk/test/swaplns.awk`
- Purpose/keys: Swaps adjacent input lines via `getline tmp`.
- Deps/integration/risks/study: Tests record flow control and EOF handling.

### `sources/base-system/gawk/test/swaplns.in`
- Purpose/keys: Multi-line prose fixture with odd/even line count.
- Deps/integration/risks/study: Validates last-line behavior.

### `sources/base-system/gawk/test/swaplns.ok`
- Purpose/keys: Expected pairwise-swapped output.
- Deps/integration/risks/study: Regression target for `getline` control path.

### `sources/base-system/gawk/test/switch2.awk`
- Purpose/keys: Historical coredump repro for `switch` with regex `case`.
- Deps/integration/risks/study: Parser/evaluator recursion safety around switch/case types.

### `sources/base-system/gawk/test/switch2.ok`
- Purpose/keys: Empty successful run expected.
- Deps/integration/risks/study: Non-crash assertion test.

### `sources/base-system/gawk/test/symtab1.awk`
- Purpose/keys: Deep walk of `SYMTAB`, including nested arrays, excluding huge builtins.
- Deps/integration/risks/study: Symbol-table reflection API and recursion into arrays.

### `sources/base-system/gawk/test/symtab1.ok`
- Purpose/keys: Snapshot of expected builtins and user variables.
- Deps/integration/risks/study: Potentially version-sensitive; used as compatibility baseline.

### `sources/base-system/gawk/test/symtab10.awk`
- Purpose/keys: Triggers illegal reference to uninitialized `SYMTAB["x"]`.
- Deps/integration/risks/study: Validates strict safety checks in symbol table access.

### `sources/base-system/gawk/test/symtab10.ok`
- Purpose/keys: Fatal error + exit code 2 expected.
- Deps/integration/risks/study: Ensures hard-fail behavior remains intact.

### `sources/base-system/gawk/test/symtab11.awk`
- Purpose/keys: Iterates `SYMTAB` and `FUNCTAB` with `PROCINFO["sorted_in"]`.
- Deps/integration/risks/study: Tests sorted iteration + introspection under `IGNORECASE`.

### `sources/base-system/gawk/test/symtab11.ok`
- Purpose/keys: Full ordered dump of symbol/function tables.
- Deps/integration/risks/study: Output can drift with builtin set changes; useful for API surface tracking.

### `sources/base-system/gawk/test/symtab12.awk`
- Purpose/keys: Prints sorted symbol names, then attempts illegal nested assignment into uninitialized `SYMTAB["foofoo"]`.
- Deps/integration/risks/study: Mixes valid iteration with expected fatal write prohibition.

### `sources/base-system/gawk/test/symtab12.ok`
- Purpose/keys: Symbol list, separator, then fatal error.
- Deps/integration/risks/study: Confirms guardrails on arbitrary SYMTAB element creation.

### `sources/base-system/gawk/test/symtab2.awk`
- Purpose/keys: Read/write coherence between variable `a` and `SYMTAB["a"]`.
- Deps/integration/risks/study: Ensures bidirectional mapping works for existing symbols.

### `sources/base-system/gawk/test/symtab2.ok`
- Purpose/keys: `a` updates reflected both ways.
- Deps/integration/risks/study: Core introspection mutability contract.

### `sources/base-system/gawk/test/symtab3.awk`
- Purpose/keys: Attempts `delete SYMTAB["a"]`.
- Deps/integration/risks/study: Prohibited operation test.

### `sources/base-system/gawk/test/symtab3.ok`
- Purpose/keys: Fatal delete-not-allowed, exit 2.
- Deps/integration/risks/study: Prevents silent symbol corruption.

### `sources/base-system/gawk/test/symtab4.awk`
- Purpose/keys: Assigns `SYMTAB["POS"]=1` at runtime and uses `$POS`.
- Deps/integration/risks/study: Dynamic variable name indirection check.

### `sources/base-system/gawk/test/symtab4.in`
- Purpose/keys: Two simple records.
- Deps/integration/risks/study: Input for field-position indirection.

### `sources/base-system/gawk/test/symtab4.ok`
- Purpose/keys: Prints first column values.
- Deps/integration/risks/study: Verifies dynamic field index via SYMTAB variable.

### `sources/base-system/gawk/test/symtab5.awk`
- Purpose/keys: Same as symtab4 but assignment in `BEGIN`.
- Deps/integration/risks/study: Confirms early initialization path.

### `sources/base-system/gawk/test/symtab5.in`
- Purpose/keys: Same fixture as symtab4.
- Deps/integration/risks/study: Shared baseline input.

### `sources/base-system/gawk/test/symtab5.ok`
- Purpose/keys: Same expected first-column output.
- Deps/integration/risks/study: Ensures timing of SYMTAB assignment doesn’t change behavior.

### `sources/base-system/gawk/test/symtab6.awk`
- Purpose/keys: Bare `BEGIN {SYMTAB["POS"]=1}` without later symbol use.
- Deps/integration/risks/study: Should be rejected as arbitrary SYMTAB assignment.

### `sources/base-system/gawk/test/symtab6.ok`
- Purpose/keys: Fatal “cannot assign to arbitrary elements”.
- Deps/integration/risks/study: Enforces SYMTAB write restrictions.

### `sources/base-system/gawk/test/symtab7.awk`
- Purpose/keys: Attempts to create symbols from header row (`SYMTAB[$i]=i`).
- Deps/integration/risks/study: Negative test for dynamic arbitrary symbol creation.

### `sources/base-system/gawk/test/symtab7.in`
- Purpose/keys: Header/data input.
- Deps/integration/risks/study: Triggers forbidden path.

### `sources/base-system/gawk/test/symtab7.ok`
- Purpose/keys: Fatal on line 4, exit 2.
- Deps/integration/risks/study: Confirms protective behavior.

### `sources/base-system/gawk/test/symtab8.awk`
- Purpose/keys: Assigns `SYMTAB[$1]=1` from input; END prints `$test`.
- Deps/integration/risks/study: Also dumps symbol table in expected output, exercising debugger/introspection hooks.

### `sources/base-system/gawk/test/symtab8.in`
- Purpose/keys: Single token `test`.
- Deps/integration/risks/study: Minimal trigger input.

### `sources/base-system/gawk/test/symtab8.ok`
- Purpose/keys: Shows `test` plus extensive symbol dump and counts.
- Deps/integration/risks/study: Version-sensitive snapshot; checks side effects of symbol insertion visibility.

### `sources/base-system/gawk/test/symtab9.awk`
- Purpose/keys: Writes temp file, injects into `ARGV`, uses `getline`, then reads `SYMTAB["NR"]`.
- Deps/integration/risks/study: Tests runtime argument/file redirection and NR synchronization.

### `sources/base-system/gawk/test/symtab9.ok`
- Purpose/keys: `NR should be 3, is 3`.
- Deps/integration/risks/study: Guards internal counter consistency after manual `getline`.

### `sources/base-system/gawk/test/synerr1.awk`
- Purpose/keys: Intentionally malformed script to test syntax error handling.
- Deps/integration/risks/study: Parser diagnostic robustness; must not loop infinitely.

### `sources/base-system/gawk/test/synerr1.ok`
- Purpose/keys: Expected caret diagnostic and exit code 1.
- Deps/integration/risks/study: Checks error-location reporting.

### `sources/base-system/gawk/test/synerr2.awk`
- Purpose/keys: Reduced syntax-error crash repro (`sprintf("%s", $)`).
- Deps/integration/risks/study: Parser recovery and error pinpointing regression.

### `sources/base-system/gawk/test/synerr2.ok`
- Purpose/keys: Caret points near `$`, exit 1.
- Deps/integration/risks/study: Ensures clean diagnostic, no coredump.

### `sources/base-system/gawk/test/synerr3.awk`
- Purpose/keys: Invalid `for` syntax minimal case.
- Deps/integration/risks/study: Parser grammar boundary test.

### `sources/base-system/gawk/test/synerr3.ok`
- Purpose/keys: Syntax error at line 1, exit 1.
- Deps/integration/risks/study: Confirms stable handling of malformed loops.

### `sources/base-system/gawk/test/tailrecurse.awk`
- Purpose/keys: Recursive function with array parameter to exercise tail-call/stack/value behavior.
- Deps/integration/risks/study: Risks around recursion + array copy/reference semantics.

### `sources/base-system/gawk/test/tailrecurse.ok`
- Purpose/keys: Expected trace of recursion depth and array lengths.
- Deps/integration/risks/study: Verifies no corruption across recursive calls.

### `sources/base-system/gawk/test/testext-mpfr.ok`
- Purpose/keys: Golden log for extension API tests under MPFR build.
- Deps/integration/risks/study: Depends on compiled extension and numeric backend; output order differences are informative.

### `sources/base-system/gawk/test/testext.ok`
- Purpose/keys: Golden log for extension API tests (non-MPFR variant ordering).
- Deps/integration/risks/study: Integration coverage for symbol lookup/update, arrays, at-exit hooks, namespaces.

### `sources/base-system/gawk/test/time.awk`
- Purpose/keys: Uses `@load "time"`; validates `gettimeofday`, `sleep`, `strptime/strftime`.
- Deps/integration/risks/study: Extension dependency + timing tolerance; potentially flaky on loaded systems.

### `sources/base-system/gawk/test/time.ok`
- Purpose/keys: Expected zero delta and round-trip date parse/format.
- Deps/integration/risks/study: Baseline for time extension correctness.

### `sources/base-system/gawk/test/timeout.awk`
- Purpose/keys: Tests `PROCINFO[cmd,"READ_TIMEOUT"]` and retry mode (`-2` timeouts).
- Deps/integration/risks/study: Depends on command timing and pipe IO; validates timeout/error signaling contract.

### `sources/base-system/gawk/test/timeout.ok`
- Purpose/keys: First pass times out; second pass retries until `goodbye`.
- Deps/integration/risks/study: Canonical behavior for timeout + retry integration.

### `sources/base-system/gawk/test/tradanch.awk`
- Purpose/keys: Regex literals with internal `^`/`$` in traditional awk mode contexts.
- Deps/integration/risks/study: Anchoring interpretation compatibility test.

### `sources/base-system/gawk/test/tradanch.in`
- Purpose/keys: Lines containing literal `foo^bar` and `foo$bar`.
- Deps/integration/risks/study: Input for anchor-literal ambiguity.

### `sources/base-system/gawk/test/tradanch.ok`
- Purpose/keys: Empty output expected (patterns should not match as literals here).
- Deps/integration/risks/study: Guards traditional regex semantics.

### `sources/base-system/gawk/test/trailbs.awk`
- Purpose/keys: `0~$0` forces runtime regex compilation from record containing trailing backslash.
- Deps/integration/risks/study: Error-path test for invalid regex detection.

### `sources/base-system/gawk/test/trailbs.in`
- Purpose/keys: Data ending with backslash (with non-ASCII byte present).
- Deps/integration/risks/study: Encoding-sensitive invalid-regexp fixture.

### `sources/base-system/gawk/test/trailbs.ok`
- Purpose/keys: Fatal invalid trailing backslash regexp, exit 2.
- Deps/integration/risks/study: Ensures safe failure on malformed dynamic regex.

### `sources/base-system/gawk/test/tweakfld.awk`
- Purpose/keys: Large real-world script regression; mutates many tab fields, computes config IDs, appends derived columns.
- Deps/integration/risks/study: Heavy dependencies on field positions, external file `xrcf_mnemonics.dat`, trig/math, `NF++/$NF`; historically exposed field mutation bug.

### `sources/base-system/gawk/test/tweakfld.in`
- Purpose/keys: Tab-separated sample records triggering multiple code paths.
- Deps/integration/risks/study: Representative operational dataset for bug reproduction.

### `sources/base-system/gawk/test/tweakfld.ok`
- Purpose/keys: Expected transformed records with appended computed fields.
- Deps/integration/risks/study: High-value golden output for regression on complex field operations.

### `sources/base-system/gawk/test/typedregex1.awk`
- Purpose/keys: Comprehensive semantics suite for typed regex constants (`@/.../`) across match/sub/gsub/gensub/split/patsplit and indirect calls.
- Deps/integration/risks/study: Core feature integration test; risks include coercion rules and indirect function dispatch.

### `sources/base-system/gawk/test/typedregex1.ok`
- Purpose/keys: All checks print `...: ok`.
- Deps/integration/risks/study: Broad acceptance signature for typed-regex behavior.

### `sources/base-system/gawk/test/typedregex2.awk`
- Purpose/keys: Typed regex variables convert to number/string under operations (`++`, concatenation).
- Deps/integration/risks/study: Validates type transitions and `typeof`.

### `sources/base-system/gawk/test/typedregex2.ok`
- Purpose/keys: `regexp regexp` -> `number string`.
- Deps/integration/risks/study: Confirms coercion model.

### `sources/base-system/gawk/test/typedregex3.awk`
- Purpose/keys: Stores typed regex in arrays/subarrays, then coerces one element.
- Deps/integration/risks/study: Tests per-element type independence in nested arrays.

### `sources/base-system/gawk/test/typedregex3.ok`
- Purpose/keys: One element becomes `number`; other remains `regexp`.
- Deps/integration/risks/study: Guards array element type isolation.

### `sources/base-system/gawk/test/typedregex4.awk`
- Purpose/keys: `typeof` on uninitialized variables in context where regex typing is expected.
- Deps/integration/risks/study: Checks defaults under typed-regex mode/namespace behavior.

### `sources/base-system/gawk/test/typedregex4.ok`
- Purpose/keys: Both print as `regexp`.
- Deps/integration/risks/study: Important semantic corner case.

### `sources/base-system/gawk/test/typedregex5.awk`
- Purpose/keys: Assign typed regex to `FS`, print `typeof(FS)`, first field, `NF`.
- Deps/integration/risks/study: Integration of typed regex with field splitting engine.

### `sources/base-system/gawk/test/typedregex5.in`
- Purpose/keys: `ab.c` fixture.
- Deps/integration/risks/study: Input for FS split behavior.

### `sources/base-system/gawk/test/typedregex5.ok`
- Purpose/keys: `FS` remains `regexp`; `NF=5`.
- Deps/integration/risks/study: Confirms splitter accepts typed regex natively.

### `sources/base-system/gawk/test/typedregex6.awk`
- Purpose/keys: Assign typed regex to `RS`; print records with `RT`.
- Deps/integration/risks/study: Tests record-splitting and separator capture with typed regex.

### `sources/base-system/gawk/test/typedregex6.in`
- Purpose/keys: `ab.c` plus newline.
- Deps/integration/risks/study: Fixture for per-char record splitting.

### `sources/base-system/gawk/test/typedregex6.ok`
- Purpose/keys: Empty records with `RT` showing each separator.
- Deps/integration/risks/study: Regression for RS/RT integration.

### `sources/base-system/gawk/test/typeof1.awk`
- Purpose/keys: Basic `typeof()` coverage across number, untyped, regexp, string, array.
- Deps/integration/risks/study: Baseline type-system contract.

### `sources/base-system/gawk/test/typeof1.ok`
- Purpose/keys: Expected type names in fixed order.
- Deps/integration/risks/study: Golden reference for `typeof` outputs.

### `sources/base-system/gawk/test/typeof2.awk`
- Purpose/keys: Shows untyped variable becoming array after indexed assignment; tests function arg effects and warning.
- Deps/integration/risks/study: Type transitions + lint warning behavior.

### `sources/base-system/gawk/test/typeof2.ok`
- Purpose/keys: Type prints plus declared-arg warning.
- Deps/integration/risks/study: Confirms diagnostics and mutation semantics.

### `sources/base-system/gawk/test/typeof3.awk`
- Purpose/keys: Multiple BEGIN blocks; typed regex and later scalar overwrite; `typeof(a[1])` access without fatal.
- Deps/integration/risks/study: Tests cross-block state and safe untyped array element probing.

### `sources/base-system/gawk/test/typeof3.ok`
- Purpose/keys: Expected mix of `regexp`, `number`, `untyped`.
- Deps/integration/risks/study: Guards historical fatal regression.

### `sources/base-system/gawk/test/typeof4.awk`
- Purpose/keys: Recursive walker using `typeof` to traverse nested arrays.
- Deps/integration/risks/study: Demonstrates practical `typeof=="array"` recursion pattern.

### `sources/base-system/gawk/test/typeof4.ok`
- Purpose/keys: Prints deep scalar leaf.
- Deps/integration/risks/study: Confirms nested-array handling.

### `sources/base-system/gawk/test/typeof5.awk`
- Purpose/keys: `typeof` on fields before/after assignment to `$3`.
- Deps/integration/risks/study: Field variable lifecycle and assignment materialization.

### `sources/base-system/gawk/test/typeof5.in`
- Purpose/keys: Single-token input.
- Deps/integration/risks/study: Minimal field-state fixture.

### `sources/base-system/gawk/test/typeof5.ok`
- Purpose/keys: Unassigned fields become string after assignment.
- Deps/integration/risks/study: Field typing baseline.

### `sources/base-system/gawk/test/typeof6.awk`
- Purpose/keys: Bug repro around `gensub/gsub/sub` accidentally producing `unknown` type on array element access copies.
- Deps/integration/risks/study: Regression target for value type integrity after string funcs.

### `sources/base-system/gawk/test/typeof6.ok`
- Purpose/keys: Final type should be `number`.
- Deps/integration/risks/study: Ensures no hidden type corruption.

### `sources/base-system/gawk/test/typeof7.awk`
- Purpose/keys: Reads untyped array element via numeric and string contexts, checking type transitions.
- Deps/integration/risks/study: Distinguishes `untyped` vs `unassigned` after coercion.

### `sources/base-system/gawk/test/typeof7.ok`
- Purpose/keys: `untyped` then `unassigned` retained.
- Deps/integration/risks/study: Important for subtle debugging semantics.

### `sources/base-system/gawk/test/typeof8.awk`
- Purpose/keys: After coercing `a[1]` as scalar, attempts `a[1][2]=5`.
- Deps/integration/risks/study: Must fatal on scalar-as-array misuse.

### `sources/base-system/gawk/test/typeof8.ok`
- Purpose/keys: Fatal scalar-used-as-array with exit 2.
- Deps/integration/risks/study: Type safety enforcement.

### `sources/base-system/gawk/test/typeof9.awk`
- Purpose/keys: Indirect call to namespaced `awk::typeof` via function name variable.
- Deps/integration/risks/study: Tests dynamic function invocation and namespace resolution.

### `sources/base-system/gawk/test/typeof9.ok`
- Purpose/keys: Both direct and wrapper report `untyped`.
- Deps/integration/risks/study: Confirms indirection correctness.

### `sources/base-system/gawk/test/unicode1.awk`
- Purpose/keys: Emits Unicode escapes including BMP and supplementary planes.
- Deps/integration/risks/study: UTF-8/unicode escape decoding coverage.

### `sources/base-system/gawk/test/unicode1.ok`
- Purpose/keys: Expected glyph outputs (alpha, alef, CJK, emoji).
- Deps/integration/risks/study: Locale/font-independent codepoint correctness.

### `sources/base-system/gawk/test/uninit2.awk`
- Purpose/keys: Arithmetic increment on uninitialized vars to trigger warnings.
- Deps/integration/risks/study: Lint/runtime warning behavior around implicit zero.

### `sources/base-system/gawk/test/uninit2.ok`
- Purpose/keys: Warning messages then value `1` twice.
- Deps/integration/risks/study: Diagnostic regression baseline.

### `sources/base-system/gawk/test/uninit3.awk`
- Purpose/keys: Function parameter shadows global, called with uninitialized var.
- Deps/integration/risks/study: Warning paths for shadowing + uninitialized argument.

### `sources/base-system/gawk/test/uninit3.ok`
- Purpose/keys: Two warnings expected.
- Deps/integration/risks/study: Confirms lint diagnostics.

### `sources/base-system/gawk/test/uninit4.awk`
- Purpose/keys: Tests `--lint` warnings for uninitialized fields `$0/$1/$2`.
- Deps/integration/risks/study: Field-read warning coverage.

### `sources/base-system/gawk/test/uninit4.ok`
- Purpose/keys: Multiple field warnings with line references.
- Deps/integration/risks/study: Guards warning emission points.

### `sources/base-system/gawk/test/uninit5.awk`
- Purpose/keys: Historical bug report script on uninitialized array args and `length()` consistency.
- Deps/integration/risks/study: Function-argument typing and warning semantics for array-like use.

### `sources/base-system/gawk/test/uninit5.ok`
- Purpose/keys: Warnings plus `length: 0`.
- Deps/integration/risks/study: Ensures no phantom length on uninitialized args.

### `sources/base-system/gawk/test/uninitialized.awk`
- Purpose/keys: Minimal uninitialized variable arithmetic warning test (`a += 2`).
- Deps/integration/risks/study: Basic diagnostic coverage.

### `sources/base-system/gawk/test/uninitialized.ok`
- Purpose/keys: Single warning expected.
- Deps/integration/risks/study: Baseline warning contract.

### `sources/base-system/gawk/test/unterm.awk`
- Purpose/keys: Unterminated string literal parse error test.
- Deps/integration/risks/study: Lexer/parser error robustness.

### `sources/base-system/gawk/test/unterm.ok`
- Purpose/keys: Unterminated-string diagnostic + caret + exit 1.
- Deps/integration/risks/study: Ensures graceful syntax failure.

### `sources/base-system/gawk/test/uparrfs.awk`
- Purpose/keys: Regex `FS` with alternation/anchors to test field splitting edge cases.
- Deps/integration/risks/study: Splitter behavior with zero-width alternatives and leading matches.

### `sources/base-system/gawk/test/uparrfs.in`
- Purpose/keys: `xxAA  xxBxx  C` fixture.
- Deps/integration/risks/study: Produces empty first field and mixed separators.

### `sources/base-system/gawk/test/uparrfs.ok`
- Purpose/keys: Expected fields include empty first field.
- Deps/integration/risks/study: Guards anchored FS handling.

### `sources/base-system/gawk/test/uplus.awk`
- Purpose/keys: Unary plus/minus numeric coercion on string `"01"`.
- Deps/integration/risks/study: Conversion semantics baseline.

### `sources/base-system/gawk/test/uplus.ok`
- Purpose/keys: `1`, `1`, `-1`.
- Deps/integration/risks/study: Confirms unary operator behavior.

### `sources/base-system/gawk/test/uplus2.awk`
- Purpose/keys: Repeated unary plus on unset array elements through loop.
- Deps/integration/risks/study: Ensures stable zero coercion without side effects.

### `sources/base-system/gawk/test/uplus2.ok`
- Purpose/keys: Three identical `0 0 0` lines.
- Deps/integration/risks/study: Regression for uninitialized array element coercion.

### `sources/base-system/gawk/test/valgrind.awk`
- Purpose/keys: Post-processor that extracts meaningful memory-error lines from valgrind logs.
- Deps/integration/risks/study: Depends on valgrind output format; integration utility for CI diagnostics.

### `sources/base-system/gawk/test/watchpoint1.awk`
- Purpose/keys: Simple script counting `/apple/` matches; used for debugger watchpoint demo.
- Deps/integration/risks/study: Integration target for `gawk --debug` tooling.

### `sources/base-system/gawk/test/watchpoint1.in`
- Purpose/keys: Input stream with several `apple` occurrences.
- Deps/integration/risks/study: Drives debugger stepping and watch changes.

### `sources/base-system/gawk/test/watchpoint1.ok`
- Purpose/keys: Expected debugger transcript (listing, watchpoint triggers, breakpoints, variable displays).
- Deps/integration/risks/study: Highly tool/version sensitive; validates debugger UX behavior.

### `sources/base-system/gawk/test/watchpoint1.script`
- Purpose/keys: Command script for debugger automation (`watch`, `display`, `break`, `run`, `continue`).
- Deps/integration/risks/study: Harness input for reproducible debug-session tests.

### `sources/base-system/gawk/test/wideidx.awk`
- Purpose/keys: Tests `index()` before and after string concatenation across `getline`.
- Deps/integration/risks/study: Ensures internal string-width/index cache updates.

### `sources/base-system/gawk/test/wideidx.in`
- Purpose/keys: Two-line `foo`/`bar`.
- Deps/integration/risks/study: Simple concatenation fixture.

### `sources/base-system/gawk/test/wideidx.ok`
- Purpose/keys: `0` then `4`.
- Deps/integration/risks/study: Catches stale index bug.

### `sources/base-system/gawk/test/wideidx2.awk`
- Purpose/keys: Historical multibyte assertion/index bug repro using `sub` then `index`.
- Deps/integration/risks/study: MBS_SUPPORT regression and wide-string invalidation.

### `sources/base-system/gawk/test/wideidx2.ok`
- Purpose/keys: Index shifts from `2` to `3` after insertion.
- Deps/integration/risks/study: Confirms length/index recalculation works.

### `sources/base-system/gawk/test/widesub.awk`
- Purpose/keys: Same logic as `subi18n` without long commentary; loops through attribute-style string.
- Deps/integration/risks/study: Wide-string substitution correctness.

### `sources/base-system/gawk/test/widesub.ok`
- Purpose/keys: Two extracted quoted segments.
- Deps/integration/risks/study: Regression anchor for multibyte-safe `sub`.

### `sources/base-system/gawk/test/widesub2.awk`
- Purpose/keys: Minimal `sub` + `index` update test.
- Deps/integration/risks/study: Confirms modified-string metadata consistency.

### `sources/base-system/gawk/test/widesub2.ok`
- Purpose/keys: `abc`->`abbc`, index updates to `3`.
- Deps/integration/risks/study: Detects stale width/index caches.

### `sources/base-system/gawk/test/widesub3.awk`
- Purpose/keys: Compares `substr($1,1,1)` and `substr($0,1,1)` before `sub`, prints counter.
- Deps/integration/risks/study: Validates field/record coherence under substitution.

### `sources/base-system/gawk/test/widesub3.in`
- Purpose/keys: `test` and `foo`.
- Deps/integration/risks/study: Two-record functional fixture.

### `sources/base-system/gawk/test/widesub3.ok`
- Purpose/keys: Both records match prefix; counter increments.
- Deps/integration/risks/study: Guards record/field sync invariants.

### `sources/base-system/gawk/test/widesub4.awk`
- Purpose/keys: Historical bug repro where `sub` changed content but not `length`; compares with `gensub`.
- Deps/integration/risks/study: Critical string-length metadata regression.

### `sources/base-system/gawk/test/widesub4.ok`
- Purpose/keys: Both loops now show shrinking lengths 16→12→8→4→0.
- Deps/integration/risks/study: Confirms `sub` length updates match `gensub`.

### `sources/base-system/gawk/test/wjposer1.awk`
- Purpose/keys: Real-world record transformer: split blank-line records, parse `%TAG:value`, expand multi-value `%IH`, rewrite `%IH`→`%OIH`.
- Deps/integration/risks/study: Uses `RS=""`, regex/array parsing, output replication; historically exposed random field-loss bug.

### `sources/base-system/gawk/test/wjposer1.in`
- Purpose/keys: Large lexicon sample with many `%IH` variants.
- Deps/integration/risks/study: Stress fixture for record parsing and replication correctness.

### `sources/base-system/gawk/test/wjposer1.ok`
- Purpose/keys: Massive expected expanded output with one `%IH` per emitted record.
- Deps/integration/risks/study: High-confidence regression oracle for data-loss/corruption issues.

### `sources/base-system/gawk/test/xref.awk`
- Purpose/keys: Full awk-source cross-referencer using lexer + symbol-state machine; outputs sorted identifier usage.
- Deps/integration/risks/study: Depends on external `sort` via pipe (`sortcmd`), lexical regex rules, parser states; risks include tokenizer false positives and shell portability.

### `sources/base-system/gawk/test/xref.original`
- Purpose/keys: Original man-page/documentation and source history for `xref.awk`.
- Deps/integration/risks/study: Reference material for intended behavior and algorithm rationale; not executed directly.

### `sources/base-system/gawk/test/zero2.awk`
- Purpose/keys: `printf "%d"` on negative fractional and negative zero values.
- Deps/integration/risks/study: Numeric formatting/rounding toward zero behavior.

### `sources/base-system/gawk/test/zero2.ok`
- Purpose/keys: All outputs `0`.
- Deps/integration/risks/study: Guards integer formatting of negative near-zero values.

### `sources/base-system/gawk/test/zeroe0.awk`
- Purpose/keys: Historical bug report for string `00E0` truthiness differences between `$0` and `$1`.
- Deps/integration/risks/study: Conversion and boolean semantics for exponent-like strings.

### `sources/base-system/gawk/test/zeroe0.ok`
- Purpose/keys: Both lines must report boolean true for non-empty `00E0`.
- Deps/integration/risks/study: Prevents inconsistent field/record coercion.

### `sources/base-system/gawk/test/zeroflag.awk`
- Purpose/keys: Tests `printf` zero-flag interaction with precision (`%2.1d` vs `%02.1d`).
- Deps/integration/risks/study: Formatting-spec conformance edge case.

### `sources/base-system/gawk/test/zeroflag.ok`
- Purpose/keys: Both render as space-padded `2`.
- Deps/integration/risks/study: Confirms zero flag suppressed by precision for integer formats.

