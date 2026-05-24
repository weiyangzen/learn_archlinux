# Research: sources/base-system/gawk/test/ar2fn_unxptyp_aref.awk

Source group: `group-002177-96337eb46386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/test/Maketests`
Purpose: auto-generated test harness (`Gentests`) defining per-test make targets.  
Key symbols/config: `AWKPATH="$(srcdir)"`, `$(AWK)`, `$(CMP)`, optional `GAWKLOCALE`, mode flags (`--posix`, `--lint`, `--csv`, `-M`, etc.), and `EXIT CODE: $?` capture.  
Deps/integration: orchestrates all `.awk/.in/.ok` files; leaves `_testname` on mismatch.  
Risks/study: huge matrix is brittle to locale/shell/feature drift; many tests are platform-conditional (`$(ZOS_FAIL)`, locale-sensitive, MPFR-variant `.ok`).

### `sources/base-system/gawk/test/README`
Purpose: test-suite conventions and failure workflow.  
Key symbols/config: naming contract (`foo.awk`, `foo.in`, `foo.ok`, runtime `_foo`).  
Deps/integration: documentation backing `Maketests` behavior.  
Risks/study: notes known hang for `pty1` without ptys; emphasizes bug-report path.

### `sources/base-system/gawk/test/aadelete1.awk`
Purpose: validate array-of-arrays deletion semantics and aliasing through function params.  
Key symbols/config: `delete a[1][1]`, `delete a`, `f(c,b)` where `b` aliases `a[1]`.  
Deps/integration: executed by `aadelete1` target, compared to `.ok`.  
Risks/study: regression-prone area for typed/untyped array element state after delete/recreate.

### `sources/base-system/gawk/test/aadelete1.ok`
Purpose: golden output for nested delete behavior.  
Deps/integration: confirms no fatal after reassigning `a[1][1]` post-`delete a`.  
Risks/study: captures subtle length/type transitions.

### `sources/base-system/gawk/test/aadelete2.awk`
Purpose: negative test for illegal scalar-context use when deleting through nested array reference.  
Key symbols/config: `delete arr[s[1]][1]`.  
Deps/integration: expected to fail fatally.  
Risks/study: enforces strict type/context checks in array subscripting.

### `sources/base-system/gawk/test/aadelete2.ok`
Purpose: expected fatal diagnostics + `EXIT CODE: 2`.  
Deps/integration: validates exact failure mode.  
Risks/study: message text changes can cause false failures.

### `sources/base-system/gawk/test/aarray1.awk`
Purpose: exercise multidimensional arrays, deletion, summation, and pass-by-reference mutation.  
Key symbols/config: `a[i][j]`, mixed scalar/array elements, `length(a[1])`, `f(x)` modifying `x[1]`.  
Deps/integration: behavioral coverage for nested arrays and function aliasing.  
Risks/study: mixed-type element reuse (`a[2]` scalar then array) is historically fragile.

### `sources/base-system/gawk/test/aarray1.ok`
Purpose: expected sums, element traversal, and mutation result (`1001`).  
Deps/integration: confirms pass-by-reference and nested iteration semantics.

### `sources/base-system/gawk/test/aasort.awk`
Purpose: test `asort` on nested arrays under `IGNORECASE` and destination-array form.  
Key symbols/config: `asort(src[,dst])`, `b[IGNORECASE]`.  
Deps/integration: validates collation order and copy semantics.  
Risks/study: locale/casefold ordering differences can surface.

### `sources/base-system/gawk/test/aasort.ok`
Purpose: expected sorted value order for case-sensitive/insensitive runs and destination array.

### `sources/base-system/gawk/test/aasorti.awk`
Purpose: test `asorti` index sorting for assoc arrays with case toggles and top-level array-of-arrays.  
Key symbols/config: `asorti(b[IGNORECASE])`, `asorti(b)`.  
Deps/integration: checks index ordering and nested-key handling.

### `sources/base-system/gawk/test/aasorti.ok`
Purpose: expected sorted index outputs and final top-level keys (`0`,`1`).

### `sources/base-system/gawk/test/addcomma.awk`
Purpose: formatting helper test (thousands separators + 2 decimals).  
Key symbols/config: recursive sign handling, `sprintf("%.2f", x)`, regex `sub` loop.  
Deps/integration: classic string/regex numeric formatting behavior check.  
Risks/study: locale-independent comma insertion logic may conflict with LC numeric expectations.

### `sources/base-system/gawk/test/addcomma.in`
Purpose: numeric fixture set (positive/negative/integer/float edge forms).

### `sources/base-system/gawk/test/addcomma.ok`
Purpose: expected aligned formatted numbers.

### `sources/base-system/gawk/test/anchgsub.awk`
Purpose: verify anchored `gsub` removal of leading whitespace.  
Key symbols/config: `gsub(/^[ \t]*/, "", $0)`.

### `sources/base-system/gawk/test/anchgsub.in`
Purpose: single line with leading spaces/tabs.

### `sources/base-system/gawk/test/anchgsub.ok`
Purpose: trimmed expected output.

### `sources/base-system/gawk/test/anchor.awk`
Purpose: test `^`/`$` anchoring with paragraph mode (`RS=""`).  
Key symbols/config: multiple anchored regex checks per record.  
Risks/study: multiline/paragraph anchor semantics are easy to regress.

### `sources/base-system/gawk/test/anchor.in`
Purpose: 3-line paragraph fixture.

### `sources/base-system/gawk/test/anchor.ok`
Purpose: all checks expected `ok`.

### `sources/base-system/gawk/test/apiterm.awk`
Purpose: extension API string termination sanity check via `filefuncs` `chdir()`.  
Key symbols/config: `@load "filefuncs"`, `ERRNO`.  
Deps/integration: validates extension API returns safe field strings.

### `sources/base-system/gawk/test/apiterm.in`
Purpose: directory token fixture.

### `sources/base-system/gawk/test/apiterm.ok`
Purpose: expected `chdir` success and empty `ERRNO`.

### `sources/base-system/gawk/test/ar2fn_elnew_sc.awk`
Purpose: ensure scalar-context use of array-typed param element is fatal.  
Key symbols/config: `f(a[10])`, bare `y` expression.

### `sources/base-system/gawk/test/ar2fn_elnew_sc.ok`
Purpose: expected fatal for `y (from a["10"])` scalar-context misuse.

### `sources/base-system/gawk/test/ar2fn_elnew_sc2.awk`
Purpose: similar scalar-context fatal but at caller (`a[10]` bare expression after function).  

### `sources/base-system/gawk/test/ar2fn_elnew_sc2.ok`
Purpose: expected fatal on `a["10"]` scalar-context use.

### `sources/base-system/gawk/test/ar2fn_fmod.awk`
Purpose: verify deleting global array inside callee affects type state while param remains unassigned.  
Key symbols/config: `delete a`, `typeof(a)`, `typeof(y)`, bare `x` in `g`.

### `sources/base-system/gawk/test/ar2fn_fmod.ok`
Purpose: expected `array` then `unassigned`.

### `sources/base-system/gawk/test/ar2fn_unxptyp_aref.awk`
Purpose: test `untyped`/empty behavior of array element reference after global delete.  
Key symbols/config: `typeof(y)`, `print y`, passing to `g`.

### `sources/base-system/gawk/test/ar2fn_unxptyp_aref.ok`
Purpose: expected `untyped` and empty prints.

### `sources/base-system/gawk/test/ar2fn_unxptyp_val.awk`
Purpose: validate type transitions when passing deleted array elements as params in two cases.  
Key symbols/config: `delete a1[10]`, `f1(a1[10])`, `f2(a2[10])`.

### `sources/base-system/gawk/test/ar2fn_unxptyp_val.ok`
Purpose: expected `array` / `unassigned` pairs.

