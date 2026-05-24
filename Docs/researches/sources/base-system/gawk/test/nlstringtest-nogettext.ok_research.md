# Research: sources/base-system/gawk/test/nlstringtest-nogettext.ok

Source group: `group-002181-8de32019bcd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/test/mdim4.in`
- **Purpose:** Large `Makefile.in` fixture with Autotools placeholders (`@...@`) used as complex real-world input for a regression/transformation test.
- **Key details / integration / risks:** Exercises parser/string handling on long, macro-heavy text; likely paired with `mdim4.ok` as expected normalized/substituted output. Risk is brittle diffs if Automake template format changes.

### `sources/base-system/gawk/test/mdim4.ok`
- **Purpose:** Expected output for `mdim4.in` after substitutions/normalization (many `@...@` resolved, include/dependency lines concretized).
- **Key details / integration / risks:** Golden file for strict text comparison; tied to specific toolchain/config values, so updates in generated Makefile style can cause non-semantic test churn.

### `sources/base-system/gawk/test/mdim5.awk`
- **Purpose:** Minimal function-return test around uninitialized/array-derived argument (`add_flags(a[0])`).
- **Key details / integration / risks:** Checks scalar truthiness path (`if (old)` / `if (!old)`); no output means “no crash/no warning regression.”

### `sources/base-system/gawk/test/mdim5.ok`
- **Purpose:** Empty expected output for `mdim5.awk`.
- **Key details / integration / risks:** Pass condition is silent success.

### `sources/base-system/gawk/test/mdim6.awk`
- **Purpose:** Tries to treat a scalar parameter as an array (`old[1]=42`) then assign return to `a[0]`.
- **Key details / integration / risks:** Intentionally triggers scalar/array context violation behavior.

### `sources/base-system/gawk/test/mdim6.ok`
- **Purpose:** Expected fatal error and exit code for `mdim6.awk`.
- **Key details / integration / risks:** Verifies precise diagnostic for “array in scalar context” and `EXIT CODE: 2`.

### `sources/base-system/gawk/test/mdim7.awk`
- **Purpose:** Calls `foo(P["bar"])` with uninitialized array element through numeric checks (`int` and comparison).
- **Key details / integration / risks:** Ensures no crash/incorrect coercion when undefined values flow through integer logic.

### `sources/base-system/gawk/test/mdim7.ok`
- **Purpose:** Empty expected output for `mdim7.awk`.
- **Key details / integration / risks:** Confirms safe execution without visible output.

### `sources/base-system/gawk/test/mdim8.awk`
- **Purpose:** Full opcode-table generator AWK script (Linux x86 `inat` table style), used as a stress/regression test.
- **Key details / integration / risks:** Heavy use of associative arrays, regex parsing, dynamic table emission, and variant table handling (`etable/gtable/atable`, `INAT_*` flags). Risk: very sensitive to parser/regex/array semantics and string concatenation behavior.

### `sources/base-system/gawk/test/mdim8.in`
- **Purpose:** Large opcode specification input consumed by `mdim8.awk`.
- **Key details / integration / risks:** Structured grammar (`Table:`, `GrpTable:`, opcode lines, suffix tags) drives generator branches; acts as coverage corpus for complex tokenization and parsing.

### `sources/base-system/gawk/test/mdim8.ok`
- **Purpose:** Expected generated C tables from `mdim8.awk` + `mdim8.in`.
- **Key details / integration / risks:** Golden output validates deterministic parsing/flag synthesis; prone to diff noise if generator logic or source map evolves.

### `sources/base-system/gawk/test/membug1.awk`
- **Purpose:** Edge-case expression `{ one != one = $1 }` for parser/evaluation-order/memory correctness.
- **Key details / integration / risks:** Historically bug-prone construct; no output means “no crash/regression.”

