# Research: sources/base-system/gawk/test/printf-corners-mpfr.ok

Source group: `group-002182-266cabe83370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/test/noloop2.awk`
- Purpose/role: regression case for a historical `sub()`/regex infinite-loop bug with apostrophe-heavy input.
- Key symbols/config/deps: pattern rule `/''/` with `sub(/''(.?[^']+)*''/, "<em>&</em>")`; depends on gawk regex/substitution engine behavior.
- Risks/study: brittle regex around optional/repeated groups; useful when studying zero-length-progress safeguards in regex replacement loops.

### `sources/base-system/gawk/test/noloop2.in`
- Purpose/role: input fixture that should **not** trigger the old loop (`''Italics with an apostrophe' embedded''`).
- Key symbols/config/deps: single-line literal apostrophe pattern.
- Risks/study: close variant of bug-triggering text; helpful for boundary comparison against failing cases.

### `sources/base-system/gawk/test/noloop2.ok`
- Purpose/role: expected output fixture is empty (no transformed output printed).
- Key symbols/config/deps: validates termination, not text transformation.
- Risks/study: test mainly guards against hangs; empty output can hide unintended silent failures.

### `sources/base-system/gawk/test/nondec.awk`
- Purpose/role: verifies parsing/printing of hex and non-integer-with-leading-zero literals.
- Key symbols/config/deps: `0x81c3e8`, `0x744018`, `00.34`; depends on numeric literal parser.
- Risks/study: distinguishes octal-looking forms from decimal floats.

### `sources/base-system/gawk/test/nondec.ok`
- Purpose/role: golden numeric conversions for `nondec.awk`.
- Key symbols/config/deps: `8504296 7618584 0.34`.
- Risks/study: catches regressions in literal interpretation/output formatting.

### `sources/base-system/gawk/test/nondec2.awk`
- Purpose/role: regression for crash with `--non-decimal-data` and hex-like variable values.
- Key symbols/config/deps: self-contained `BEGIN { a = "0x1" }` then `print a+0`; depends on string-to-number conversion rules.
- Risks/study: historically crash-prone path; comments preserve provenance/bug context.

### `sources/base-system/gawk/test/nondec2.ok`
- Purpose/role: expected numeric coercion output.
- Key symbols/config/deps: single line `1`.
- Risks/study: confirms safe conversion, not crash.

### `sources/base-system/gawk/test/nonfatal1.awk`
- Purpose/role: tests nonfatal I/O errors via `PROCINFO["NONFATAL"]`.
- Key symbols/config/deps: coprocess redirection to invalid `/inet/tcp/...` endpoint; checks `ERRNO`.
- Risks/study: network pseudo-device parsing path; warning text stability matters.

### `sources/base-system/gawk/test/nonfatal1.ok`
- Purpose/role: expected warning plus truthy `ERRNO` indicator.
- Key symbols/config/deps: warning about invalid host/port and output `1`.
- Risks/study: message wording changes can break test.

### `sources/base-system/gawk/test/nonfatal2.awk`
- Purpose/role: verifies write failure becomes nonfatal with `PROCINFO["NONFATAL"]=1`.
- Key symbols/config/deps: `print > "/dev/no/such/file"` then `print ERRNO`.
- Risks/study: filesystem error handling and ERRNO propagation.

### `sources/base-system/gawk/test/nonfatal2.ok`
- Purpose/role: expected OS-level error string.
- Key symbols/config/deps: `No such file or directory`.
- Risks/study: locale/OS-specific error text sensitivity.

### `sources/base-system/gawk/test/nonfatal3.awk`
- Purpose/role: nonfatal behavior for valid host with invalid port.
- Key symbols/config/deps: `/inet/tcp/0/localhost/0`, then `ERRNO != ""`.
- Risks/study: socket validation edge case.

### `sources/base-system/gawk/test/nonfatal3.ok`
- Purpose/role: expected truthy failure marker.
- Key symbols/config/deps: `1`.
- Risks/study: minimal assertion; doesn’t check exact warning text.

### `sources/base-system/gawk/test/nonl.awk`
- Purpose/role: parser warning test for source file missing trailing newline.
- Key symbols/config/deps: file intentionally ends without newline (`0`).
- Risks/study: metadata/packaging can accidentally add newline and invalidate test intent.

### `sources/base-system/gawk/test/nonl.in`
- Purpose/role: trivial runtime input (not central to warning check).
- Key symbols/config/deps: one line `junk`.
- Risks/study: input largely incidental.

### `sources/base-system/gawk/test/nonl.ok`
- Purpose/role: expected warning about missing newline in source.
- Key symbols/config/deps: diagnostic text from parser/loader.
- Risks/study: wording changes across versions could require normalization.

### `sources/base-system/gawk/test/noparms.awk`
- Purpose/role: syntax error test for malformed function parameter list.
- Key symbols/config/deps: `function x(a, b, c , ,) {}`.
- Risks/study: parser recovery and caret positioning correctness.

### `sources/base-system/gawk/test/noparms.ok`
- Purpose/role: expected parse error and nonzero exit.
- Key symbols/config/deps: syntax caret under invalid comma slot; `EXIT CODE: 1`.
- Risks/study: strict diagnostic matching.

### `sources/base-system/gawk/test/nors.in`
- Purpose/role: input fixture for ORS/record-output tests (script not in this bundle).
- Key symbols/config/deps: `A B C D E`.
- Risks/study: implies companion test manipulates output separators.

### `sources/base-system/gawk/test/nors.ok`
- Purpose/role: expected output fixture (`E` twice with blank line separation).
- Key symbols/config/deps: output shape indicates separator/printing semantics.
- Risks/study: depends on missing driver script context.

### `sources/base-system/gawk/test/nsawk1.awk`
- Purpose/role: regression for namespace symbol handling that previously triggered internal error.
- Key symbols/config/deps: repeated reads of `awk::I`.
- Risks/study: stresses lookup caching/idempotence.

### `sources/base-system/gawk/test/nsawk1a.ok`
- Purpose/role: expected empty output for one variant of `nsawk1` execution.
- Key symbols/config/deps: blank golden file.
- Risks/study: only guards “no crash/no output.”

### `sources/base-system/gawk/test/nsawk1b.ok`
- Purpose/role: same as `nsawk1a.ok` for another run mode.
- Key symbols/config/deps: empty output.
- Risks/study: variant likely toggles flags outside this manifest.

### `sources/base-system/gawk/test/nsawk1c.ok`
- Purpose/role: third empty-output oracle for namespace regression variants.
- Key symbols/config/deps: blank.
- Risks/study: external harness likely fans out execution modes.