### `sources/base-system/gawk/test/argarray.awk`
Purpose: check `ARGC/ARGV/ENVIRON/FILENAME` behavior in `BEGIN` and main loop.  
Key symbols/config: prints argument list and file context.

### `sources/base-system/gawk/test/argarray.in`
Purpose: simple input file for filename transitions.

### `sources/base-system/gawk/test/argarray.ok`
Purpose: expected argument enumeration and file-name state sequence.

### `sources/base-system/gawk/test/argcasfile.awk`
Purpose: print `ARGV` each record to test treating `ARGV` assignments as file specs.  

### `sources/base-system/gawk/test/argcasfile.in`
Purpose: multi-line input fixture.

### `sources/base-system/gawk/test/argcasfile.ok`
Purpose: expected repeated `ARGV` dump showing command-line mutation effects.

### `sources/base-system/gawk/test/argtest.awk`
Purpose: straightforward `ARGV` dump in `BEGIN`.

### `sources/base-system/gawk/test/argtest.ok`
Purpose: expected option/arg ordering.

### `sources/base-system/gawk/test/arrayind1.awk`
Purpose: large real-world repro for associative index typing/collision and ordering logic.  
Key symbols/config: pedigree recoding, mixed numeric-like string IDs, deep associative maps.  
Deps/integration: stress test for subscript preservation and generation logic.  
Risks/study: high complexity; comments flag a historically “guilty line” around index representation.

### `sources/base-system/gawk/test/arrayind1.in`
Purpose: minimal pedigree dataset reproducer.

### `sources/base-system/gawk/test/arrayind1.ok`
Purpose: expected recoded output proving stable string-like IDs and dependency ordering.

### `sources/base-system/gawk/test/arrayind2.awk`
Purpose: assert `split()` result subscript remains `strnum` when used as key.  
Key symbols/config: `typeof(f[1])` before/after `pos[f[1]] = 1`.

### `sources/base-system/gawk/test/arrayind2.ok`
Purpose: both outputs must be `strnum`.

### `sources/base-system/gawk/test/arrayind3.awk`
Purpose: ensure `x != 0` comparisons don’t destroy original string representation of numeric-looking keys.  
Key symbols/config: `pos["000007..."]`, later checks both numeric and exact-string subscripts.

### `sources/base-system/gawk/test/arrayind3.ok`
Purpose: confirms only exact original string key is populated.

### `sources/base-system/gawk/test/arrayparm.awk`
Purpose: negative test: loop variable/parameter alias mishandling causing array-to-scalar misuse.  

### `sources/base-system/gawk/test/arrayparm.ok`
Purpose: expected fatal on parameter `i (from foo)` scalar context.

### `sources/base-system/gawk/test/arrayprm2.awk`
Purpose: regression test for `split("x", baz)` where `baz` is function parameter expected to become array.  

### `sources/base-system/gawk/test/arrayprm2.ok`
Purpose: empty output means no crash/fatal (fixed behavior).

### `sources/base-system/gawk/test/arrayprm3.awk`
Purpose: regression for param alias persistence through nested calls (`bar(a); print "" in a`).  

### `sources/base-system/gawk/test/arrayprm3.ok`
Purpose: expects `1`, proving array identity retained.

### `sources/base-system/gawk/test/arrayref.awk`
Purpose: verify array pass-by-reference across chained functions.  

### `sources/base-system/gawk/test/arrayref.ok`
Purpose: both arrays receive `bar[1]=1`.

### `sources/base-system/gawk/test/arraysort.awk`
Purpose: broad `asort`/`PROCINFO["sorted_in"]` behavior matrix (value/index/string/number order).  
Key symbols/config: sort orders `@unsorted`, `@ind_*`, `@val_*`; mixed keys (`"x"`, numeric-like strings, blanks).  
Risks/study: coercion order and maybe-num handling are subtle and runtime-dependent.

### `sources/base-system/gawk/test/arraysort.ok`
Purpose: full expected ordering across seven subtests.

### `sources/base-system/gawk/test/arraysort2.awk`
Purpose: regression preventing core dump under malformed index variable (`b[IGi]`).  
Key symbols/config: intentionally odd print index, repeated values.

### `sources/base-system/gawk/test/arraysort2.ok`
Purpose: expected empty strings for broken index path plus valid destination `asort` output.

### `sources/base-system/gawk/test/arraytype-mpfr.ok`
Purpose: MPFR-specific expected `typeof(..., meta)` array subtype sequence (`str/null` variants).

### `sources/base-system/gawk/test/arraytype.awk`
Purpose: test undocumented `typeof(array, meta)` second arg (`meta["array_type"]`).  
Key symbols/config: toggles keys (`0`, `"fubar"`, `-2`, `2`) and deletions.

### `sources/base-system/gawk/test/arraytype.ok`
Purpose: expected subtype transitions (`cint/str/int/null`).

### `sources/base-system/gawk/test/arrdbg.awk`
Purpose: helper for debugger array subtype dumps across key forms and maybe-num cases.  
Key symbols/config: `adump`, `okfile`, `mpfr_okfile`, `check()`.

### `sources/base-system/gawk/test/arrymem1.awk`
Purpose: historical core-dump regression around nested function array creation and global/local interaction.  
Key symbols/config: `f1(Procs,b)` then `f2()` mutating global `b`.

### `sources/base-system/gawk/test/arrymem1.ok`
Purpose: confirms no crash; prints `test` and `b[""]` entry.

### `sources/base-system/gawk/test/arryref2.awk`
Purpose: confirm local param and global array writes coexist predictably.  

### `sources/base-system/gawk/test/arryref2.ok`
Purpose: expected merged keys from local/global paths.

### `sources/base-system/gawk/test/arryref3.awk`
Purpose: negative test assigning scalar to array param alias (`c = 12`).  

### `sources/base-system/gawk/test/arryref3.ok`
Purpose: expected fatal array-in-scalar-context chain trace.

### `sources/base-system/gawk/test/arryref4.awk`
Purpose: negative test where global set scalar, param used as array.  

### `sources/base-system/gawk/test/arryref4.ok`
Purpose: expected fatal “scalar parameter `b` as array”.

### `sources/base-system/gawk/test/arryref5.awk`
Purpose: inverse ordering of previous test to validate conflict detection.  

### `sources/base-system/gawk/test/arryref5.ok`
Purpose: expected fatal “array `a` in scalar context”.

### `sources/base-system/gawk/test/arynasty.awk`
Purpose: ensure array key stringification (`CONVFMT` changes) does not retroactively alter stored key text.  

### `sources/base-system/gawk/test/arynasty.ok`
Purpose: key remains `12.153`.

### `sources/base-system/gawk/test/arynocls.awk`
Purpose: historical internal-error repro mixing `getline`, delete, and repeated file reads.  
Key symbols/config: `sub1/sub2/sub3`, `INPUT` variable for external file path.

### `sources/base-system/gawk/test/arynocls.in`
Purpose: numeric table fixture.

### `sources/base-system/gawk/test/arynocls.ok`
Purpose: empty output; pass criterion is “no crash/hang”.

### `sources/base-system/gawk/test/aryprm1.awk`
Purpose: negative test assigning scalar to array param (`a = 5`) after `in` check.  

### `sources/base-system/gawk/test/aryprm1.ok`
Purpose: expected fatal scalar-context misuse.

### `sources/base-system/gawk/test/aryprm2.awk`
Purpose: negative test `delete a; a *= 5` on array param.

### `sources/base-system/gawk/test/aryprm2.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/aryprm3.awk`
Purpose: negative test comparing array param as scalar (`if (a == 0)`).  

### `sources/base-system/gawk/test/aryprm3.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/aryprm4.awk`
Purpose: verify scalar assignment through param forces caller var scalar; later array use fails.

### `sources/base-system/gawk/test/aryprm4.ok`
Purpose: expected fatal using scalar `a` as array.