### `sources/base-system/gawk/test/membug1.in`
- **Purpose:** Simple two-line input for `membug1.awk`.
- **Key details / integration / risks:** Minimal data to trigger expression evaluation repeatedly.

### `sources/base-system/gawk/test/membug1.ok`
- **Purpose:** Empty expected output for `membug1.awk`.
- **Key details / integration / risks:** Silent run indicates pass.

### `sources/base-system/gawk/test/memleak.awk`
- **Purpose:** Repeated `asort()` with user comparator to detect leaks.
- **Key details / integration / risks:** `my_func` callback and 10k loop stress allocator/reference handling; prints `30000` as sanity check.

### `sources/base-system/gawk/test/memleak.ok`
- **Purpose:** Expected numeric checksum from `memleak.awk`.
- **Key details / integration / risks:** Confirms logic path executed while leak detection is external (valgrind/ASan).

### `sources/base-system/gawk/test/memleak2.awk`
- **Purpose:** Leak regression around typed regex constants (`@/.../`) and repeated `sub()` calls.
- **Key details / integration / risks:** Exercises regex object lifetime/copy semantics (`r`, `rp`, `s`) in loop.

### `sources/base-system/gawk/test/memleak2.ok`
- **Purpose:** Empty expected output for `memleak2.awk`.
- **Key details / integration / risks:** Pass condition is no crash/leak symptoms.

### `sources/base-system/gawk/test/memleak3.awk`
- **Purpose:** Tests indirect function call (`@f(...)`) with namespaced builtin string (`"awk::length"`).
- **Key details / integration / risks:** Regression target for dispatch/memory management in indirect-call path.

### `sources/base-system/gawk/test/memleak3.ok`
- **Purpose:** Empty expected output for `memleak3.awk`.
- **Key details / integration / risks:** Silent completion is expected.

### `sources/base-system/gawk/test/memleak4.awk`
- **Purpose:** Torture expression combining field refs, post-increment, concatenation, arithmetic coercion.
- **Key details / integration / risks:** Designed to catch stale-pointer/leak bugs in evaluator; includes commented opcode-trace notes for debugging provenance.

### `sources/base-system/gawk/test/memleak4.ok`
- **Purpose:** Expected computed result (`12`) from `memleak4.awk`.
- **Key details / integration / risks:** Confirms semantic stability of tricky coercion/order rules.

### `sources/base-system/gawk/test/messages.awk`
- **Purpose:** Demonstrates output routing to file/stdout/stderr.
- **Key details / integration / risks:** Depends on redirection targets (`_out1`, `/dev/stdout`, `/dev/stderr`); useful for IO behavior checks.

### `sources/base-system/gawk/test/minusstr.awk`
- **Purpose:** Unary minus on string literal (`print-"6"`).
- **Key details / integration / risks:** Tests parse/coercion to numeric negative value.

### `sources/base-system/gawk/test/minusstr.ok`
- **Purpose:** Expected output `-6`.
- **Key details / integration / risks:** Confirms numeric conversion semantics.

### `sources/base-system/gawk/test/mixed1.ok`
- **Purpose:** Golden error output for `return` outside function context.
- **Key details / integration / risks:** Verifies syntax/semantic diagnostics and exit status (`1`).

### `sources/base-system/gawk/test/mktime.awk`
- **Purpose:** Converts timestamp fields using `mktime($0, 1)`.
- **Key details / integration / risks:** Second arg enforces UTC interpretation; checks time conversion correctness.

### `sources/base-system/gawk/test/mktime.in`
- **Purpose:** Single datetime input record.
- **Key details / integration / risks:** Minimal deterministic case (`2017-01-01 00:00:00`).

### `sources/base-system/gawk/test/mktime.ok`
- **Purpose:** Expected epoch `1483228800`.
- **Key details / integration / risks:** Validates UTC conversion path.

### `sources/base-system/gawk/test/mmap8k.awk`
- **Purpose:** Identity print program for large input.
- **Key details / integration / risks:** Used with big fixture to exercise file IO/mmap/chunk boundary behavior.