### `sources/base-system/gawk/test/nsawk2.awk`
- Purpose/role: namespace lookup regression with visible print.
- Key symbols/config/deps: `x = awk::I; print x`.
- Risks/study: verifies resolved symbol has expected value under different envs.

### `sources/base-system/gawk/test/nsawk2a.ok`
- Purpose/role: expected printed token for first run variant.
- Key symbols/config/deps: `fine`.
- Risks/study: semantics of `awk::I` are harness-defined.

### `sources/base-system/gawk/test/nsawk2b.ok`
- Purpose/role: expected printed token for second run variant.
- Key symbols/config/deps: `fine`.
- Risks/study: duplicate oracle for alternate mode.

### `sources/base-system/gawk/test/nsbad.awk`
- Purpose/role: validates namespace name and qualified-identifier validation errors.
- Key symbols/config/deps: invalid `@namespace` values (`1foo`, `for`, `42f`, `ab#d`) and reserved `foo::match`.
- Risks/study: parser + semantic checks for reserved words.

### `sources/base-system/gawk/test/nsbad.ok`
- Purpose/role: complete expected multi-error diagnostic stream with exit code.
- Key symbols/config/deps: explicit error reasons and syntax caret.
- Risks/study: strict text order may be sensitive to parser error sequencing.

### `sources/base-system/gawk/test/nsbad2.awk`
- Purpose/role: disallow redefining built-in function inside namespace context.
- Key symbols/config/deps: `@namespace "foo"` then `function gsub()`.
- Risks/study: ensures built-ins stay globally reserved.

### `sources/base-system/gawk/test/nsbad2.ok`
- Purpose/role: expected built-in redefinition error.
- Key symbols/config/deps: points at `gsub`; `EXIT CODE: 1`.
- Risks/study: diagnostic exactness.

### `sources/base-system/gawk/test/nsbad3.awk`
- Purpose/role: invalid namespace usage with reserved identifier (`if::junk`).
- Key symbols/config/deps: qualified assignment in `BEGIN`.
- Risks/study: keyword-token handling in namespace parser path.

### `sources/base-system/gawk/test/nsbad3.ok`
- Purpose/role: expected reserved-identifier namespace error + syntax failure.
- Key symbols/config/deps: caret at `if::junk`.
- Risks/study: dual semantic/syntax reporting consistency.

### `sources/base-system/gawk/test/nsbad_cmd.ok`
- Purpose/role: oracle for command-line identifier parsing errors.
- Key symbols/config/deps: bad separators `foo:bar`, `foo:::blat`.
- Risks/study: depends on external invocation not included here.

### `sources/base-system/gawk/test/nsforloop.awk`
- Purpose/role: verifies namespace-scoped function parameters interacting with `for (in)` loop variables.
- Key symbols/config/deps: `@namespace "foo"`, `function test(v)`, loops over `Data`.
- Risks/study: loop index shadowing vs parameter name binding.

### `sources/base-system/gawk/test/nsforloop.ok`
- Purpose/role: expected iteration order/labels for two `for (in)` forms.
- Key symbols/config/deps: markers `-- 1/2/3`.
- Risks/study: associative array order assumed stable in this fixture (here numeric keys print 1 then 2).

### `sources/base-system/gawk/test/nsfuncrecurse.awk`
- Purpose/role: recursive function behavior inside namespace.
- Key symbols/config/deps: `Level` global, `test(v)` recursion/decrement.
- Risks/study: stack/frame correctness with namespace-qualified function resolution.

### `sources/base-system/gawk/test/nsfuncrecurse.ok`
- Purpose/role: expected recursion trace.
- Key symbols/config/deps: `Level` increments to 5 then unwinds.
- Risks/study: guards against recursion/namespace regression.

### `sources/base-system/gawk/test/nsidentifier.awk`
- Purpose/role: deep introspection test for namespace identifiers in `FUNCTAB`, `SYMTAB`, and `PROCINFO["identifiers"]`.
- Key symbols/config/deps: namespace flips (`ns`, `awk`), symbol list iteration, external sort command via `awk::SORT`.
- Risks/study: high-coupling test for symbol-table exposure rules and qualification stripping behavior.

### `sources/base-system/gawk/test/nsidentifier.ok`
- Purpose/role: large oracle for identifier visibility matrix and sorted identifier dump.
- Key symbols/config/deps: validates qualified/unqualified presence across runtime tables.
- Risks/study: sensitive to added built-ins/features that alter identifier inventory.

### `sources/base-system/gawk/test/nsindirect1.awk`
- Purpose/role: confirms indirect symbol mutation through `SYMTAB` updates namespace variable.
- Key symbols/config/deps: `test::bar` direct access vs `SYMTAB["test::bar"]`.
- Risks/study: checks bidirectional consistency between direct namespace refs and symbol table proxy.

### `sources/base-system/gawk/test/nsindirect1.ok`
- Purpose/role: expected before/after direct+indirect values.
- Key symbols/config/deps: transition `3 -> 4`.
- Risks/study: catches stale binding or copy-on-write bugs.

### `sources/base-system/gawk/test/nsindirect2.awk`
- Purpose/role: stress test for indirect function calls (`@name()`), namespace resolution, and shadowing.
- Key symbols/config/deps: custom `testing::strftime`, variable `gensub`, custom `systime`, indirect calls via `st`.
- Risks/study: subtle precedence between current namespace, `awk::`, and missing-qualified fallback.

### `sources/base-system/gawk/test/nsindirect2.ok`
- Purpose/role: expected trace proving correct function chosen and `systime` equivalence checks pass.
- Key symbols/config/deps: “good result” for all 3 call styles.
- Risks/study: timing tolerance (`base_time` or `+1`) encoded in script.

### `sources/base-system/gawk/test/nsprof1.awk`
- Purpose/role: input for pretty-printer/profiler formatting with namespaces.
- Key symbols/config/deps: `@namespace` directives, pattern-action rule, simple function.
- Risks/study: formatting canonicalization should preserve semantics.

### `sources/base-system/gawk/test/nsprof1.ok`
- Purpose/role: canonical pretty-printed output expectation.
- Key symbols/config/deps: block formatting and whitespace normalization.
- Risks/study: parser/printer formatting regressions.

### `sources/base-system/gawk/test/nsprof2.awk`
- Purpose/role: complex namespaced library-style script (`passwd.awk`) for pretty-print output order/format.
- Key symbols/config/deps: namespace switches and `awk::` exported functions; FS/RS/PROCINFO handling.
- Risks/study: function ordering and brace normalization in profiler output.

### `sources/base-system/gawk/test/nsprof2.ok`
- Purpose/role: canonical pretty-printed form of `nsprof2.awk`.
- Key symbols/config/deps: reordered functions, explicit braces.
- Risks/study: intended ordering policy validation (alphabetic/namespace grouping).