### `sources/base-system/gawk/test/aryprm5.awk`
Purpose: negative self-assignment via array slot (`x[1] = x`) when param scalar.

### `sources/base-system/gawk/test/aryprm5.ok`
Purpose: expected fatal scalar param as array.

### `sources/base-system/gawk/test/aryprm6.awk`
Purpose: similar scalar-param-as-array failure with extra bare global reference.

### `sources/base-system/gawk/test/aryprm6.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/aryprm7.awk`
Purpose: aliasing same argument in two params; second used as array but scalar-typed path.  

### `sources/base-system/gawk/test/aryprm7.ok`
Purpose: expected fatal for `y`.

### `sources/base-system/gawk/test/aryprm8.awk`
Purpose: deep alias rewrite consistency when same array passes through multiple params/functions.  
Key symbols/config: `g(a,a)` -> `h(b,c,d)` overwrites.

### `sources/base-system/gawk/test/aryprm8.ok`
Purpose: expected rewritten values (`2 2` twice).

### `sources/base-system/gawk/test/aryprm9.awk`
Purpose: stress optional/extra args and local scalar initialization for stability/memory safety.

### `sources/base-system/gawk/test/aryprm9.ok`
Purpose: empty output indicates no crash.

### `sources/base-system/gawk/test/arysubnm.awk`
Purpose: simple array subscript numeric comparison sanity.

### `sources/base-system/gawk/test/arysubnm.ok`
Purpose: expected truth output `1`.

### `sources/base-system/gawk/test/aryunasgn.awk`
Purpose: behavior of uninitialized subscripts (`""` vs `0`) and comparisons in arrays.  
Risks/study: documents surprising truthiness/equality corner (`i==0` true for null key).

### `sources/base-system/gawk/test/aryunasgn.ok`
Purpose: expected outputs for null-key and `0` lookup behavior.

### `sources/base-system/gawk/test/asgext.awk`
Purpose: field assignment extension behavior with short/long records.

### `sources/base-system/gawk/test/asgext.in`
Purpose: varied record-length fixture.

### `sources/base-system/gawk/test/asgext.ok`
Purpose: expected `$4` assignment effects and record reconstruction.

### `sources/base-system/gawk/test/asort.awk`
Purpose: `asort` baseline ordering with `IGNORECASE` toggles.

### `sources/base-system/gawk/test/asort.ok`
Purpose: expected case-sensitive vs insensitive value order.

### `sources/base-system/gawk/test/asortbool.awk`
Purpose: test `@val_type_asc` ordering across number, bool, string, array.  
Key symbols/config: `mkbool`, `typeof`, `isarray`.

### `sources/base-system/gawk/test/asortbool.ok`
Purpose: expected type-priority sort order.

### `sources/base-system/gawk/test/asorti.awk`
Purpose: `asorti` baseline index ordering with case toggles.

### `sources/base-system/gawk/test/asorti.ok`
Purpose: expected sorted keys.

### `sources/base-system/gawk/test/asortsymtab-mpfr.ok`
Purpose: MPFR-specific expected index order from `SYMTAB/FUNCTAB` sorting.

### `sources/base-system/gawk/test/asortsymtab.awk`
Purpose: sort builtin symbol tables and print resulting indices.

### `sources/base-system/gawk/test/asortsymtab.ok`
Purpose: expected contiguous indices for sorted `SYMTAB` then `FUNCTAB`.

### `sources/base-system/gawk/test/assignnumfield.awk`
Purpose: set `$0` to incrementing numeric values and print implicit true rule.

### `sources/base-system/gawk/test/assignnumfield.in`
Purpose: repeated multi-field records.

### `sources/base-system/gawk/test/assignnumfield.ok`
Purpose: expected `1..5`.

### `sources/base-system/gawk/test/assignnumfield2.awk`
Purpose: assign numeric to `$0` in `BEGIN`; verify `$1` extraction.

### `sources/base-system/gawk/test/assignnumfield2.ok`
Purpose: expected `1`.

### `sources/base-system/gawk/test/awkpath.ok`
Purpose: expected message proving AWKPATH include resolution.

### `sources/base-system/gawk/test/back89.awk`
Purpose: regex escape warning behavior for invalid `\8`.

### `sources/base-system/gawk/test/back89.in`
Purpose: lines with literal and escaped `8`.

### `sources/base-system/gawk/test/back89.ok`
Purpose: expected warning + match output.

### `sources/base-system/gawk/test/backbigs1.awk`
Purpose: test `\S` class behavior.

### `sources/base-system/gawk/test/backbigs1.in`
Purpose: single non-space char.

### `sources/base-system/gawk/test/backbigs1.ok`
Purpose: expected match output.

### `sources/base-system/gawk/test/backgsub.awk`
Purpose: ensure backslash escaping in `gsub` replacement path.

### `sources/base-system/gawk/test/backgsub.in`
Purpose: backslash-rich string fixture.

### `sources/base-system/gawk/test/backgsub.ok`
Purpose: expected doubled backslashes.

### `sources/base-system/gawk/test/backsmalls1.awk`
Purpose: Unicode whitespace classification with `\s` in regex.

### `sources/base-system/gawk/test/backsmalls1.in`
Purpose: curated Unicode space code points.

### `sources/base-system/gawk/test/backsmalls1.ok`
Purpose: expected matched whitespace lines only.

### `sources/base-system/gawk/test/backsmalls2.awk`
Purpose: quick assertion that multiple `\s` pattern forms match plain space.

### `sources/base-system/gawk/test/backsmalls2.ok`
Purpose: empty output indicates success (`exit 0`).

### `sources/base-system/gawk/test/backw.awk`
Purpose: word-class `\w+` matching.

### `sources/base-system/gawk/test/backw.in`
Purpose: alnum lines.

### `sources/base-system/gawk/test/backw.ok`
Purpose: all lines match.

### `sources/base-system/gawk/test/badargs.ok`
Purpose: golden CLI usage/error text for missing `-f` argument.  
Integration: validates option parser and help output stability.

### `sources/base-system/gawk/test/badassign1.awk`
Purpose: parse-time rejection of assignment to post-increment field expression.

### `sources/base-system/gawk/test/badassign1.ok`
Purpose: expected pinpoint error + exit code 1.

### `sources/base-system/gawk/test/badbuild.awk`
Purpose: parser sanity (`$1 == $2 == $3`) should be syntax error, catching bad parser generation.

### `sources/base-system/gawk/test/badbuild.in`
Purpose: simple trigger input.

### `sources/base-system/gawk/test/badbuild.ok`
Purpose: expected syntax error.

### `sources/base-system/gawk/test/beginfile1.awk`
Purpose: verify `BEGINFILE/ENDFILE` semantics, `ERRNO`, `nextfile` on bad files.  

### `sources/base-system/gawk/test/beginfile1.ok`
Purpose: expected lifecycle events for file/dir/missing file sequence.

### `sources/base-system/gawk/test/beginfile2.in`
Purpose: embedded multi-test program snippets (`#TESTn#`) for shell-driven extraction.

### `sources/base-system/gawk/test/beginfile2.ok`
Purpose: golden combined output across 16 BEGINFILE/ENDFILE/getline/nextfile/exit scenarios.

### `sources/base-system/gawk/test/beginfile2.sh`
Purpose: orchestrator extracting each `#TEST#` block and executing it.  
Key symbols/config: `prog=\`$AWK ' /#TESTx#/, /#TESTy#/' ...\``.  
Risks/study: shell quoting and environment differences can alter behavior.

### `sources/base-system/gawk/test/binmode1.ok`
Purpose: expected output for BINMODE-related test (script not shown here).

### `sources/base-system/gawk/test/callparam.awk`
Purpose: error check for calling non-function variable `b()` within function params.