### `sources/base-system/gawk/test/mmap8k.in`
- **Purpose:** Large multi-line billing-like dataset.
- **Key details / integration / risks:** Size/content likely chosen to cross internal 8k boundaries.

### `sources/base-system/gawk/test/mmap8k.ok`
- **Purpose:** Exact expected echo of `mmap8k.in`.
- **Key details / integration / risks:** Byte-for-byte comparison catches truncation/reordering/line-break bugs.

### `sources/base-system/gawk/test/modifiers.ok`
- **Purpose:** Expected warnings/fatals for unsupported `printf` length modifiers in POSIX mode.
- **Key details / integration / risks:** Validates lint + POSIX strict diagnostics (`h,l,L,j,t,z`).

### `sources/base-system/gawk/test/modifiers.sh`
- **Purpose:** Driver script invoking awk with each disallowed modifier.
- **Key details / integration / risks:** Depends on `AWK` env var and shell execution; integration test for CLI behavior.

### `sources/base-system/gawk/test/mpfranswer42.awk`
- **Purpose:** Big-number cube-sum identity producing `42`.
- **Key details / integration / risks:** Validates MPFR/bignum arithmetic correctness for large integers.

### `sources/base-system/gawk/test/mpfranswer42.ok`
- **Purpose:** Expected output `42`.
- **Key details / integration / risks:** Simple correctness oracle for high-precision integer path.

### `sources/base-system/gawk/test/mpfrbigint.awk`
- **Purpose:** Extremely large exponentiation in integer and floating contexts; compares digit characteristics.
- **Key details / integration / risks:** Uses `PREC` tuning and length/substr checks; stresses exponentiation and conversion consistency.

### `sources/base-system/gawk/test/mpfrbigint.ok`
- **Purpose:** Expected digit count and boundary digits for huge number.
- **Key details / integration / risks:** Confirms integer/float path agreement at high precision.

### `sources/base-system/gawk/test/mpfrbigint2.awk`
- **Purpose:** Hex big-int parsing/coercion via literal, `strtonum`, and field arithmetic.
- **Key details / integration / risks:** Ensures consistent large integer interpretation across code paths.

### `sources/base-system/gawk/test/mpfrbigint2.in`
- **Purpose:** Hex input value used by `mpfrbigint2.awk`.
- **Key details / integration / risks:** Single record isolates conversion behavior.

### `sources/base-system/gawk/test/mpfrbigint2.ok`
- **Purpose:** Expected identical decimal output from all three conversions.
- **Key details / integration / risks:** Detects divergence between parser and runtime conversion.

### `sources/base-system/gawk/test/mpfrcase.awk`
- **Purpose:** `switch/case` assignment flow in simple record processing.
- **Key details / integration / risks:** Regression check that case body executes and array value persists.

### `sources/base-system/gawk/test/mpfrcase.in`
- **Purpose:** Input token `A` for switch match.
- **Key details / integration / risks:** Minimal trigger record.

### `sources/base-system/gawk/test/mpfrcase.ok`
- **Purpose:** Expected `value: A`.
- **Key details / integration / risks:** Verifies switch semantics in this code path.

### `sources/base-system/gawk/test/mpfrcase2.awk`
- **Purpose:** Token whitelist/echo with `switch` mixing string/regex cases.
- **Key details / integration / risks:** Exercises case matching and default branch behavior over operator/identifier/number tokens.

### `sources/base-system/gawk/test/mpfrcase2.in`
- **Purpose:** Expression-like input `12+45`.
- **Key details / integration / risks:** Simple multi-token coverage.

### `sources/base-system/gawk/test/mpfrcase2.ok`
- **Purpose:** Expected preserved output `12+45`.
- **Key details / integration / risks:** Confirms no false “wrong character” path.