### `sources/base-system/gawk/test/nsprof3.awk`
- Purpose/role: tests pretty-printer with same function names across namespaces.
- Key symbols/config/deps: `awk`, `foo`, `bar` each define `a/b`.
- Risks/study: namespace block placement and deterministic ordering.

### `sources/base-system/gawk/test/nsprof3.ok`
- Purpose/role: canonical output showing expected namespace/function ordering.
- Key symbols/config/deps: places `bar` block before `foo` in output.
- Risks/study: confirms printer’s ordering algorithm, not source order.

### `sources/base-system/gawk/test/nulinsrc.awk`
- Purpose/role: negative parser test for NUL byte in source.
- Key symbols/config/deps: literal NUL in regex token.
- Risks/study: source reader must reject binary content safely.

### `sources/base-system/gawk/test/nulinsrc.ok`
- Purpose/role: expected fatal diagnostic and exit code 2.
- Key symbols/config/deps: `invalid character '\000'`.
- Risks/study: platform-specific representation of NUL in errors.

### `sources/base-system/gawk/test/nulrsend.awk`
- Purpose/role: historical regression reproducer for record-separator switching (`RS=""` <-> `RS="\n"`) leading to non-termination.
- Key symbols/config/deps: NR-based state machine in comments; script body is bug report mail text.
- Risks/study: this file preserves context; functional test logic may be executed from extracted snippet or companion harness.

### `sources/base-system/gawk/test/nulrsend.in`
- Purpose/role: two-paragraph-like input with trailing newline(s), matching RS-switch scenario.
- Key symbols/config/deps: `1111`, blank, `2222`, blank.
- Risks/study: trailing newline count can alter paragraph record behavior.

### `sources/base-system/gawk/test/nulrsend.ok`
- Purpose/role: expected non-hanging partial output (`1`, `2`).
- Key symbols/config/deps: confirms script stops without infinite loop.
- Risks/study: absence of third line is intentional bugfix behavior baseline.

### `sources/base-system/gawk/test/numindex.awk`
- Purpose/role: regression for associative-array indexing with long numeric-looking strings.
- Key symbols/config/deps: `if($0 in a)` duplicate detection; keys are full records.
- Risks/study: catches accidental numeric coercion/hash-collision behavior.

### `sources/base-system/gawk/test/numindex.in`
- Purpose/role: four similar long digit strings that must stay distinct keys.
- Key symbols/config/deps: near-collision inputs.
- Risks/study: ideal for hash/key normalization edge testing.

### `sources/base-system/gawk/test/numindex.ok`
- Purpose/role: expected “no repeats” summary.
- Key symbols/config/deps: `0 0.000000%`.
- Risks/study: validates exact distinct-key treatment.

### `sources/base-system/gawk/test/numrange-mpfr.ok`
- Purpose/role: MPFR-enabled golden output for extreme exponent conversion preserving huge exact values.
- Key symbols/config/deps: very large decimal expansions instead of infinities.
- Risks/study: only valid in MPFR builds; compare against `numrange.ok` for non-MPFR behavior.

### `sources/base-system/gawk/test/numrange.awk`
- Purpose/role: tests unary plus/minus on huge-magnitude exponential literals.
- Key symbols/config/deps: splits `-1.2e+931 1.2e+931` and prints original, `+`, `-`.
- Risks/study: overflow handling differs by numeric backend.

### `sources/base-system/gawk/test/numrange.ok`
- Purpose/role: non-MPFR expected output with infinities.
- Key symbols/config/deps: `-inf/+inf`.
- Risks/study: backend-dependent oracle; must pair with build mode.

### `sources/base-system/gawk/test/numstr1.awk`
- Purpose/role: ensures string value from `split` stays string-typed display despite numeric coercion use.
- Key symbols/config/deps: `OFMT="%.1f"`, `x = f[1]+0`.
- Risks/study: catches accidental loss of original string form in strnum handling.

### `sources/base-system/gawk/test/numstr1.ok`
- Purpose/role: expected unchanged printed text both times.
- Key symbols/config/deps: `1.234` twice.
- Risks/study: validates string preservation after numeric use.

### `sources/base-system/gawk/test/numsubstr.awk`
- Purpose/role: checks `substr()` behavior on numeric expression converted to string.
- Key symbols/config/deps: `substr(1000+$1, 2)`.
- Risks/study: numeric-to-string formatting and indexing correctness.

### `sources/base-system/gawk/test/numsubstr.in`
- Purpose/role: input numbers driving varied width in `1000 + $1`.
- Key symbols/config/deps: `5000`, `10000`, `5000`.
- Risks/study: leading-zero-like output expectations rely on string conversion result.

### `sources/base-system/gawk/test/numsubstr.ok`
- Purpose/role: expected substrings (`000`, `1000`, `000`).
- Key symbols/config/deps: verifies consistent substring indexing.
- Risks/study: regression if OFMT/CONVFMT unexpectedly influences integer rendering.

### `sources/base-system/gawk/test/octdec.awk`
- Purpose/role: octal/decimal literal parsing compatibility test.
- Key symbols/config/deps: `021`, `018`, `00021`, `00018`.
- Risks/study: confirms invalid-octal-digit forms become decimal-like, not fatal.

### `sources/base-system/gawk/test/octdec.ok`
- Purpose/role: expected numeric outputs.
- Key symbols/config/deps: `17 18` twice.
- Risks/study: parser policy stability.

### `sources/base-system/gawk/test/octsub.awk`
- Purpose/role: array subscript normalization test with octal literal index.
- Key symbols/config/deps: `x[03]` and later print `x[0]`/`x[3]`.
- Risks/study: key canonicalization between numeric indexes.

### `sources/base-system/gawk/test/octsub.ok`
- Purpose/role: expected index aliasing result (`//1/`).
- Key symbols/config/deps: only `x[3]` populated.
- Risks/study: catches index type-coercion regressions.

### `sources/base-system/gawk/test/ofmt.awk`
- Purpose/role: regression from memory corruption report linked to `OFMT="%.12g"` in numeric min/max processing.
- Key symbols/config/deps: directory sentinel lines (`/.../:`) and numeric comparisons.
- Risks/study: floating format config historically affected internal stability.

### `sources/base-system/gawk/test/ofmt.in`
- Purpose/role: sample dataset mixing directory markers and numeric lines.
- Key symbols/config/deps: pseudo-newsgroup listing format.
- Risks/study: parsing depends on regexes in script; trailing/blank lines matter.

### `sources/base-system/gawk/test/ofmt.ok`
- Purpose/role: expected per-directory high/low output.
- Key symbols/config/deps: `- -` for empty groups, numeric bounds otherwise.
- Risks/study: validates state transitions between groups.