### `sources/base-system/gawk/test/callparam.ok`
Purpose: expected non-function call error.

### `sources/base-system/gawk/test/case-check.awk`
Purpose: Unicode case-fold correctness matrix under `IGNORECASE=1` (Greek, omega variants, ß/ẞ, DZ digraphs).  
Risks/study: locale/Unicode-table version sensitivity.

### `sources/base-system/gawk/test/case-check.ok`
Purpose: expected “true/false” outcomes for canonical behavior.

### `sources/base-system/gawk/test/case-check.ok2`
Purpose: alternate expected output capturing known differing behavior in one case (`ǆ ~ ǅ`).

### `sources/base-system/gawk/test/charasbytes.awk`
Purpose: byte-oriented regex replacement test with multibyte input.

### `sources/base-system/gawk/test/charasbytes.in`
Purpose: UTF-8 en dash input.

### `sources/base-system/gawk/test/charasbytes.ok`
Purpose: expected `od` hex output after replacement.

### `sources/base-system/gawk/test/check_retest.awk`
Purpose: consistency checker for paired-line equality in retest pipelines.

### `sources/base-system/gawk/test/checknegtime.awk`
Purpose: portable validation helper for negative-time/date command output with BSD/MinGW allowances.

### `sources/base-system/gawk/test/childin.awk`
Purpose: pipeline getline from child (`cat`) and close behavior.

### `sources/base-system/gawk/test/childin.in`
Purpose: input for child `cat`.

### `sources/base-system/gawk/test/childin.ok`
Purpose: expected echoed line.

### `sources/base-system/gawk/test/clobber.awk`
Purpose: regression for self-overwriting file while reading/printing formatted numeric content (historic SIGBUS).  

### `sources/base-system/gawk/test/clobber.ok`
Purpose: expected incremented value only (`000801`).

### `sources/base-system/gawk/test/clos1way.awk`
Purpose: two-way pipe half-close semantics (`close(cmd,"to")` then read remaining output).  

### `sources/base-system/gawk/test/clos1way.ok`
Purpose: sorted alphabet output confirms proper half-close/read.

### `sources/base-system/gawk/test/clos1way2.awk`
Purpose: `fflush`/write behavior after closing write end of two-way pipe.

### `sources/base-system/gawk/test/clos1way2.in`
Purpose: single-record trigger.

### `sources/base-system/gawk/test/clos1way2.ok`
Purpose: expected warning then fatal on write-to-closed descriptor.

### `sources/base-system/gawk/test/clos1way3.awk`
Purpose: fatal check for `print |&` after `close(cmd,"to")`.

### `sources/base-system/gawk/test/clos1way3.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/clos1way4.awk`
Purpose: same as above using `printf |&`.

### `sources/base-system/gawk/test/clos1way4.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/clos1way5.awk`
Purpose: fatal check for read after `close(cmd,"from")`.

### `sources/base-system/gawk/test/clos1way5.ok`
Purpose: expected fatal read-end closure error.

### `sources/base-system/gawk/test/clos1way6.awk`
Purpose: nonfatal descriptor-error path via `PROCINFO[cmd,"NONFATAL"]=1`.

### `sources/base-system/gawk/test/clos1way6.ok`
Purpose: warning + `Bad file descriptor` text, no fatal exit.

### `sources/base-system/gawk/test/close_status.awk`
Purpose: verify `close(pipe)` returns child exit status and preserves out-of-order reap semantics.

### `sources/base-system/gawk/test/close_status.ok`
Purpose: expected statuses (`9`, `0`, then pending `9`).

### `sources/base-system/gawk/test/closebad.awk`
Purpose: `getline`/`close` return values for invalid file paths.

### `sources/base-system/gawk/test/closebad.ok`
Purpose: expected `-1` returns.

### `sources/base-system/gawk/test/clsflnam.awk`
Purpose: closing `FILENAME` input stream misuse behavior.

### `sources/base-system/gawk/test/clsflnam.in`
Purpose: simple 3-line file.

### `sources/base-system/gawk/test/clsflnam.ok`
Purpose: expected close error message.

### `sources/base-system/gawk/test/cmdlinefsbacknl.ok`
Purpose: expected `FS` containing backslash-newline across invocation forms.

### `sources/base-system/gawk/test/cmdlinefsbacknl.sh`
Purpose: shell driver testing command-line `FS` quoting/backslash-newline handling.

### `sources/base-system/gawk/test/cmdlinefsbacknl2.ok`
Purpose: golden output for extended backslash and invalid `\u` handling tests.

### `sources/base-system/gawk/test/cmdlinefsbacknl2.sh`
Purpose: comprehensive quoting/escape regression script (`-F`, `-v`, data var assignment, invalid `\u`, regex behavior).  
Risks/study: locale (`LC_CTYPE`) and shell escaping are major variability points.

### `sources/base-system/gawk/test/colonwarn.awk`
Purpose: warning heuristics for probable typo `[:space:]` vs `[[:space:]]`.

### `sources/base-system/gawk/test/colonwarn.in`
Purpose: sample containing `]`.

### `sources/base-system/gawk/test/colonwarn.ok`
Purpose: expected warning emission and transformed outputs across patterns.

### `sources/base-system/gawk/test/commas.awk`
Purpose: locale thousands-grouping format (`%'d`, `%'f`) check.

### `sources/base-system/gawk/test/commas.ok`
Purpose: expected comma-grouped numeric prints.

### `sources/base-system/gawk/test/compare.awk`
Purpose: truthiness and string/number conditional behavior for ARGV and fields.

### `sources/base-system/gawk/test/compare.in`
Purpose: numeric/string edge records.

### `sources/base-system/gawk/test/compare.ok`
Purpose: expected truthy-path outputs.

### `sources/base-system/gawk/test/compare2.awk`
Purpose: historical comparison semantics regression (`"00"` string vs number 0).  

### `sources/base-system/gawk/test/compare2.ok`
Purpose: expected “OK” message for current intended behavior.

### `sources/base-system/gawk/test/concat1.awk`
Purpose: regression for string concatenation printing `";"` suffix.  

### `sources/base-system/gawk/test/concat1.in`
Purpose: `A..D` fixture.

### `sources/base-system/gawk/test/concat1.ok`
Purpose: expected `Input = X ;` lines.

### `sources/base-system/gawk/test/concat2.awk`
Purpose: scalar concat in function with local initialization.

### `sources/base-system/gawk/test/concat2.ok`
Purpose: repeated `31`.

### `sources/base-system/gawk/test/concat3.awk`
Purpose: concat with uninitialized vars; verify resulting coercions.

### `sources/base-system/gawk/test/concat3.ok`
Purpose: expected `c` and blank line.

### `sources/base-system/gawk/test/concat4.awk`
Purpose: `index()` behavior before/after record concatenation with `getline`.

### `sources/base-system/gawk/test/concat4.in`
Purpose: two-line fixture `foo`/`bar`.

### `sources/base-system/gawk/test/concat4.ok`
Purpose: expected index changes `0` -> `4`.

### `sources/base-system/gawk/test/concat5.awk`
Purpose: numeric-to-string conversion after arithmetic then concatenation.

### `sources/base-system/gawk/test/concat5.ok`
Purpose: expected `1.1a`.

### `sources/base-system/gawk/test/convfmt.awk`
Purpose: dual-valued variable behavior across `CONVFMT` changes.

### `sources/base-system/gawk/test/convfmt.ok`
Purpose: confirms cached string value vs numeric reconversion semantics.

### `sources/base-system/gawk/test/crlf.awk`
Purpose: line-continuation handling in strings/regex literals.

### `sources/base-system/gawk/test/crlf.ok`
Purpose: expected merged-line output and regex match.

### `sources/base-system/gawk/test/csv1.awk`
Purpose: dump CSV parsing into fields under `--csv`.