### `sources/base-system/gawk/test/mpfrexprange.awk`
- **Purpose:** Tests exponent-range handling before/after `PREC="double"`.
- **Key details / integration / risks:** Validates MPFR extended-range vs double underflow behavior.

### `sources/base-system/gawk/test/mpfrexprange.ok`
- **Purpose:** Expected `1e-10000` then `0`.
- **Key details / integration / risks:** Demonstrates mode-dependent numeric limits.

### `sources/base-system/gawk/test/mpfrfield.awk`
- **Purpose:** Find minimum field value under `-Mf` bignum mode.
- **Key details / integration / risks:** Confirms numeric comparison on field strings with MPFR enabled.

### `sources/base-system/gawk/test/mpfrfield.in`
- **Purpose:** Integer list input for min search.
- **Key details / integration / risks:** Includes repeated values and zero.

### `sources/base-system/gawk/test/mpfrfield.ok`
- **Purpose:** Expected `min 0`.
- **Key details / integration / risks:** Verifies proper aggregation.

### `sources/base-system/gawk/test/mpfrieee.awk`
- **Purpose:** Halves tiny double repeatedly until underflow to zero.
- **Key details / integration / risks:** Checks IEEE-754 subnormal progression formatting.

### `sources/base-system/gawk/test/mpfrieee.ok`
- **Purpose:** Expected subnormal sequence ending at minimum denormal.
- **Key details / integration / risks:** Sensitive to platform FP semantics/formatting.

### `sources/base-system/gawk/test/mpfrmemok1.awk`
- **Purpose:** Minimal `-M` profiling memory-safety regression.
- **Key details / integration / risks:** Constructs very large hex constant; no logic besides allocation path.

### `sources/base-system/gawk/test/mpfrmemok1.ok`
- **Purpose:** Expected profile report snippet.
- **Key details / integration / risks:** Integration with profiling output format; fragile if profiler formatting changes.

### `sources/base-system/gawk/test/mpfrnegzero.awk`
- **Purpose:** Verifies signed zero and `atan2` quadrant behavior.
- **Key details / integration / risks:** Exercises distinction between `+0`/`-0` in MPFR/double interop.

### `sources/base-system/gawk/test/mpfrnegzero.ok`
- **Purpose:** Expected signed-zero formatting and angle outputs.
- **Key details / integration / risks:** Sensitive to math library and format rounding conventions.

### `sources/base-system/gawk/test/mpfrnegzero2.awk`
- **Purpose:** Prints unary minus of uninitialized variable.
- **Key details / integration / risks:** Ensures uninitialized numeric default coerces to signed zero.

### `sources/base-system/gawk/test/mpfrnegzero2.ok`
- **Purpose:** Expected `-0.000000`.
- **Key details / integration / risks:** Confirms sign preservation in formatting.

### `sources/base-system/gawk/test/mpfrnonum.awk`
- **Purpose:** Truthiness check for nonnumeric strings/values.
- **Key details / integration / risks:** Regression for coercion where `"+"` and `"-"` should still be true strings.

### `sources/base-system/gawk/test/mpfrnonum.in`
- **Purpose:** Inputs `+`, `-`, `1`.
- **Key details / integration / risks:** Covers nonnumeric and numeric-ish cases.

### `sources/base-system/gawk/test/mpfrnonum.ok`
- **Purpose:** Expected print for all three inputs.
- **Key details / integration / risks:** Validates boolean evaluation semantics.

### `sources/base-system/gawk/test/mpfrnr.awk`
- **Purpose:** Tests large assignments to `NR`/`FNR` near/over integer limits.
- **Key details / integration / risks:** Checks counter arithmetic in big-number mode.

### `sources/base-system/gawk/test/mpfrnr.in`
- **Purpose:** Three-line input for counter increments.
- **Key details / integration / risks:** Minimal data to verify +3 delta.