### `sources/base-system/gawk/test/ofmta.awk`
- Purpose/role: regression for segfault with `CONVFMT`/`OFMT` changes while associative key exists.
- Key symbols/config/deps: numeric key `i=4.2345` stored in array, then format switches.
- Risks/study: tests dual-string/numeric key identity under format mutation.

### `sources/base-system/gawk/test/ofmta.ok`
- Purpose/role: expected outputs showing key remains retrievable across format changes.
- Key symbols/config/deps: key prints as `4.2345` in iteration, direct lookup works initially.
- Risks/study: final blank `print a[i]` indicates lookup mismatch after format shift (intentional behavior check).

### `sources/base-system/gawk/test/ofmtbig.awk`
- Purpose/role: preserved bug report text for OFMT-related allocator/double-free issues.
- Key symbols/config/deps: mostly commented narrative and embedded reproducer.
- Risks/study: acts as archival context; runnable content may be absent in this literal file.

### `sources/base-system/gawk/test/ofmtbig.in`
- Purpose/role: tiny reproducer input for embedded OFMT regression scenario.
- Key symbols/config/deps: `a`, `1`, `b`.
- Risks/study: only meaningful with corresponding executable script body.

### `sources/base-system/gawk/test/ofmtbig.ok`
- Purpose/role: expected outputs from OFMT regression reproducer.
- Key symbols/config/deps: `0 99999999999` then `a 1 1`.
- Risks/study: confirms no crash and correct state update.

### `sources/base-system/gawk/test/ofmtfidl.awk`
- Purpose/role: regression for crashes when OFMT is changed repeatedly per record.
- Key symbols/config/deps: `OFMT="%."NR"f"; print NR`.
- Risks/study: dynamic format-string validation path.

### `sources/base-system/gawk/test/ofmtfidl.in`
- Purpose/role: records `1..10` to drive growing precision.
- Key symbols/config/deps: simple numeric lines.
- Risks/study: deterministic stepping of `NR`.

### `sources/base-system/gawk/test/ofmtfidl.ok`
- Purpose/role: expected stable printed sequence `1..10`.
- Key symbols/config/deps: one integer per line.
- Risks/study: primarily “does not internal-error”.

### `sources/base-system/gawk/test/ofmts.awk`
- Purpose/role: warning behavior for invalid `OFMT` (`%s`) while field math/print still runs.
- Key symbols/config/deps: `BEGIN { OFMT="%s" }`, rule computes `$1+$2`.
- Risks/study: format validation should warn but not abort.

### `sources/base-system/gawk/test/ofmts.in`
- Purpose/role: numeric field input.
- Key symbols/config/deps: `1.2 2.2`.
- Risks/study: minimal.

### `sources/base-system/gawk/test/ofmts.ok`
- Purpose/role: expected warning plus printed fields.
- Key symbols/config/deps: “bad OFMT specification `%s`”.
- Risks/study: warning text strictness.

### `sources/base-system/gawk/test/ofmtstrnum.awk`
- Purpose/role: strnum preservation test with leading space string `" 1"` and OFMT change.
- Key symbols/config/deps: `split(" 1", f, "|")`, numeric coercion via `+0`.
- Risks/study: whitespace-significant string retention.

### `sources/base-system/gawk/test/ofmtstrnum.ok`
- Purpose/role: expected unchanged `" 1"` output twice.
- Key symbols/config/deps: preserves leading space.
- Risks/study: catches trimming/coercion bugs.

### `sources/base-system/gawk/test/ofs1.awk`
- Purpose/role: verifies timing of `OFS` assignment relative to field rebuild and `print`.
- Key symbols/config/deps: four `FNR` scenarios with `$2="x"` and `OFS=FS`.
- Risks/study: subtle `$0` recomputation semantics.

### `sources/base-system/gawk/test/ofs1.in`
- Purpose/role: repeated `a:b:c` lines to exercise each scenario.
- Key symbols/config/deps: 4 records.
- Risks/study: deterministic by `FNR`.

### `sources/base-system/gawk/test/ofs1.ok`
- Purpose/role: oracle for each OFS timing case.
- Key symbols/config/deps: mixed space-separated and colon-affected outputs.
- Risks/study: excellent reference for field recompute rules.

### `sources/base-system/gawk/test/onlynl.awk`
- Purpose/role: checks paragraph mode (`RS=""`) behavior on all-blank input.
- Key symbols/config/deps: prints `got $0`.
- Risks/study: edge case where no non-empty records should be produced.

### `sources/base-system/gawk/test/onlynl.in`
- Purpose/role: input consisting only of newlines.
- Key symbols/config/deps: blank lines.
- Risks/study: newline count may matter across awk variants.

### `sources/base-system/gawk/test/onlynl.ok`
- Purpose/role: expected empty output.
- Key symbols/config/deps: blank oracle.
- Risks/study: ensures no phantom record emission.

### `sources/base-system/gawk/test/opasnidx.awk`
- Purpose/role: compound assignment/index side-effect ordering test.
- Key symbols/config/deps: `a[b++] += 1`.
- Risks/study: evaluation-order regressions.

### `sources/base-system/gawk/test/opasnidx.ok`
- Purpose/role: expected post-state.
- Key symbols/config/deps: `b=2`, `a[1]=3`.
- Risks/study: precise order assertion.

### `sources/base-system/gawk/test/opasnslf.awk`
- Purpose/role: self-referential compound assignment/post-increment semantics.
- Key symbols/config/deps: `b += b += 1`, `b += b++`.
- Risks/study: undefined-like corners across implementations; here codifies gawk behavior.

### `sources/base-system/gawk/test/opasnslf.ok`
- Purpose/role: expected outputs `2`, `13`, `13`.
- Key symbols/config/deps: checks final value stabilization.
- Risks/study: optimizer/eval-order sensitive.

### `sources/base-system/gawk/test/ordchr.awk`
- Purpose/role: extension-load test for `ordchr` module and type conversion paths.
- Key symbols/config/deps: `@load "ordchr"`, `ord()`, `chr()`.
- Risks/study: requires extension availability in test environment.

### `sources/base-system/gawk/test/ordchr.ok`
- Purpose/role: expected ord/chr roundtrip outputs.
- Key symbols/config/deps: `A`, `0`, `65`, etc.
- Risks/study: locale/encoding assumptions limited to ASCII-compatible behavior.

### `sources/base-system/gawk/test/ordchr2.ok`
- Purpose/role: additional oracle for a companion ordchr test script (not in this chunk).
- Key symbols/config/deps: output `z`.
- Risks/study: missing source file context.

### `sources/base-system/gawk/test/out1.ok`
- Purpose/role: expected redirected-output text for companion test.
- Key symbols/config/deps: `Goes to a file out1`.
- Risks/study: relies on harness-level redirection setup.