### `sources/base-system/gawk/test/csv1.in`
Purpose: broad CSV edge cases (quotes, escaped quotes, empties, commas).

### `sources/base-system/gawk/test/csv1.ok`
Purpose: expected parsed fields per input record.

### `sources/base-system/gawk/test/csv2.awk`
Purpose: unit-style `split(..., array)` count expectations for many CSV strings.

### `sources/base-system/gawk/test/csv2.ok`
Purpose: empty means all counts matched.

### `sources/base-system/gawk/test/csv3.awk`
Purpose: multiline CSV record parsing demonstration.

### `sources/base-system/gawk/test/csv3.in`
Purpose: realistic CSV with embedded newlines/quotes/commas.

### `sources/base-system/gawk/test/csv3.ok`
Purpose: expected record/field decomposition.

### `sources/base-system/gawk/test/csvodd.awk`
Purpose: visualize CR/LF and field contents to validate odd CSV line endings and embedded controls.

### `sources/base-system/gawk/test/csvodd.in`
Purpose: pathological CSV scenarios.

### `sources/base-system/gawk/test/csvodd.ok`
Purpose: expected normalized display with visible `\r/\n`.

### `sources/base-system/gawk/test/datanonl.awk`
Purpose: ensure regex matching works when input lacks trailing newline.

### `sources/base-system/gawk/test/datanonl.in`
Purpose: single no-EOL email-like line.

### `sources/base-system/gawk/test/datanonl.ok`
Purpose: line still matches/prints.

### `sources/base-system/gawk/test/dbugarray1.awk`
Purpose: debugger array print test (`print a`, `print @a`, nested arrays).

### `sources/base-system/gawk/test/dbugarray1.in`
Purpose: debugger command script.

### `sources/base-system/gawk/test/dbugarray1.ok`
Purpose: expected debugger session transcript.

### `sources/base-system/gawk/test/dbugarray2.awk`
Purpose: debugger nested array dump test.

### `sources/base-system/gawk/test/dbugarray2.in`
Purpose: debugger commands.

### `sources/base-system/gawk/test/dbugarray2.ok`
Purpose: expected `@c` dump transcript.

### `sources/base-system/gawk/test/dbugarray3.awk`
Purpose: debugger and runtime traversal of arrays-of-arrays created by `split`.

### `sources/base-system/gawk/test/dbugarray3.in`
Purpose: debugger commands (`r`, `p @a`).

### `sources/base-system/gawk/test/dbugarray3.ok`
Purpose: expected runtime prints plus debugger dump.

### `sources/base-system/gawk/test/dbugarray4.awk`
Purpose: watchpoint behavior on nested array growth.

### `sources/base-system/gawk/test/dbugarray4.in`
Purpose: debugger watch/restart/continue script.

### `sources/base-system/gawk/test/dbugarray4.ok`
Purpose: expected watchpoint transitions and one intentional error before restart.

### `sources/base-system/gawk/test/dbugeval.in`
Purpose: minimal debugger `eval` commands.

### `sources/base-system/gawk/test/dbugeval.ok`
Purpose: expected exit code 2 from debugger session.

### `sources/base-system/gawk/test/dbugeval2.awk`
Purpose: evaluate builtin call (`and`) at breakpoint context.

### `sources/base-system/gawk/test/dbugeval2.in`
Purpose: breakpoint + eval commands.

### `sources/base-system/gawk/test/dbugeval2.ok`
Purpose: expected breakpoint hit, eval result, debugger exit code.

### `sources/base-system/gawk/test/dbugeval3.awk`
Purpose: evaluate user function calls via debugger `eval`.

### `sources/base-system/gawk/test/dbugeval3.in`
Purpose: eval commands for nonnumeric/numeric strings.

### `sources/base-system/gawk/test/dbugeval3.ok`
Purpose: expected `0` then `1`, plus debugger exit marker.

### `sources/base-system/gawk/test/dbugeval4.awk`
Purpose: empty script to test eval fatal/restart behavior.

### `sources/base-system/gawk/test/dbugeval4.in`
Purpose: eval undefined function then valid print.

### `sources/base-system/gawk/test/dbugeval4.ok`
Purpose: expected fatal during eval, restart, then success.

### `sources/base-system/gawk/test/dbugtypedre1.awk`
Purpose: include typed-regex test script under debugger.

### `sources/base-system/gawk/test/dbugtypedre1.in`
Purpose: watchpoint and print commands.

### `sources/base-system/gawk/test/dbugtypedre1.ok`
Purpose: expected type transitions including `regexp` watchpoint value.

### `sources/base-system/gawk/test/dbugtypedre2.awk`
Purpose: watchpoint transitions `untyped -> number -> typed regexp`.

### `sources/base-system/gawk/test/dbugtypedre2.in`
Purpose: debugger steps.

### `sources/base-system/gawk/test/dbugtypedre2.ok`
Purpose: expected watchpoint transcript and exit marker.

### `sources/base-system/gawk/test/defref.awk`
Purpose: undefined function call warning/fatal path.

### `sources/base-system/gawk/test/defref.ok`
Purpose: expected warning then fatal, exit 2.

### `sources/base-system/gawk/test/delargv.awk`
Purpose: `delete ARGV[i]` behavior and resulting iteration content.

### `sources/base-system/gawk/test/delargv.ok`
Purpose: expected remaining indices and string lengths.

### `sources/base-system/gawk/test/delarpm2.awk`
Purpose: historical bug repro around deleting parameter arrays then iterating/printing.  

### `sources/base-system/gawk/test/delarpm2.ok`
Purpose: expected two entries with empty `<table[k]>` expansion.

### `sources/base-system/gawk/test/delarprm.awk`
Purpose: old core-dump repro deleting local parameter array.

### `sources/base-system/gawk/test/delarprm.ok`
Purpose: empty output; pass means no fatal/internal error.

### `sources/base-system/gawk/test/delfunc.awk`
Purpose: reject `delete f` when `f` is function symbol.

### `sources/base-system/gawk/test/delfunc.ok`
Purpose: expected parser/semantic error message.

### `sources/base-system/gawk/test/delmessy.awk`
Purpose: messy nested delete syntax robustness test.

### `sources/base-system/gawk/test/delmessy.ok`
Purpose: empty output implies stable execution.

### `sources/base-system/gawk/test/delsub.awk`
Purpose: delete array param + read sibling subarray value without crash.

### `sources/base-system/gawk/test/delsub.ok`
Purpose: expected sentinel output `still here`.

### `sources/base-system/gawk/test/devfd.in1`
Purpose: fixture file for `/dev/fd/4` stream.

### `sources/base-system/gawk/test/devfd.in2`
Purpose: fixture file for `/dev/fd/5` stream.

### `sources/base-system/gawk/test/devfd.in4`
Purpose: short fixture content for fd 4.

### `sources/base-system/gawk/test/devfd.in5`
Purpose: short fixture content for fd 5.

### `sources/base-system/gawk/test/devfd.ok`
Purpose: expected two-line output from fd4/fd5 direct test.

### `sources/base-system/gawk/test/devfd1.awk`
Purpose: interleaved reading from `/dev/fd/4` and `/dev/fd/5`.

### `sources/base-system/gawk/test/devfd1.ok`
Purpose: expected alternating lines from both streams.

### `sources/base-system/gawk/test/devfd2.ok`
Purpose: expected non-interleaved sequence variant (driver not shown here).

### `sources/base-system/gawk/test/dfacheck1.awk`
Purpose: DFA regex check for word-boundary-like operator handling (`\<`).

### `sources/base-system/gawk/test/dfacheck1.in`
Purpose: match candidate.

### `sources/base-system/gawk/test/dfacheck1.ok`
Purpose: expected match.

### `sources/base-system/gawk/test/dfacheck2.awk`
Purpose: DFA correctness for repeated quantified literal chain.