### `sources/base-system/gawk/test/mpfrnr.ok`
- **Purpose:** Expected large counters and deltas.
- **Key details / integration / risks:** Ensures no overflow truncation.

### `sources/base-system/gawk/test/mpfrrem.awk`
- **Purpose:** Remainder `%` semantics across sign combinations and int/float paths.
- **Key details / integration / risks:** Confirms sign-of-dividend rule and fractional remainder behavior.

### `sources/base-system/gawk/test/mpfrrem.ok`
- **Purpose:** Expected formatted remainder table.
- **Key details / integration / risks:** Good oracle for modulus semantics consistency.

### `sources/base-system/gawk/test/mpfrrnd.awk`
- **Purpose:** Tests `ROUNDMODE` effects on formatted output.
- **Key details / integration / risks:** Covers positive/negative value under modes `N/U/D/Z`.

### `sources/base-system/gawk/test/mpfrrnd.ok`
- **Purpose:** Expected rounded outputs by mode.
- **Key details / integration / risks:** Detects rounding policy regressions.

### `sources/base-system/gawk/test/mpfrrndeval.awk`
- **Purpose:** Checks that rounding/format changes affect literals and variables consistently (and no stale caching).
- **Key details / integration / risks:** Interacts with `OFMT`, `CONVFMT`, `printf`, and `ROUNDMODE`.

### `sources/base-system/gawk/test/mpfrrndeval.ok`
- **Purpose:** Expected outputs for each formatting/rounding scenario.
- **Key details / integration / risks:** Regression guard for conversion cache bugs.

### `sources/base-system/gawk/test/mpfrsort.awk`
- **Purpose:** Numeric sort with special values using `PROCINFO["sorted_in"] = "@val_num_asc"`.
- **Key details / integration / risks:** Validates ordering of infinities, signed zero, and NaN labels.

### `sources/base-system/gawk/test/mpfrsort.ok`
- **Purpose:** Expected sorted order.
- **Key details / integration / risks:** Ordering of NaN strings is implementation-sensitive area under test harness assumptions.

### `sources/base-system/gawk/test/mpfrsqrt.awk`
- **Purpose:** Historical bignum `sqrt()` regression reproducer with fallback integer-division Newton method.
- **Key details / integration / risks:** Depends on `@load "intdiv"` and version-gated fallback; checks builtin vs manual root equivalence.

### `sources/base-system/gawk/test/mpfrsqrt.ok`
- **Purpose:** Expected identical exact roots from builtin and manual method.
- **Key details / integration / risks:** Ensures fixed precision bug does not regress.

### `sources/base-system/gawk/test/mpfrstrtonum.awk`
- **Purpose:** Distinguishes numeric coercion (`+0`) from `strtonum()` on leading-zero string.
- **Key details / integration / risks:** Confirms `strtonum("011")` octal interpretation vs decimal coercion path.

### `sources/base-system/gawk/test/mpfrstrtonum.ok`
- **Purpose:** Expected `11` then `9`.
- **Key details / integration / risks:** Regression check for conversion rules.

### `sources/base-system/gawk/test/mpfruplus.ok`
- **Purpose:** Expected outputs for unary plus behavior test (script not in this manifest slice).
- **Key details / integration / risks:** Serves as golden file for external command/script.

### `sources/base-system/gawk/test/mpgforcenum.awk`
- **Purpose:** Ensures strnum becomes plain string after forced numeric conversion path.
- **Key details / integration / risks:** Uses `split`-created value and `typeof()`; targets type-tag transitions.

### `sources/base-system/gawk/test/mpgforcenum.ok`
- **Purpose:** Expected output `string`.
- **Key details / integration / risks:** Verifies type normalization behavior.

### `sources/base-system/gawk/test/mtchi18n.awk`
- **Purpose:** Tests `match("", " *")` behavior in i18n-related path.
- **Key details / integration / risks:** Simple expression meant to reproduce locale/regex edge behavior.