### `sources/base-system/gawk/test/out2.ok`
- Purpose/role: expected stdout behavior for companion output test.
- Key symbols/config/deps: two lines of normal output.
- Risks/study: ordering and stream routing important.

### `sources/base-system/gawk/test/out3.ok`
- Purpose/role: expected error-path text for companion test.
- Key symbols/config/deps: `You blew it!`.
- Risks/study: no source context in this chunk.

### `sources/base-system/gawk/test/paramasfunc1.awk`
- Purpose/role: illegal use of function name as parameter and call target in same scope.
- Key symbols/config/deps: `function X(abc)` plus `abc()` and global `function abc()`.
- Risks/study: symbol-table collision diagnostics.

### `sources/base-system/gawk/test/paramasfunc1.ok`
- Purpose/role: expected dual error messages and exit.
- Key symbols/config/deps: non-function call attempt + parameter-name prohibition.
- Risks/study: parser/semantic error order asserted.

### `sources/base-system/gawk/test/paramasfunc2.awk`
- Purpose/role: same semantic conflict as `paramasfunc1`, different declaration order.
- Key symbols/config/deps: `abc()` defined before `X(abc)`.
- Risks/study: ensures order independence of checker.

### `sources/base-system/gawk/test/paramasfunc2.ok`
- Purpose/role: expected identical diagnostics to variant 1.
- Key symbols/config/deps: same two errors + exit 1.
- Risks/study: catches one-pass vs multi-pass symbol resolution regressions.

### `sources/base-system/gawk/test/paramdup.awk`
- Purpose/role: duplicate function parameter name detection.
- Key symbols/config/deps: `function foo(a,b,c,b,a)`.
- Risks/study: position-aware duplicate reporting.