### `sources/base-system/gawk/test/dfacheck2.in`
Purpose: varying `x` counts.

### `sources/base-system/gawk/test/dfacheck2.ok`
Purpose: only exact regex match line expected.

### `sources/base-system/gawk/test/dfamb1.awk`
Purpose: ambiguous/complex regex regression (historical core dump) with Unicode/CJK tokens.  

### `sources/base-system/gawk/test/dfamb1.in`
Purpose: Chinese tagged text fixture.

### `sources/base-system/gawk/test/dfamb1.ok`
Purpose: expected matched captures.

### `sources/base-system/gawk/test/dfastress.awk`
Purpose: stress DFA pattern with nested groups/closures.

### `sources/base-system/gawk/test/dfastress.ok`
Purpose: expected non-match (`0`).

### `sources/base-system/gawk/test/divzero.awk`
Purpose: ensure division-by-zero still reported even in short-circuit expression form.

### `sources/base-system/gawk/test/divzero.ok`
Purpose: expected error and exit 1.

### `sources/base-system/gawk/test/divzero2.awk`
Purpose: sanity that numeric string division is normal, no false zero-division.

### `sources/base-system/gawk/test/divzero2.ok`
Purpose: expected `0.666667`.

### `sources/base-system/gawk/test/double1.awk`
Purpose: large integer formatting near 64-bit boundary.

### `sources/base-system/gawk/test/double1.ok`
Purpose: expected exact decimal preservation in `print` and `%d`.

### `sources/base-system/gawk/test/double2.awk`
Purpose: powers-of-two formatting/coercion regression around 2^63 boundary.  

### `sources/base-system/gawk/test/double2.ok`
Purpose: expected stable `%s/%d/%g/%o` outputs through 2^63.

### `sources/base-system/gawk/test/dtdgport.awk`
Purpose: portable XML-to-DTD generator plus custom XML event parser; large functional script used as stress/real workload.  
Key symbols/config: `getXMLEVENT`, global XML state vars, recursive `print_elem`.  
Deps/integration: exercises parsing, recursion, arrays, string ops heavily.  
Risks/study: complex state machine; sensitive to malformed XML and encoding edge cases.

### `sources/base-system/gawk/test/dumpvars.in`
Purpose: small input for variable dump test.

### `sources/base-system/gawk/test/dumpvars.ok`
Purpose: expected builtin variable snapshot (`SYMTAB`, `FUNCTAB`, formats, counters).

### `sources/base-system/gawk/test/dynlj.awk`
Purpose: dynamic width left-justification with negative width (`%*s`).

### `sources/base-system/gawk/test/dynlj.ok`
Purpose: expected padded phrase.

### `sources/base-system/gawk/test/elemnew1.awk`
Purpose: test whether referencing undefined element in function call mutates array unexpectedly.

### `sources/base-system/gawk/test/elemnew1.ok`
Purpose: empty output; pass = no crash/side-effect mismatch.

### `sources/base-system/gawk/test/elemnew2.awk`
Purpose: check that passing unassigned element to function doesn’t make it truthy/assigned.

### `sources/base-system/gawk/test/elemnew2.ok`
Purpose: expected false-before/false-after and blank value.

### `sources/base-system/gawk/test/elemnew3.awk`
Purpose: verify `typeof(a["b"])` remains `unassigned` after pass-through function.

### `sources/base-system/gawk/test/elemnew3.ok`
Purpose: expected `unassigned`.

### `sources/base-system/gawk/test/elemnew4.awk`
Purpose: deep exploration of `untyped/unassigned/string` element states and comparisons in same array.  
Risks/study: illustrates nuanced internal type model.

### `sources/base-system/gawk/test/elemnew4.ok`
Purpose: full expected trace of type/state transitions and equality outcomes.

### `sources/base-system/gawk/test/elemnew5.awk`
Purpose: redirection expression null-string fatal from unassigned array element input redirection.

### `sources/base-system/gawk/test/elemnew5.ok`
Purpose: expected fatal with exit 2.

### `sources/base-system/gawk/test/elemnew6.awk`
Purpose: null-string fatal for pipe command expression from unassigned element.

### `sources/base-system/gawk/test/elemnew6.ok`
Purpose: expected fatal with exit 2.

### `sources/base-system/gawk/test/eofsplit.awk`
Purpose: historical internal-error repro around EOF/getline/array use; should no longer crash.

### `sources/base-system/gawk/test/eofsplit.ok`
Purpose: empty output indicates stable run.

### `sources/base-system/gawk/test/eofsrc1.ok`
Purpose: expected parse error for incomplete source file at EOF.

### `sources/base-system/gawk/test/eofsrc1a.awk`
Purpose: intentionally truncated `BEGIN` block.

### `sources/base-system/gawk/test/eofsrc1b.awk`
Purpose: trailing fragment counterpart used in split-source EOF tests.

### `sources/base-system/gawk/test/equiv.awk`
Purpose: POSIX equivalence class regex (`[[=e=]]`) behavior check.

### `sources/base-system/gawk/test/equiv.in`
Purpose: includes circled letter E.

### `sources/base-system/gawk/test/equiv.ok`
Purpose: expected matching line with `Ⓔ`.

### `sources/base-system/gawk/test/errno.awk`
Purpose: validate `PROCINFO["errno"]` and `ERRNO` behavior after close/getline failures.

### `sources/base-system/gawk/test/errno.in`
Purpose: simple file input.

### `sources/base-system/gawk/test/errno.ok`
Purpose: expected close warning and errno semantics.

### `sources/base-system/gawk/test/escapebrace.awk`
Purpose: verify escaped `{` regex under `--posix` emits no warning.

### `sources/base-system/gawk/test/escapebrace.in`
Purpose: brace-containing text.

### `sources/base-system/gawk/test/escapebrace.ok`
Purpose: expected matched output.

### `sources/base-system/gawk/test/exit.ok`
Purpose: golden transcript for `exit.sh` multi-scenario exit semantics.

### `sources/base-system/gawk/test/exit.sh`
Purpose: shell harness testing `exit` in `BEGIN/END/BEGINFILE/ENDFILE/functions` and file progression rules.

### `sources/base-system/gawk/test/exit2.awk`
Purpose: ensure `exit` inside function arg evaluation terminates cleanly.

### `sources/base-system/gawk/test/exit2.ok`
Purpose: empty output expected.

### `sources/base-system/gawk/test/exitval1.awk`
Purpose: child pipe exit status should not override explicit program exit/END behavior.

### `sources/base-system/gawk/test/exitval1.ok`
Purpose: expected final exit code `0`.

### `sources/base-system/gawk/test/exitval2.awk`
Purpose: child command exits nonzero but awk process should still exit success absent explicit error.

### `sources/base-system/gawk/test/exitval2.ok`
Purpose: expected printed `foo`.

### `sources/base-system/gawk/test/exitval2.w32`
Purpose: Windows-shell variant of previous pipeline command.

### `sources/base-system/gawk/test/exitval3.awk`
Purpose: `BEGIN exit 42` preserved even with bare `END exit`.

### `sources/base-system/gawk/test/exitval3.ok`
Purpose: expected exit code `42`.

### `sources/base-system/gawk/test/fcall_exit.awk`
Purpose: evaluate `exit` side effects during function argument evaluation order.

### `sources/base-system/gawk/test/fcall_exit.ok`
Purpose: expected early printed line then exit 1.

### `sources/base-system/gawk/test/fcall_exit2.awk`
Purpose: compare BEGIN-context vs rule-context function-call argument `exit` behavior.

### `sources/base-system/gawk/test/fcall_exit2.in`
Purpose: one dummy record for rule execution.

### `sources/base-system/gawk/test/fcall_exit2.ok`
Purpose: expected rule-context line then exit 1.