### `sources/base-system/gawk/test/mtchi18n.in`
- **Purpose:** Blank-line input fixture.
- **Key details / integration / risks:** Produces two records in default setup.

### `sources/base-system/gawk/test/mtchi18n.ok`
- **Purpose:** Expected two lines with `1`.
- **Key details / integration / risks:** Confirms empty-string match location semantics.

### `sources/base-system/gawk/test/mtchi18n2.awk`
- **Purpose:** Unicode regex/match index-length test around U+202F and capturing groups.
- **Key details / integration / risks:** Uses `match(..., m)` with `m[i,"start"/"length"]`; sensitive to multibyte indexing semantics.

### `sources/base-system/gawk/test/mtchi18n2.ok`
- **Purpose:** Expected `RSTART/RLENGTH` and subgroup offsets.
- **Key details / integration / risks:** Oracle for UTF-8 character-count logic (not byte-count).

### `sources/base-system/gawk/test/muldimposix.awk`
- **Purpose:** Attempts multidimensional array syntax in strict mode context.
- **Key details / integration / risks:** Intended to fail under POSIX compatibility.

### `sources/base-system/gawk/test/muldimposix.ok`
- **Purpose:** Expected fatal extension error and exit code.
- **Key details / integration / risks:** Confirms compliance enforcement.

### `sources/base-system/gawk/test/nasty.awk`
- **Purpose:** Classic bug reproducer: mutate `a` inside `f()` during `a = a "\n" f()` concatenation.
- **Key details / integration / risks:** Regression for temporary/string-buffer lifetime and evaluation order.

### `sources/base-system/gawk/test/nasty.ok`
- **Purpose:** Expected original long `a` line then `X` line.
- **Key details / integration / risks:** Confirms concat operand snapshot semantics remain stable despite side effects.

### `sources/base-system/gawk/test/nasty2.awk`
- **Purpose:** Variant of `nasty` using `printf` argument evaluation plus side-effecting function.
- **Key details / integration / risks:** Tests whether formatted argument list isolates pre-/post-mutation values correctly.

### `sources/base-system/gawk/test/nasty2.ok`
- **Purpose:** Expected first line with old `a` and `X`, second line with mutated expanded `a`.
- **Key details / integration / risks:** Captures evaluation-order and argument materialization guarantees.

### `sources/base-system/gawk/test/nastyparm.awk`
- **Purpose:** Extensive function-argument edge cases for scalar/array passing and side-effect expressions.
- **Key details / integration / risks:** Exercises aliasing, `split` side effects, length/array context, and fatal array-as-scalar diagnostics.

### `sources/base-system/gawk/test/nastyparm.ok`
- **Purpose:** Expected mixed outputs plus final fatal error.
- **Key details / integration / risks:** Verifies both normal semantics and correct failure mode.

### `sources/base-system/gawk/test/negexp.awk`
- **Purpose:** Negative exponent computation (`10^a` where `a=-2`).
- **Key details / integration / risks:** Basic arithmetic/coercion check.

### `sources/base-system/gawk/test/negexp.ok`
- **Purpose:** Expected `0.01`.
- **Key details / integration / risks:** Simple numeric correctness oracle.

### `sources/base-system/gawk/test/negrange.awk`
- **Purpose:** Splits text on regex with leading `-` in bracket expression.
- **Key details / integration / risks:** Validates correct interpretation of negated character class containing `-`.

### `sources/base-system/gawk/test/negrange.ok`
- **Purpose:** Expected split fields including `1-2` intact.
- **Key details / integration / risks:** Catches regex class parsing regressions.

### `sources/base-system/gawk/test/negtime.awk`
- **Purpose:** Pre-epoch date handling via `mktime` + `strftime`.
- **Key details / integration / risks:** Timezone-dependent unless harness fixes TZ (expected shows GMT).