### `sources/base-system/gawk/test/paramdup.ok`
- Purpose/role: expected errors naming duplicated parameter numbers.
- Key symbols/config/deps: duplicate `b` (#4 vs #2), `a` (#5 vs #1).
- Risks/study: diagnostic precision.

### `sources/base-system/gawk/test/paramres.awk`
- Purpose/role: POSIX rule test forbidding special variable as parameter.
- Key symbols/config/deps: parameter named `FS`.
- Risks/study: conformance enforcement path.

### `sources/base-system/gawk/test/paramres.ok`
- Purpose/role: expected POSIX disallow error.
- Key symbols/config/deps: message references special variable use.
- Risks/study: mode-dependent behavior if non-POSIX options alter enforcement.

### `sources/base-system/gawk/test/paramtyp.awk`
- Purpose/role: regression ensuring scalar/array parameter handling does not crash across function calls.
- Key symbols/config/deps: `ReadPGM` and `WritePGM` mutate array parameter `d`.
- Risks/study: pass-by-reference array semantics and type stability.

### `sources/base-system/gawk/test/paramtyp.ok`
- Purpose/role: expected trace proving both calls succeed.
- Key symbols/config/deps: ordered status prints.
- Risks/study: guards against core-dump regressions.

### `sources/base-system/gawk/test/paramuninitglobal.awk`
- Purpose/role: interaction of uninitialized global passed as parameter, then local/global mutation.
- Key symbols/config/deps: `f(a)` with internal `a=10`, `x=90`.
- Risks/study: clarifies value-copy parameter behavior vs global side effects.

### `sources/base-system/gawk/test/paramuninitglobal.ok`
- Purpose/role: expected prints show global `a` updated through direct assignment, not via `x`.
- Key symbols/config/deps: ends at global `a=11`.
- Risks/study: useful for teaching scope semantics.

### `sources/base-system/gawk/test/parse1.awk`
- Purpose/role: parser regression for expression `$$a++++` (POSIX-valid as `$($a++)++`).
- Key symbols/config/deps: prints before/after record and computed field operation.
- Risks/study: lexer/parser disambiguation of chained postfix operators.

### `sources/base-system/gawk/test/parse1.in`
- Purpose/role: numeric fields to observe field-index mutation effects.
- Key symbols/config/deps: `3 4 5 6 7 8 9`.
- Risks/study: field replacement side effects visible in output.

### `sources/base-system/gawk/test/parse1.ok`
- Purpose/role: oracle showing accepted parse and modified record.
- Key symbols/config/deps: prints `7` and transformed record `3 4 6 6 8 8 9`.
- Risks/study: validates both parse and runtime update semantics.

### `sources/base-system/gawk/test/parsefld.awk`
- Purpose/role: parser ambiguity test combining field operator `$` with `/=` tokens and regex literals.
- Key symbols/config/deps: `{ print $/= b/ c /= d/ }` and boolean regex arithmetic.
- Risks/study: tokenization edge case around `/` as regex vs operator.

### `sources/base-system/gawk/test/parsefld.in`
- Purpose/role: simple input line for parsefld behavior.
- Key symbols/config/deps: `a = b`.
- Risks/study: minimal runtime context.

### `sources/base-system/gawk/test/parsefld.ok`
- Purpose/role: expected outputs `a0` and `3`.
- Key symbols/config/deps: confirms parser chose intended interpretation.
- Risks/study: highly grammar-sensitive.

### `sources/base-system/gawk/test/parseme.awk`
- Purpose/role: intentionally malformed script to test syntax diagnostics.
- Key symbols/config/deps: unmatched parens in `toupper(substr*line,1,12))`.
- Risks/study: caret placement and error clarity.

### `sources/base-system/gawk/test/parseme.ok`
- Purpose/role: expected syntax error output and exit.
- Key symbols/config/deps: caret near `substr*line`.
- Risks/study: parser error-token selection.

### `sources/base-system/gawk/test/patsplit.awk`
- Purpose/role: comprehensive behavioral test for `patsplit()` fields/separators across CSV-like and regex-repetition cases.
- Key symbols/config/deps: multiple `fpat[]`, `data[]`, outputs `fields[]` + `seps[]`.
- Risks/study: captures trailing-separator handling and non-matching prefix/suffix behavior.

### `sources/base-system/gawk/test/patsplit.ok`
- Purpose/role: full oracle of split counts, tokens, and separators for all scenarios.
- Key symbols/config/deps: includes tricky trailing text (`qqqqa`) in `seps[2]`.
- Risks/study: large golden file can be brittle but high coverage.

### `sources/base-system/gawk/test/pcntplus.awk`
- Purpose/role: `printf` plus-flag behavior for signed decimal.
- Key symbols/config/deps: `printf "%+d %d\n", 3, 4`.
- Risks/study: format flag handling.

### `sources/base-system/gawk/test/pcntplus.ok`
- Purpose/role: expected `+3 4`.
- Key symbols/config/deps: sign displayed only on first conversion.
- Risks/study: straightforward.

### `sources/base-system/gawk/test/pid.awk`
- Purpose/role: validates `PROCINFO["pid"]`/`["ppid"]` against passed expected values.
- Key symbols/config/deps: compares against `ok_pid`, `ok_ppid`.
- Risks/study: process metadata portability and test harness wiring.

### `sources/base-system/gawk/test/pid.ok`
- Purpose/role: expected success messages.
- Key symbols/config/deps: `PID ok`, `PPID ok`, `All Done.`
- Risks/study: output absent if mismatch due to environment mismatch.

### `sources/base-system/gawk/test/pid.sh`
- Purpose/role: wrapper script injecting expected PID/PPID and running `pid.awk`.
- Key symbols/config/deps: `-v ok_pid=$$ -v ok_ppid=$1`.
- Risks/study: shell parent/child process model assumptions.

### `sources/base-system/gawk/test/pipeio1.awk`
- Purpose/role: regression for pipe close side-effects causing looping/misrouting.
- Key symbols/config/deps: two commands `cmd1`, `cmd2`; `getline` and `close(cmd2)` within loop.
- Risks/study: command pipe identity management and close semantics.

### `sources/base-system/gawk/test/pipeio1.ok`
- Purpose/role: expected output showing no infinite loop and specific read behavior.
- Key symbols/config/deps: lines `1 2` then ` 2`.
- Risks/study: subtle expected second-line formatting.

### `sources/base-system/gawk/test/pipeio2.awk`
- Purpose/role: second regression around multiple shell pipes and explicit `close()` in loop.
- Key symbols/config/deps: reads from `com`, transforms each line with dynamic `sed` command `com_tr`.
- Risks/study: closing one pipe must not implicitly close another.

### `sources/base-system/gawk/test/pipeio2.in`
- Purpose/role: calendar-like input for line-wise pipe processing.
- Key symbols/config/deps: January 1997 sample.
- Risks/study: spacing preserved, affects output normalization.

### `sources/base-system/gawk/test/pipeio2.ok`
- Purpose/role: expected transformed lines with digits replaced by dots.
- Key symbols/config/deps: quoted command echo + transformed line pairs.
- Risks/study: shell quoting/whitespace differences across platforms.

### `sources/base-system/gawk/test/pma.ok`
- Purpose/role: oracle for companion script not shown; output has two lines `1`, `2`.
- Key symbols/config/deps: minimal expected stdout.
- Risks/study: missing source context limits interpretation.

### `sources/base-system/gawk/test/posix.awk`
- Purpose/role: broad POSIX conformance/behavior checks for numeric-string comparison, OFMT/CONVFMT warnings, and FS switching.
- Key symbols/config/deps: 15 labeled tests, uses `+`-prefixed strings and format changes.
- Risks/study: documents deliberate gawk behavior under POSIX mode constraints.

### `sources/base-system/gawk/test/posix.in`
- Purpose/role: single input record for field-splitting tests #14/#15.
- Key symbols/config/deps: `1:2,3 4`.
- Risks/study: mixed separators for FS switch behavior.

### `sources/base-system/gawk/test/posix.ok`
- Purpose/role: full expected transcript for all 15 tests including warnings.
- Key symbols/config/deps: key assertions on string-vs-number comparisons and format warnings.
- Risks/study: warning text and exact test order tightly coupled.

### `sources/base-system/gawk/test/posix2008sub.awk`
- Purpose/role: tests POSIX-2008 replacement-string escaping semantics in `sub()`.
- Key symbols/config/deps: replacement contains `&`, `\&`, and varying backslashes.
- Risks/study: high-value for backslash processing correctness.

### `sources/base-system/gawk/test/posix2008sub.ok`
- Purpose/role: expected transformed text showing exact escape interpretation.
- Key symbols/config/deps: validates where `&` expands to match vs literal ampersand.
- Risks/study: extremely escape-sensitive; easy regression spotter.

### `sources/base-system/gawk/test/posix_compare.awk`
- Purpose/role: compares strings containing embedded NUL (`\0`) under `<`/`>` operators.
- Key symbols/config/deps: helper `print_str`, `do_compare`, 12 test vectors.
- Risks/study: ensures comparisons are length/content aware past NUL.

### `sources/base-system/gawk/test/posix_compare.ok`
- Purpose/role: expected truth table for all 12 comparisons.
- Key symbols/config/deps: printed escaped representation (`abc\0z...`).
- Risks/study: platform/runtime string internals regression detector.

### `sources/base-system/gawk/test/poundbang.awk`
- Purpose/role: shebang (`#!`) handling test in awk source.
- Key symbols/config/deps: first line interpreter directive, action `{ print }`.
- Risks/study: parser must ignore shebang as comment-like line.

### `sources/base-system/gawk/test/prdupval.awk`
- Purpose/role: verifies repeated field references and concatenation do not corrupt values.
- Key symbols/config/deps: `print NF, $NF, "abc" $NF`.
- Risks/study: potential temp-value lifetime issues.

### `sources/base-system/gawk/test/prdupval.in`
- Purpose/role: one-word input for `NF=1` scenario.
- Key symbols/config/deps: `one`.
- Risks/study: minimal.

### `sources/base-system/gawk/test/prdupval.ok`
- Purpose/role: expected `1 one abcone`.
- Key symbols/config/deps: demonstrates duplicate `$NF` reads stable.
- Risks/study: catches stale pointer reuse bugs.

### `sources/base-system/gawk/test/prec.awk`
- Purpose/role: operator precedence/evaluation test with field references and unary plus/minus.
- Key symbols/config/deps: `$+i++`, `$- -i++`.
- Risks/study: parser precedence corners for `$` and unary operators.

### `sources/base-system/gawk/test/prec.ok`
- Purpose/role: expected output `1`.
- Key symbols/config/deps: side effects still produce valid record.
- Risks/study: compact but opaque; useful as regression sentinel.

### `sources/base-system/gawk/test/printf-corners-mpfr.ok`
- Purpose/role: MPFR-mode oracle for extensive `printf` corner cases.
- Key symbols/config/deps: mirrors non-MPFR expected lines.
- Risks/study: backend-specific acceptance baseline.

### `sources/base-system/gawk/test/printf-corners.awk`
- Purpose/role: exhaustive corner-case test for `printf` flags, precision, width, NaN/Inf, positional args.
- Key symbols/config/deps: dozens of formats including `%#`, `%+`, `% `, `%a/%A`, `%3$*2$.*1$d`.
- Risks/study: high regression coverage; also checks edge policy choices.

### `sources/base-system/gawk/test/printf-corners.ok`
- Purpose/role: expected output list for all `printf-corners.awk` cases.
- Key symbols/config/deps: includes empty outputs, spacing, case variants.
- Risks/study: whitespace-sensitive oracle.

### `sources/base-system/gawk/test/printf0.awk`
- Purpose/role: checks empty-argument `printf` compatibility behavior.
- Key symbols/config/deps: bare `printf` then `print "X"`.
- Risks/study: parser/runtime permissiveness vs other awk variants.

### `sources/base-system/gawk/test/printf0.ok`
- Purpose/role: expected visible output only from second print.
- Key symbols/config/deps: `X`.
- Risks/study: confirms bare `printf` emits nothing and no error.

### `sources/base-system/gawk/test/printf1.awk`
- Purpose/role: targeted `printf` formatting checks from historic bug discussion.
- Key symbols/config/deps: formats `%8.5d`, `%#o`, `%#.0o`, `%5.0d`.
- Risks/study: ensures zero handling and alternate form conformance.

### `sources/base-system/gawk/test/printf1.ok`
- Purpose/role: expected formatted lines for each format/data pair.
- Key symbols/config/deps: empty result for `%.0d` with 0, padded blank for `%5.0d`.
- Risks/study: good reference for C-like printf corner behavior in awk.

### `sources/base-system/gawk/test/printfbad1.awk`
- Purpose/role: regression source documenting internal errors; active line tests insufficient positional args in `printf`.
- Key symbols/config/deps: `printf("%3$*10$.*1$s\n", 20, 10, "hello")`.
- Risks/study: should report fatal user error, not internal abort.

### `sources/base-system/gawk/test/printfbad1.ok`
- Purpose/role: expected fatal diagnostic for missing argument in positional format.
- Key symbols/config/deps: pinpointed caret and `EXIT CODE: 2`.
- Risks/study: message formatting exactness.

### `sources/base-system/gawk/test/printfbad2.awk`
- Purpose/role: tests dynamic format-string hazards from data content.
- Key symbols/config/deps: `printf ($2 "\n")` with `FS="a"`.
- Risks/study: unknown specifier warnings and literal `%%` width warning handling.

### `sources/base-system/gawk/test/printfbad2.in`
- Purpose/role: crafted input containing percent sequences.
- Key symbols/config/deps: `a%28b%29%c`.
- Risks/study: split behavior yields format string `%28b%29%c`.

### `sources/base-system/gawk/test/printfbad2.ok`
- Purpose/role: expected warnings and sanitized output.
- Key symbols/config/deps: warns on unknown `b` and width ignored for `%%`.
- Risks/study: relies on warning emission order.

### `sources/base-system/gawk/test/printfbad3.awk`
- Purpose/role: regression for stale base state across successive `%x` formats.
- Key symbols/config/deps: `printf(">>%.0x<< >>%#x<< >>%#x<<\n", 0, 167, 167)`.
- Risks/study: ensures first conversion does not corrupt later alternate-hex output.

### `sources/base-system/gawk/test/printfbad3.ok`
- Purpose/role: expected correct `0xa7` outputs after empty first field.
- Key symbols/config/deps: `>><< >>0xa7<< >>0xa7<<`.
- Risks/study: catches formatter state leakage bugs.

### `sources/base-system/gawk/test/printfbad4.awk`
- Purpose/role: validates fatal error when mixing positional and non-positional formats incorrectly.
- Key symbols/config/deps: `%03$*d %2$d`.
- Risks/study: format parser consistency checks.

### `sources/base-system/gawk/test/printfbad4.ok`
- Purpose/role: expected fatal message requiring all formats use `count$` or none.
- Key symbols/config/deps: `EXIT CODE: 2`.
- Risks/study: strict conformance behavior.

### `sources/base-system/gawk/test/printfchar.awk`
- Purpose/role: `%c` conversion from associative index string key.
- Key symbols/config/deps: array key `65`, iterate `for (i in x) printf "%c\n", i`.
- Risks/study: key may be string `"65"`; `%c` should use numeric conversion.

### `sources/base-system/gawk/test/printfchar.ok`
- Purpose/role: expected character `6` (first char of string key), documenting gawk behavior.
- Key symbols/config/deps: non-obvious result.
- Risks/study: highlights string-vs-number `%c` conversion nuance.

### `sources/base-system/gawk/test/printfloat.awk`
- Purpose/role: large combinatorial generator for float-format `sprintf` behavior.
- Key symbols/config/deps: nested loops over flags/width/precision/specifiers; outputs format/result/data.
- Risks/study: huge output volume; typically for manual/spot audits or redirected comparison.

### `sources/base-system/gawk/test/printhuge.awk`
- Purpose/role: checks `%c` handling for very large integer reduced to byte range.
- Key symbols/config/deps: `(0xffffff00+255)` then `sprintf("%c", ...)`.
- Risks/study: signedness/overflow/encoding behavior around high codepoints.

### `sources/base-system/gawk/test/printhuge.ok`
- Purpose/role: expected single non-ASCII replacement-like glyph.
- Key symbols/config/deps: rendered character depends on locale/terminal.
- Risks/study: display-dependent; byte-level comparison preferable.

### `sources/base-system/gawk/test/printlang.awk`
- Purpose/role: diagnostic helper to print locale env vars.
- Key symbols/config/deps: `ENVIRON["LC_ALL"]`, `ENVIRON["LANG"]`.
- Risks/study: contextual tool for locale-sensitive test debugging.

### `sources/base-system/gawk/test/prmarscl.awk`
- Purpose/role: fatal error case passing scalar where array parameter expected.
- Key symbols/config/deps: `function test(a){print a[1]}` called with scalar `j`.
- Risks/study: runtime type-check enforcement.

### `sources/base-system/gawk/test/prmarscl.ok`
- Purpose/role: expected fatal scalar-as-array diagnostic.
- Key symbols/config/deps: `EXIT CODE: 2`.
- Risks/study: guards against unsafe implicit conversions.

### `sources/base-system/gawk/test/prmreuse.awk`
- Purpose/role: regression for parameter/scratch variable reuse across function calls.
- Key symbols/config/deps: `dummy(arg)` then `legit(scratch)` using `split`.
- Risks/study: symbol table cleanup/lifetime correctness.

### `sources/base-system/gawk/test/prmreuse.ok`
- Purpose/role: expected empty output (success/no crash).
- Key symbols/config/deps: blank oracle.
- Risks/study: silent pass; mainly stability check.

### `sources/base-system/gawk/test/procinfs.awk`
- Purpose/role: verifies `PROCINFO["FS"]` reflects active field-splitting mode.
- Key symbols/config/deps: switch to `FIELDWIDTHS`, then back via `FS=FS`.
- Risks/study: metadata synchronization between core vars and PROCINFO.

### `sources/base-system/gawk/test/procinfs.ok`
- Purpose/role: expected mode transitions: `FS -> FIELDWIDTHS -> FS`.
- Key symbols/config/deps: three status lines.
- Risks/study: conformance for introspection APIs.

### `sources/base-system/gawk/test/profile0.awk`
- Purpose/role: minimal source for profiling pretty-printer showing implicit print action.
- Key symbols/config/deps: pattern-only `NR == 1`.
- Risks/study: validates profile instrumentation inserts action block.

### `sources/base-system/gawk/test/profile0.in`
- Purpose/role: two-line input for profile count example.
- Key symbols/config/deps: `line 1`, `line 2`.
- Risks/study: simple.

### `sources/base-system/gawk/test/profile0.ok`
- Purpose/role: expected profile report with execution counts.
- Key symbols/config/deps: shows rule matched once, tested twice.
- Risks/study: count formatting stability.

### `sources/base-system/gawk/test/profile10.awk`
- Purpose/role: stress source for pretty-printer comment preservation across all major control structures.
- Key symbols/config/deps: if/else, while, do/while, for, switch with many inline comments.
- Risks/study: comment anchoring and brace normalization.

### `sources/base-system/gawk/test/profile10.ok`
- Purpose/role: canonical formatted output for `profile10.awk`.
- Key symbols/config/deps: retains comments while normalizing block layout.
- Risks/study: verifies deterministic formatting rules.

### `sources/base-system/gawk/test/profile11.awk`
- Purpose/role: mega corpus of comment-placement edge cases across constructs/functions/load directives.
- Key symbols/config/deps: many mini-program fragments merged in one file.
- Risks/study: comprehensive parser/printer comment-retention benchmark.

### `sources/base-system/gawk/test/profile11.ok`
- Purpose/role: expected normalized output from that mega corpus.
- Key symbols/config/deps: comment repositioning policy evident.
- Risks/study: very brittle but high-value for pretty-printer regressions.

### `sources/base-system/gawk/test/profile12.awk`
- Purpose/role: profile behavior with mixed implicit and explicit print actions.
- Key symbols/config/deps: `NR==1`, `NR==2 {print}`, `NR==3 {print $0}`.
- Risks/study: ensures implicit action preserved in profile output/execution.

### `sources/base-system/gawk/test/profile12.in`
- Purpose/role: four input lines to trigger first three rules.
- Key symbols/config/deps: `Line 1`..`Line 4`.
- Risks/study: straightforward.

### `sources/base-system/gawk/test/profile12.ok`
- Purpose/role: expected printed first three lines.
- Key symbols/config/deps: line 4 omitted.
- Risks/study: checks rule matching boundaries.

### `sources/base-system/gawk/test/profile13.awk`
- Purpose/role: pretty-printer normalization of `printf` syntax variants to same form.
- Key symbols/config/deps: `printf "..." >` and `printf("...") >`.
- Risks/study: canonicalization of function-call style.

### `sources/base-system/gawk/test/profile13.ok`
- Purpose/role: expected normalized output with parenthesized `printf` both times.
- Key symbols/config/deps: identical statements.
- Risks/study: syntax rewriting consistency.

### `sources/base-system/gawk/test/profile14.awk`
- Purpose/role: namespace-heavy prettyprint “weirdness” reproducer with comments and mixed style.
- Key symbols/config/deps: `@namespace` switches, functions `tstlib/libfunc/overridefunc`.
- Risks/study: ordering/comment attachment anomalies investigation.

### `sources/base-system/gawk/test/profile14.ok`
- Purpose/role: expected (possibly surprising) canonical form of profile14.
- Key symbols/config/deps: reordered namespace/function blocks and comment relocation.
- Risks/study: documents current formatter behavior, even if non-intuitive.

### `sources/base-system/gawk/test/profile15.awk`
- Purpose/role: tests function ordering and namespace block emission in pretty-printer.
- Key symbols/config/deps: awk namespace funcs plus `@namespace "nnn"` and `"bbb"`.
- Risks/study: verifies deterministic sorting/grouping.

### `sources/base-system/gawk/test/profile15.ok`
- Purpose/role: expected reordered output (`nnn` before `zzzz`, namespace block order changed).
- Key symbols/config/deps: canonical function arrangement.
- Risks/study: ensures order rules remain stable.

### `sources/base-system/gawk/test/profile16.awk`
- Purpose/role: checks pretty-printer preserves qualified function definitions and cross-namespace calls.
- Key symbols/config/deps: call `foo::foo_bar()` and `foofoo::xxx()`, define `function foofoo::xxx()`.
- Risks/study: qualified-name parse/print fidelity.

### `sources/base-system/gawk/test/profile16.ok`
- Purpose/role: expected output identical to source structure.
- Key symbols/config/deps: unchanged namespace + function qualifiers.
- Risks/study: regression if printer strips/rewrites qualifiers.

### `sources/base-system/gawk/test/profile17.awk`
- Purpose/role: switch-case comment placement test, including fallthrough and brace-on-next-line style.
- Key symbols/config/deps: two switch blocks with comments A/B etc.
- Risks/study: comment attachment around switch braces/cases.

### `sources/base-system/gawk/test/profile17.ok`
- Purpose/role: expected normalized switch formatting and comment relocation.
- Key symbols/config/deps: second switch converted to brace-on-same-line form.
- Risks/study: preserves semantic fallthrough while reformatting.

### `sources/base-system/gawk/test/profile2.ok`
- Purpose/role: profile-count oracle for a larger xref-like awk program (source not included here).
- Key symbols/config/deps: execution counts for rules and functions `asplit`, `inarray`, `lex`.
- Risks/study: useful for performance/coverage baselining; tightly coupled to specific input/workload.

### `sources/base-system/gawk/test/profile3.awk`
- Purpose/role: tests profiling with indirect function calls (`@the_func(...)`).
- Key symbols/config/deps: variable `the_func="p"` and function `p`.
- Risks/study: indirect-call attribution in profile output.

### `sources/base-system/gawk/test/profile3.ok`
- Purpose/role: expected profile report containing begin rule and function block with counts.
- Key symbols/config/deps: confirms indirect call executed once.
- Risks/study: profile formatting/counters.

### `sources/base-system/gawk/test/profile4.awk`
- Purpose/role: parser/printer test for concatenation, assignments-in-expressions, and precedence combinations.
- Key symbols/config/deps: expressions like `("foo" (c="bar"))`, `((c=tolower("FOO")) in JUNK)`.
- Risks/study: ensures AST preserves nuanced precedence.

### `sources/base-system/gawk/test/profile4.ok`
- Purpose/role: expected pretty-printed output identical in semantics/layout to input.
- Key symbols/config/deps: expression parentheses retained.
- Risks/study: good sentinel for precedence-preserving formatter behavior.