### `sources/base-system/gawk/test/fflush.ok`
Purpose: expected output for repeated `fflush`/pipe-close shell scenarios.

### `sources/base-system/gawk/test/fflush.sh`
Purpose: shell driver running many stdout/pipe flush combinations.

### `sources/base-system/gawk/test/fieldassign.awk`
Purpose: ensure assignment to `$0` after `gsub` condition works as expected.

### `sources/base-system/gawk/test/fieldassign.in`
Purpose: two short records.

### `sources/base-system/gawk/test/fieldassign.ok`
Purpose: expected transformed lines.

### `sources/base-system/gawk/test/fieldwdth.awk`
Purpose: fixed-width field splitting (`FIELDWIDTHS`) test.

### `sources/base-system/gawk/test/fieldwdth.in`
Purpose: 9-char numeric string.

### `sources/base-system/gawk/test/fieldwdth.ok`
Purpose: expected second fixed-width field.

### `sources/base-system/gawk/test/filefuncs.awk`
Purpose: extension API test for `chdir`/`stat` and required returned fields.  
Deps: `@load "filefuncs"`.

### `sources/base-system/gawk/test/filefuncs.ok`
Purpose: empty output indicates all required stat keys present.

### `sources/base-system/gawk/test/fix-fmtspcl.awk`
Purpose: normalize special float token placeholders (nan/inf +/- and upper/lower forms) in expected outputs.

### `sources/base-system/gawk/test/fldchg.awk`
Purpose: field recomputation after `gsub` and `$3` reassignment.

### `sources/base-system/gawk/test/fldchg.in`
Purpose: token line with `aa` patterns.

### `sources/base-system/gawk/test/fldchg.ok`
Purpose: expected transformed records and explicit field dump.

### `sources/base-system/gawk/test/fldchgnf.awk`
Purpose: verify `NF` after assigning empty `$2` with custom `OFS`.

### `sources/base-system/gawk/test/fldchgnf.in`
Purpose: four-token record.

### `sources/base-system/gawk/test/fldchgnf.ok`
Purpose: expected reconstructed record and `NF=4`.

### `sources/base-system/gawk/test/fldterm.awk`
Purpose: numeric conversion on field strings potentially not null-terminated (`FS="3"` case).

### `sources/base-system/gawk/test/fldterm.in`
Purpose: mixed numeric/text token.

### `sources/base-system/gawk/test/fldterm.ok`
Purpose: expected numeric and string views both `5.5`.

### `sources/base-system/gawk/test/fmtspcl-mpfr.ok`
Purpose: MPFR-mode expected output for special-format test (empty here).

### `sources/base-system/gawk/test/fmtspcl.awk`
Purpose: validate `sprintf` rendering of NaN/Inf across format verbs and upper/lower variants.  
Risks/study: platform/libc differences are significant.

### `sources/base-system/gawk/test/fmtspcl.tok`
Purpose: expected warning transcript (lint/format/out-of-range messages).

### `sources/base-system/gawk/test/fmttest.awk`
Purpose: exhaustive `%c/%d/%e/%f/%g/%o/%s/%u/%x/%X` formatting compatibility matrix.

### `sources/base-system/gawk/test/fmttest.ok`
Purpose: canonical formatted output baseline.

### `sources/base-system/gawk/test/fnamedat.awk`
Purpose: detect illegal function-name-as-data usage (`print foo` inside `foo()`).

### `sources/base-system/gawk/test/fnamedat.in`
Purpose: trigger line.

### `sources/base-system/gawk/test/fnamedat.ok`
Purpose: expected semantic error.

### `sources/base-system/gawk/test/fnarray.awk`
Purpose: illegal function symbol as array (`foo[c]`) check.

### `sources/base-system/gawk/test/fnarray.ok`
Purpose: expected error.

### `sources/base-system/gawk/test/fnarray2.awk`
Purpose: illegal function symbol used as array inside function (`pile[c]`).

### `sources/base-system/gawk/test/fnarray2.in`
Purpose: trigger record.

### `sources/base-system/gawk/test/fnarray2.ok`
Purpose: expected error.

### `sources/base-system/gawk/test/fnarydel-mpfr.ok`
Purpose: MPFR-mode expected output for array-delete-through-function test.

### `sources/base-system/gawk/test/fnarydel.awk`
Purpose: exercise `delete` on arrays globally and via function params, plus stress subtest.

### `sources/base-system/gawk/test/fnarydel.ok`
Purpose: expected lifecycle prints confirming delete correctness.

### `sources/base-system/gawk/test/fnaryscl.awk`
Purpose: negative test assigning scalar to deep array-aliased parameter in call chain.

### `sources/base-system/gawk/test/fnaryscl.ok`
Purpose: expected fatal with alias trace.

### `sources/base-system/gawk/test/fnasgnm.awk`
Purpose: function name shadow/assignment error handling (`ShowMe = 1` in `ShowMe()`).

### `sources/base-system/gawk/test/fnasgnm.in`
Purpose: trigger line.

### `sources/base-system/gawk/test/fnasgnm.ok`
Purpose: expected error message.

### `sources/base-system/gawk/test/fnmatch.awk`
Purpose: extension test for `fnmatch` constants/function behavior.

### `sources/base-system/gawk/test/fnmatch.ok`
Purpose: expected enum presence prints and match/nomatch checks.

### `sources/base-system/gawk/test/fnmisc.awk`
Purpose: miscellaneous grammar/symbol-table checks (empty function, builtin redefinition rejection).

### `sources/base-system/gawk/test/fnmisc.ok`
Purpose: expected fatal for redefining builtin `split`.

### `sources/base-system/gawk/test/fnparydl-mpfr.ok`
Purpose: MPFR expected order variant for deleting parameter array elements in loop.

### `sources/base-system/gawk/test/fnparydl.awk`
Purpose: verify in-loop delete of parameter array fully clears caller array.

### `sources/base-system/gawk/test/fnparydl.ok`
Purpose: expected deletion trace and zero remaining elements.

### `sources/base-system/gawk/test/forcenum.awk`
Purpose: coercion behavior under `--non-decimal-data` for tricky numeric-like strings.  
Key symbols/config: `typeof(f[i])`, normalization of NaN text.

### `sources/base-system/gawk/test/forcenum.ok`
Purpose: expected coerced values and types.

### `sources/base-system/gawk/test/fordel.awk`
Purpose: historical internal-error report documentation/reproducer (`for (i in a) delete a`).  

### `sources/base-system/gawk/test/fordel.ok`
Purpose: empty output; pass means no internal error.

### `sources/base-system/gawk/test/fork.awk`
Purpose: extension test for `fork()/wait()` and parent-child PID correctness via temp file.

### `sources/base-system/gawk/test/fork.ok`
Purpose: empty output implies no reported errors.

### `sources/base-system/gawk/test/fork2.awk`
Purpose: variant ensuring fork works before `PROCINFO` instantiation.

### `sources/base-system/gawk/test/fork2.ok`
Purpose: empty output means success.

### `sources/base-system/gawk/test/forref.awk`
Purpose: associative reference consistency while iterating one array and indexing another.

### `sources/base-system/gawk/test/forref.ok`
Purpose: expected mapped values and lookup.

### `sources/base-system/gawk/test/forsimp.awk`
Purpose: parse/execute minimalist `for` syntax edge case.

### `sources/base-system/gawk/test/forsimp.ok`
Purpose: expected single `9`.

### `sources/base-system/gawk/test/fpat1.awk`
Purpose: `FPAT` CSV-like tokenization, field dump, and reparse after changing FPAT.

### `sources/base-system/gawk/test/fpat1.in`
Purpose: two CSV-like lines with empty field.

### `sources/base-system/gawk/test/fpat1.ok`
Purpose: expected field extraction including empty second field.