### `sources/base-system/gawk/test/negtime.ok`
- **Purpose:** Expected formatted 1959 timestamp.
- **Key details / integration / risks:** Sensitive to locale/TZ; integration relies on controlled test env.

### `sources/base-system/gawk/test/nested.awk`
- **Purpose:** Regression for nested block behavior with `split` and variable persistence when counter increments exist.
- **Key details / integration / risks:** Includes original bug report context; core check is `sws[1]` and `a` both print.

### `sources/base-system/gawk/test/nested.in`
- **Purpose:** Single tokenized input (`a_b`).
- **Key details / integration / risks:** Minimal reproducer.

### `sources/base-system/gawk/test/nested.ok`
- **Purpose:** Expected two lines `a` and `a`.
- **Key details / integration / risks:** Confirms no regression in nested execution scope.

### `sources/base-system/gawk/test/next.ok`
- **Purpose:** Expected fatal diagnostics for illegal `next` in `BEGIN/END/BEGINFILE/ENDFILE`.
- **Key details / integration / risks:** Golden stderr for control-flow restrictions.

### `sources/base-system/gawk/test/next.sh`
- **Purpose:** Driver script invoking legal and illegal `next` usages.
- **Key details / integration / risks:** Requires `AWK` env var; combines non-fatal and fatal paths in one harness.

### `sources/base-system/gawk/test/nfldstr.awk`
- **Purpose:** Field/string numeric truthiness regression around `$1==0`, `$0="0"`, and assignment chain.
- **Key details / integration / risks:** Ensures `"0"` handling does not incorrectly trigger boolean false in these contexts.

### `sources/base-system/gawk/test/nfldstr.in`
- **Purpose:** Empty input fixture.
- **Key details / integration / risks:** Still executes default rule once per empty record behavior in harness context.

### `sources/base-system/gawk/test/nfldstr.ok`
- **Purpose:** Empty expected output.
- **Key details / integration / risks:** Any printed “bug” string indicates regression.

### `sources/base-system/gawk/test/nfloop.awk`
- **Purpose:** Sets `NF` larger and fills new fields in loop.
- **Key details / integration / risks:** Tests field expansion and reconstruction of `$0`.

### `sources/base-system/gawk/test/nfloop.ok`
- **Purpose:** Expected expanded record with `_` fields.
- **Key details / integration / risks:** Confirms correct dynamic field creation.

### `sources/base-system/gawk/test/nfneg.awk`
- **Purpose:** Attempts `NF -= 2` from default state.
- **Key details / integration / risks:** Should fail on negative `NF` assignment.

### `sources/base-system/gawk/test/nfneg.ok`
- **Purpose:** Expected fatal “NF set to negative value”.
- **Key details / integration / risks:** Ensures runtime guard and exit code.

### `sources/base-system/gawk/test/nfset.awk`
- **Purpose:** Forces `NF = 5` on each record and prints.
- **Key details / integration / risks:** Validates truncation/padding behavior across varying input widths.

### `sources/base-system/gawk/test/nfset.in`
- **Purpose:** Records with different initial field counts.
- **Key details / integration / risks:** Coverage for shorter/equal/longer-than-target `NF`.

### `sources/base-system/gawk/test/nfset.ok`
- **Purpose:** Expected normalized 5-field outputs.
- **Key details / integration / risks:** Checks exact spacing/padding semantics.

### `sources/base-system/gawk/test/nlfldsep.awk`
- **Purpose:** Sets `RS="A"` and prints `NF` plus fields per record.
- **Key details / integration / risks:** Exercises interaction of custom record separator with default field splitting.

### `sources/base-system/gawk/test/nlfldsep.in`
- **Purpose:** Text containing `A` separators and newlines.
- **Key details / integration / risks:** Crafted for multiple records and varied field counts.

### `sources/base-system/gawk/test/nlfldsep.ok`
- **Purpose:** Expected per-record field decomposition.
- **Key details / integration / risks:** Validates record/field parser integration.