### `sources/base-system/gawk/test/fpat2.awk`
Purpose: edge behavior when `FPAT=" "` and assigning to `$0`.

### `sources/base-system/gawk/test/fpat2.ok`
Purpose: expected NF sequence `0,0,2`.

### `sources/base-system/gawk/test/fpat3.awk`
Purpose: `FPAT="[^,]*"` empty-field handling and optional `NF` forcing.

### `sources/base-system/gawk/test/fpat3.in`
Purpose: `a,b,,c`.

### `sources/base-system/gawk/test/fpat3.ok`
Purpose: expected four fields with empty third.

### `sources/base-system/gawk/test/fpat4.awk`
Purpose: custom `mypatsplit` vs builtin `patsplit` equivalence across multiple patterns/data.

### `sources/base-system/gawk/test/fpat4.ok`
Purpose: expected matched fields and separators for all cases.

### `sources/base-system/gawk/test/fpat5.awk`
Purpose: reconstruct record with `FPAT` and `OFS=";"`, ensure quoted fields preserved.

### `sources/base-system/gawk/test/fpat5.in`
Purpose: quoted CSV triple.

### `sources/base-system/gawk/test/fpat5.ok`
Purpose: expected semicolon-separated quoted output.

### `sources/base-system/gawk/test/fpat6.awk`
Purpose: broad FPAT empty/quoted/blank-line behavior matrix.

### `sources/base-system/gawk/test/fpat6.in`
Purpose: varied sparse/quoted/empty records.

### `sources/base-system/gawk/test/fpat6.ok`
Purpose: expected NF and field values for each case.

### `sources/base-system/gawk/test/fpat7.awk`
Purpose: verify leading-empty field with `FPAT="[^,]*"`.

### `sources/base-system/gawk/test/fpat7.in`
Purpose: `,b`.

### `sources/base-system/gawk/test/fpat7.ok`
Purpose: expected empty `$1`, `$2=b`.

### `sources/base-system/gawk/test/fpat8.awk`
Purpose: FPAT with paragraph mode and field assignment rewrite.

### `sources/base-system/gawk/test/fpat8.in`
Purpose: single paragraph line.

### `sources/base-system/gawk/test/fpat8.ok`
Purpose: expected original and modified lines.

### `sources/base-system/gawk/test/fpat9.awk`
Purpose: robust CSV-ish parser demo with escaped-quote unescaping.

### `sources/base-system/gawk/test/fpat9.in`
Purpose: quoted/unquoted URL rows and embedded quotes/commas.

### `sources/base-system/gawk/test/fpat9.ok`
Purpose: expected parsed field report.

### `sources/base-system/gawk/test/fpatnull.awk`
Purpose: `FPAT=""` behavior (character-splitting).

### `sources/base-system/gawk/test/fpatnull.in`
Purpose: `hello, world`.

### `sources/base-system/gawk/test/fpatnull.ok`
Purpose: expected `NF=13`.

### `sources/base-system/gawk/test/fsbs.awk`
Purpose: backslash field separator handling.

### `sources/base-system/gawk/test/fsbs.in`
Purpose: `1\2`.

### `sources/base-system/gawk/test/fsbs.ok`
Purpose: expected split `1 2`.

### `sources/base-system/gawk/test/fscaret.awk`
Purpose: regex FS beginning-anchor interaction with `$1=$1` rebuild.

### `sources/base-system/gawk/test/fscaret.in`
Purpose: `foo`.

### `sources/base-system/gawk/test/fscaret.ok`
Purpose: expected `|oo`.

### `sources/base-system/gawk/test/fsfwfs.awk`
Purpose: interaction of `FIELDWIDTHS` with `FS=FS` reassignment and output consistency.

### `sources/base-system/gawk/test/fsfwfs.in`
Purpose: fixed-format numeric rows.

### `sources/base-system/gawk/test/fsfwfs.ok`
Purpose: expected first two fixed-width chunks plus empty trailing fields.

### `sources/base-system/gawk/test/fsnul1.awk`
Purpose: null-byte field separator with paragraph records.

### `sources/base-system/gawk/test/fsnul1.in`
Purpose: `hi\0ho`.

### `sources/base-system/gawk/test/fsnul1.ok`
Purpose: expected second field `ho`.

### `sources/base-system/gawk/test/fsrs.awk`
Purpose: `RS=""` + `FS="\n"` interactions and printing with ORS/OFS tweaks.

### `sources/base-system/gawk/test/fsrs.in`
Purpose: two paragraph blocks.

### `sources/base-system/gawk/test/fsrs.ok`
Purpose: expected concatenated paragraph output form.

### `sources/base-system/gawk/test/fsspcoln.awk`
Purpose: regression for regex FS like `[ :]+` handling (historical trailing backslash bug).

### `sources/base-system/gawk/test/fsspcoln.in`
Purpose: `a:b:c`.

### `sources/base-system/gawk/test/fsspcoln.ok`
Purpose: expected middle field `b`.

### `sources/base-system/gawk/test/fstabplus.awk`
Purpose: tab-plus quantifier as FS.

### `sources/base-system/gawk/test/fstabplus.in`
Purpose: two values separated by multiple tabs.

### `sources/base-system/gawk/test/fstabplus.ok`
Purpose: expected `1 2`.

### `sources/base-system/gawk/test/fts.awk`
Purpose: extension API test for `fts()/ftswalk`-like traversal and metadata recursion.  
Key symbols/config: `@load "filefuncs"`, `FTS_PHYSICAL`, custom `traverse()`.  
Deps/integration: creates temp dirs/files, compares traversal outputs.  
Risks/study: OS-specific paths (VMS vs POSIX), timestamp nondeterminism (`atime` skipped).

### `sources/base-system/gawk/test/functab1.awk`
Purpose: reject deleting `FUNCTAB`.

### `sources/base-system/gawk/test/functab1.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/functab2.awk`
Purpose: reject assignment into `FUNCTAB` elements.

### `sources/base-system/gawk/test/functab2.ok`
Purpose: expected fatal.

### `sources/base-system/gawk/test/functab3.awk`
Purpose: indirect function call via `FUNCTAB` value (`@x()`).

### `sources/base-system/gawk/test/functab3.ok`
Purpose: expected `foo` invocation.

### `sources/base-system/gawk/test/functab4.awk`
Purpose: indirect call to extension function (`stat`) via function name string; compare results.

### `sources/base-system/gawk/test/functab4.ok`
Purpose: expected no mismatches.

### `sources/base-system/gawk/test/functab5.awk`
Purpose: iterate `FUNCTAB` using custom `PROCINFO["sorted_in"]="sort"` callback.

### `sources/base-system/gawk/test/functab5.ok`
Purpose: expected sorted builtin function names list.

### `sources/base-system/gawk/test/functab6.awk`
Purpose: reading uninitialized `FUNCTAB[0]` should be fatal.

### `sources/base-system/gawk/test/functab6.ok`
Purpose: expected fatal diagnostic.

### `sources/base-system/gawk/test/funlen.awk`
Purpose: regression for `length(array)` inside functions with array parameters.

### `sources/base-system/gawk/test/funlen.in`
Purpose: country table input.

### `sources/base-system/gawk/test/funlen.ok`
Purpose: expected array length 7 both globally and in function.

### `sources/base-system/gawk/test/funsemnl.awk`
Purpose: parser tolerance for function-def ending with `;` then newline.

### `sources/base-system/gawk/test/funsemnl.ok`
Purpose: expected `foo`.

### `sources/base-system/gawk/test/funsmnam.awk`
Purpose: reject using function name as its own parameter name.

### `sources/base-system/gawk/test/funsmnam.ok`
Purpose: expected compile-time error + exit 1.

If you want, I can produce a second pass that clusters these into thematic buckets (arrays, FPAT/CSV, IO/pipes, debugger, extensions) with cross-file study priorities.