### `sources/base-system/gawk/test/nlinstr.awk`
- **Purpose:** Paragraph mode (`RS=""`) test: check if record starts with `@`.
- **Key details / integration / risks:** Ensures multiline record regex anchor behavior.

### `sources/base-system/gawk/test/nlinstr.in`
- **Purpose:** Two-line paragraph with second line starting `@`.
- **Key details / integration / risks:** Leading char is not `@`, so expected “ok”.

### `sources/base-system/gawk/test/nlinstr.ok`
- **Purpose:** Expected output `ok`.
- **Key details / integration / risks:** Detects incorrect multiline `^` matching.

### `sources/base-system/gawk/test/nlstrina.awk`
- **Purpose:** Regression for empty-string array index behavior (`v=""`, `ta[v]++`, membership/iteration).
- **Key details / integration / risks:** Ensures empty key is treated as valid associative index.

### `sources/base-system/gawk/test/nlstrina.ok`
- **Purpose:** Expected prints showing key `""` exists and increments.
- **Key details / integration / risks:** Catches empty-key hashing/iteration bugs.

### `sources/base-system/gawk/test/nlstringtest-nogettext.ok`
- **Purpose:** Expected output when translations are unavailable (fallback English strings).
- **Key details / integration / risks:** Companion oracle for no-gettext environment.

### `sources/base-system/gawk/test/nlstringtest.awk`
- **Purpose:** i18n test using `TEXTDOMAIN`, `bindtextdomain`, `_`, and `dcngettext`.
- **Key details / integration / risks:** Depends on external locale/catalog path (`ARGV[1]`); tests plural forms and positional format substitutions.

### `sources/base-system/gawk/test/nlstringtest.ok`
- **Purpose:** Expected translated French output.
- **Key details / integration / risks:** Locale/catalog-dependent; validates gettext integration and argument reordering.

### `sources/base-system/gawk/test/nlstringtest.po`
- **Purpose:** Translation catalog source used for `nlstringtest`.
- **Key details / integration / risks:** Defines plural rules and `%2$s/%1$s` reordering; integration requires compilation to `.mo`.

### `sources/base-system/gawk/test/noeffect.awk`
- **Purpose:** Collection of no-op statements to validate lint warnings vs allowed side-effect expressions.
- **Key details / integration / risks:** Distinguishes expressions that should warn from those intentionally side-effectful.

### `sources/base-system/gawk/test/noeffect.ok`
- **Purpose:** Expected warning set for no-effect statements and uninitialized `s`.
- **Key details / integration / risks:** Diagnostic text/line numbers are part of regression contract.

### `sources/base-system/gawk/test/nofile.ok`
- **Purpose:** Expected fatal error for missing input file.
- **Key details / integration / risks:** CLI error-path golden output with exit code `2`.

### `sources/base-system/gawk/test/nofmtch.awk`
- **Purpose:** `printf "%3\n"` malformed format specifier test.
- **Key details / integration / risks:** Verifies warning emission and raw output behavior.

### `sources/base-system/gawk/test/nofmtch.ok`
- **Purpose:** Expected warning plus literal `%3` output.
- **Key details / integration / risks:** Confirms parser/formatter diagnostics for incomplete format control.

### `sources/base-system/gawk/test/noloop1.awk`
- **Purpose:** Historical infinite-loop reproducer in `sub()` with complex regex.
- **Key details / integration / risks:** Should terminate cleanly; no print output expected.

### `sources/base-system/gawk/test/noloop1.in`
- **Purpose:** Problematic input string with nested apostrophes.
- **Key details / integration / risks:** Specifically crafted to trigger prior looping bug.

### `sources/base-system/gawk/test/noloop1.ok`
- **Purpose:** Empty expected output for `noloop1.awk`.
- **Key details / integration / risks:** Primary pass criterion is completion (no hang) with no output.

