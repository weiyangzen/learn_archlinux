# Research: sources/base-system/gawk/test/inplace2bcomp.2.orig.ok

Source group: `group-002178-922c8144ed27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/test/funstack.awk`
- **Purpose:** Large regression script (historical `journal-toc.awk`) that parses BibTeX, normalizes TeX/HTML, and emits TOC output in plain text or HTML.
- **Important symbols/config:** `HTML`, `INDENT`, `BIBFILEURL`, `Month_expansion`, `Font_cmd_map`, `Font_decl_map`, parsing handlers (`do_Article`, `do_String`, `do_end_entry`), conversion pipeline (`TeX_to_HTML*`, `html_*` helpers).
- **Dependencies/integration:** Assumes `bibclean -max-width 0` formatting; relies on shell commands in `html_header` (`hostname`, `date`, `ypcat`, `grep`, `awk`); paired with `funstack.in` and expected warnings in `funstack.ok`.
- **Risks/study notes:** Regex escapes are intentionally old-style and warning-prone; parser is line-structured and brittle to multiline/non-quoted BibTeX fields; performance optimizations (`Body[]`, `html_length` minimization) are explicit and test-relevant.

### `sources/base-system/gawk/test/funstack.in`
- **Purpose:** Realistic BibTeX corpus used as stress input for `funstack.awk`, including `@Preamble`, many `@String` abbreviations, and non-`@Article` entry.
- **Integration role:** Exercises parser assumptions (single-line key/value, abbreviations, TeX escapes, long fields).
- **Risks/study notes:** Input is intentionally noisy/large to expose fragile parsing and encoding edge cases.

### `sources/base-system/gawk/test/funstack.ok`
- **Purpose:** Expected stderr warnings from running `funstack.awk`.
- **Integration role:** Pins compatibility behavior around legacy regex escape handling.
- **Risks/study notes:** Warnings are part of expected output; “cleanup” refactors could break this test by removing/changing diagnostics.

### `sources/base-system/gawk/test/fwtest.awk`
- **Purpose:** Minimal `FIELDWIDTHS` fixed-field split test.
- **Key symbols/config:** `FIELDWIDTHS="1 1 1"`, prints `NF` and first 3 fields.
- **Integration/risk:** Validates parser enters fixed-width mode and sets `NF` correctly for exact-width line.

### `sources/base-system/gawk/test/fwtest.in`
- **Purpose:** Single record `abc` for `fwtest.awk`.
- **Integration/risk:** Exact length maps to three one-char fields; good baseline for `FIELDWIDTHS`.

### `sources/base-system/gawk/test/fwtest.ok`
- **Purpose:** Expected output `3 a b c`.
- **Risk note:** Confirms no delimiter-based splitting fallback.

### `sources/base-system/gawk/test/fwtest2.awk`
- **Purpose:** Embedded bug-report fixture documenting `FIELDWIDTHS` parsing issue from mailing list.
- **Key symbols/config:** Script body in comments sets `FIELDWIDTHS="15 15 15"` and prints 3 numeric columns.
- **Integration/risk:** Mostly archival context; the executable test content is the attached data interpretation story.

### `sources/base-system/gawk/test/fwtest2.in`
- **Purpose:** 3-column fixed-width numeric rows.
- **Integration:** Input for width-based extraction with aligned spacing.
- **Risk:** Whitespace sensitivity is intentional.

### `sources/base-system/gawk/test/fwtest2.ok`
- **Purpose:** Expected parsed rows (`x y z ...`) with preserved numeric signs/alignment.
- **Risk:** Confirms fixed-width parse stability across many lines.

### `sources/base-system/gawk/test/fwtest3.awk`
- **Purpose:** Tests advanced `FIELDWIDTHS` syntax with skip prefixes (`2:13` forms).
- **Key symbols:** `FIELDWIDTHS = "2:13 2:13 2:13"`; prints fields delimited by `|`.
- **Risk:** Verifies skip-width semantics and leading space handling.

### `sources/base-system/gawk/test/fwtest3.in`
- **Purpose:** Same numeric corpus as fwtest2 for alternate width syntax.
- **Integration:** Ensures equivalent data extraction with skip notation.

### `sources/base-system/gawk/test/fwtest3.ok`
- **Purpose:** Expected `|`-separated output without some leading spaces.
- **Risk:** Encodes exact trimming/field-boundary semantics for `n:m` widths.

### `sources/base-system/gawk/test/fwtest4.awk`
- **Purpose:** Single-width extraction smoke test.
- **Key config:** `FIELDWIDTHS="5"`; prints `$1`.
- **Risk:** Confirms truncation at first width, not full-line capture.

### `sources/base-system/gawk/test/fwtest4.in`
- **Purpose:** `1234567890` input.
- **Integration:** Overlong line for truncation behavior.

### `sources/base-system/gawk/test/fwtest4.ok`
- **Purpose:** Expected `12345`.
- **Risk:** Guards against accidental remainder concatenation.

### `sources/base-system/gawk/test/fwtest5.awk`
- **Purpose:** Tests `NF` with insufficient/exact/excess input under fixed widths.
- **Key config:** `FIELDWIDTHS="2 3 4"`, print `NF`.
- **Risk:** Ensures partial fields count correctly.

### `sources/base-system/gawk/test/fwtest5.in`
- **Purpose:** Four lines of increasing length.
- **Integration:** Drives `NF` transitions from 1→2→3.

### `sources/base-system/gawk/test/fwtest5.ok`
- **Purpose:** Expected `NF`: `1,2,3,3`.
- **Risk:** Verifies no phantom extra field for trailing characters past spec.

### `sources/base-system/gawk/test/fwtest6.awk`
- **Purpose:** Tests `*` width handling and invalid placement detection.
- **Key config:** `FIELDWIDTHS="2 2 * "` in `BEGIN`; invalid `FIELDWIDTHS="2 * 2"` in `END`.
- **Risk:** Confirms runtime fatal when `*` is not last designator.

### `sources/base-system/gawk/test/fwtest6.in`
- **Purpose:** One mixed alnum line for `2 2 *`.
- **Integration:** Validates third field captures remainder.

### `sources/base-system/gawk/test/fwtest6.ok`
- **Purpose:** Expected successful parse line, then fatal error in `END`.
- **Risk:** Asserts both normal and failure paths in one test.

### `sources/base-system/gawk/test/fwtest7.awk`
- **Purpose:** Tests `FIELDWIDTHS` with `1:*` remainder capture after skip.
- **Key config:** `FIELDWIDTHS="2 1:*"`.
- **Risk:** Ensures skip+rest syntax composes correctly.

### `sources/base-system/gawk/test/fwtest7.in`
- **Purpose:** Alphabetic sequence input.
- **Integration:** Easy visual boundary check.

### `sources/base-system/gawk/test/fwtest7.ok`
- **Purpose:** Expected `ab defghijklmn`.
- **Risk:** Guards interpretation of `1:*` as skip-one then consume rest.

### `sources/base-system/gawk/test/fwtest8.awk`
- **Purpose:** Negative-width validation test.
- **Key config:** `FIELDWIDTHS="2:1 3:-1 4"`.
- **Risk:** Should fail parser validation.

### `sources/base-system/gawk/test/fwtest8.in`
- **Purpose:** Short tokenized string.
- **Integration:** Not consumed due parse failure.

### `sources/base-system/gawk/test/fwtest8.ok`
- **Purpose:** Expected fatal invalid `FIELDWIDTHS` message.
- **Risk:** Pins error wording/path for bad field specs.

### `sources/base-system/gawk/test/genpot.awk`
- **Purpose:** i18n extraction edge case for `--gen-pot` line breaking.
- **Key symbol:** `_ "..."` translatable string.
- **Risk:** Targets historical off-by-one split bug.

### `sources/base-system/gawk/test/genpot.ok`
- **Purpose:** Expected `.pot` msgid split across lines.
- **Risk:** Confirms no letter loss at break boundary.

### `sources/base-system/gawk/test/gensub.awk`
- **Purpose:** Broad `gensub` behavior test: capture groups, nth/global replacement, no-match passthrough.
- **Key symbols:** `gensub(re, repl, how, target)` with numeric and `"global"`.
- **Risk:** Verifies capture backrefs (`\\1..\\3`) and default `$0` operation.

### `sources/base-system/gawk/test/gensub.in`
- **Purpose:** Two repeated token lines.
- **Integration:** Drives nth and global substitution tests.

### `sources/base-system/gawk/test/gensub.ok`
- **Purpose:** Expected transformed lines and unchanged final string.
- **Risk:** Ensures no mutation when pattern absent.

### `sources/base-system/gawk/test/gensub2.awk`
- **Purpose:** Tests coercion of third `gensub` argument (number/string/invalid string).
- **Risk:** Invalid `how="a"` should warn then act as `1`.

### `sources/base-system/gawk/test/gensub2.ok`
- **Purpose:** Expected outputs plus warning text.
- **Risk:** Warning behavior is part of contract.

### `sources/base-system/gawk/test/gensub3.awk`
- **Purpose:** Regression for `$0=$0` reparse interactions with stored copy and END output.
- **Risk:** Ensures record rewrite doesn’t corrupt plain assignment path.

### `sources/base-system/gawk/test/gensub3.in`
- **Purpose:** `apple` then `pear`.
- **Integration:** Only first line matches branch.

### `sources/base-system/gawk/test/gensub3.ok`
- **Purpose:** Expected retained `apple`.
- **Risk:** Confirms variable persistence post-record loop.

### `sources/base-system/gawk/test/gensub4.awk`
- **Purpose:** Tests replacement string ending with backslash.
- **Risk:** Escaping correctness in `gensub` output.

### `sources/base-system/gawk/test/gensub4.ok`
- **Purpose:** Expected literal `b\`.
- **Risk:** Prevents accidental escape swallowing.

### `sources/base-system/gawk/test/gensub5.awk`
- **Purpose:** Regex class/backreference test over quoted tokens.
- **Key regex:** `/"([^[:blank:]]*)"/`.
- **Risk:** Verifies class handling and global substitutions.

### `sources/base-system/gawk/test/gensub5.in`
- **Purpose:** Three quoted tokens.
- **Integration:** Multi-match line.

### `sources/base-system/gawk/test/gensub5.ok`
- **Purpose:** Expected bracketed tokens `[a] [b] [c]`.
- **Risk:** Confirms replacement around captured groups.

### `sources/base-system/gawk/test/getfile.awk`
- **Purpose:** Exercises `get_file()` extension behavior, error modes, and BEGINFILE/ENDFILE interaction.
- **Key symbols:** `get_file(cmd, type, -1, res)`, `res["input_name"]`, `ERRNO`.
- **Dependencies/integration:** Uses shell pipes (`echo ...`), and `basename()` helper.
- **Risk:** Sensitive to I/O state and rule trigger ordering.

### `sources/base-system/gawk/test/getfile.ok`
- **Purpose:** Expected warnings/results for invalid type, successful pipe open, BEGINFILE/ENDFILE side effects.
- **Risk:** Locks down nuanced API semantics and stream lifecycle.

### `sources/base-system/gawk/test/getline.awk`
- **Purpose:** Operator precedence / parse ambiguity tests for `getline` with expressions.
- **Key patterns:** `getline x y`, `getline x + 1`, `cmd | getline x - 2`, string concatenation before pipe.
- **Risk:** Guards grammar and precedence behavior across I/O forms.

### `sources/base-system/gawk/test/getline.in`
- **Purpose:** Three-line stdin input (`A/B/C`).
- **Integration:** Feeds first three `getline` tests.

### `sources/base-system/gawk/test/getline.ok`
- **Purpose:** Expected coercion results (`1s`, `2`, `-1`) and concatenation test output.
- **Risk:** Encodes historical parsing quirks.

### `sources/base-system/gawk/test/getline2.awk`
- **Purpose:** Simple read-loop sanity (`while (getline > 0) print`).
- **Risk:** Baseline for self-feeding script tests.

### `sources/base-system/gawk/test/getline2.ok`
- **Purpose:** Expected echo of script content when script itself is input in harness.
- **Risk:** Ensures loop termination and print behavior.

### `sources/base-system/gawk/test/getline3.awk`
- **Purpose:** Regression for `cmd | getline x y` expression value semantics.
- **Risk:** Confirms arithmetic/concat effect in `print (cmd | getline x y)` after close.

### `sources/base-system/gawk/test/getline3.ok`
- **Purpose:** Expected `17`.
- **Risk:** This is a precise parse/evaluation signature.

### `sources/base-system/gawk/test/getline4.awk`
- **Purpose:** `getline` into field reference inside `END`.
- **Risk:** Checks legal but odd field-target update path at EOF.

### `sources/base-system/gawk/test/getline4.in`
- **Purpose:** One line with leading space and two fields.
- **Integration:** Input for END behavior.

### `sources/base-system/gawk/test/getline4.ok`
- **Purpose:** Expected unchanged line output.
- **Risk:** Confirms END-stage getline doesn’t corrupt final `$0` print path.

### `sources/base-system/gawk/test/getline5.awk`
- **Purpose:** Regression for counted reads with `getline a[++c] < "f"` off-by-one.
- **Dependencies:** Uses temp file via `system`.
- **Risk:** Historically changed between gawk versions; test pins current count.

### `sources/base-system/gawk/test/getline5.ok`
- **Purpose:** Expected `2`.
- **Risk:** Ensures EOF iteration accounting remains stable.

### `sources/base-system/gawk/test/getlnbuf.awk`
- **Purpose:** Reproduction for text mangling with `getline temp` around marker `@K@CODE`.
- **Key flow:** For marker lines, print marker + next record directly.
- **Risk:** Buffer integrity across getline/print interleaving.

### `sources/base-system/gawk/test/getlnbuf.in`
- **Purpose:** Large telecom config-like corpus with many `@K@CODE` sections.
- **Integration:** Stress input for buffering correctness.

### `sources/base-system/gawk/test/getlnbuf.ok`
- **Purpose:** Expected pass-through with marker+following-line preserved.
- **Risk:** Prevents dropped/duplicated lines in large-buffer scenarios.

### `sources/base-system/gawk/test/getlndir.awk`
- **Purpose:** Tests `getline` from directory path error handling.
- **Key config:** `SRCDIR` default, `ret = getline x < SRCDIR`, print `ERRNO`.
- **Risk:** Ensures proper `-1` and message propagation.

### `sources/base-system/gawk/test/getlndir.ok`
- **Purpose:** Expected `4, -1, Is a directory`.
- **Risk:** Pins platform-facing errno string behavior in test env.

### `sources/base-system/gawk/test/getlnfa.awk`
- **Purpose:** Syntax-error fixture for malformed `getline` target expression.
- **Risk:** Parser must reject with syntax error.

### `sources/base-system/gawk/test/getlnfa.ok`
- **Purpose:** Expected compile-time syntax diagnostic and exit code 1.
- **Risk:** Confirms grammar rejection path.

### `sources/base-system/gawk/test/getlnhd.awk`
- **Purpose:** Heredoc-in-pipe content test.
- **Key flow:** Builds command string containing `cat <<EOF ... EOF`, reads via pipe and prints.
- **Risk:** Escaping/quote correctness in shell heredoc through awk pipe.

### `sources/base-system/gawk/test/getlnhd.ok`
- **Purpose:** Expected SQL lines with escaped apostrophe.
- **Risk:** Ensures shell/awk roundtrip text fidelity.

### `sources/base-system/gawk/test/getnr2tb.awk`
- **Purpose:** Regression for concatenation/`NR` corruption bug.
- **Key body:** `{ print NR " " 10/NR }`.
- **Risk:** Confirms no dangling-pointer-style corruption in expression evaluation.

### `sources/base-system/gawk/test/getnr2tb.in`
- **Purpose:** 6-line input.
- **Integration:** Produces deterministic `NR` progression.

### `sources/base-system/gawk/test/getnr2tb.ok`
- **Purpose:** Expected correct fractions with `NR` 1..6.
- **Risk:** Core runtime correctness guard.

### `sources/base-system/gawk/test/getnr2tm.awk`
- **Purpose:** Historical `NR` clobbering regression from bug report; script included in comments.
- **Integration:** Input handling path with END arithmetic print.
- **Risk:** Ensures stable `NR` and output regardless of file/stdin source style.

### `sources/base-system/gawk/test/getnr2tm.in`
- **Purpose:** Single-line input `a`.
- **Integration:** Minimal repro input.

### `sources/base-system/gawk/test/getnr2tm.ok`
- **Purpose:** Expected `1 lines in 1 sec...`.
- **Risk:** Verifies no leading garbage / clobbered counter.

### `sources/base-system/gawk/test/gnuops2.awk`
- **Purpose:** Tests GNU word-boundary operators with `_` treated as word constituent.
- **Key regex ops:** `\<`, `\>`, `\y`, `\B`, plus `\w`/`\W`.
- **Risk:** Boundary semantics must align across operators.

### `sources/base-system/gawk/test/gnuops2.ok`
- **Purpose:** Expected all `match` calls return `3`.
- **Risk:** Confirms fixed behavior for underscore edge case.

### `sources/base-system/gawk/test/gnuops3.awk`
- **Purpose:** Tests `\B` behavior in both DFA (`~`) and regex engine (`gsub`).
- **Risk:** Guards matcher consistency.

### `sources/base-system/gawk/test/gnuops3.ok`
- **Purpose:** Expected booleans and transformed string `x x x`.
- **Risk:** Confirms no engine divergence.

### `sources/base-system/gawk/test/gnureops.awk`
- **Purpose:** Comprehensive GNU regex operator acceptance test (`\y \B \< \> \w \W \` \'`).
- **Risk:** Functional sanity and backward-compatibility for GNU-specific regex extensions.

### `sources/base-system/gawk/test/gnureops.ok`
- **Purpose:** All tests print `ok`.
- **Risk:** Any regex engine refactor should preserve this matrix.

### `sources/base-system/gawk/test/greek-8bit.awk`
- **Purpose:** Locale-sensitive Greek sigma casefolding test in 8-bit encoding.
- **Key config:** `IGNORECASE=1`, compares `Σ/σ/ς` byte forms.
- **Risk:** Locale collation/case rules are subtle and platform-dependent.

### `sources/base-system/gawk/test/greek-8bit.ok`
- **Purpose:** Expected true/false matrix for byte-encoded sigma variants.
- **Risk:** Captures non-intuitive final-sigma behavior.

### `sources/base-system/gawk/test/greek-equiv.awk`
- **Purpose:** Equivalence-class `[=x=]` behavior across Greek sigma forms with and without ignorecase.
- **Risk:** Distinguishes equivalence-class semantics from simple casefolding.

### `sources/base-system/gawk/test/greek-equiv.ok`
- **Purpose:** Expected matrix for `IGNORECASE=0/1`.
- **Risk:** Guards locale-aware regex correctness.

### `sources/base-system/gawk/test/greek-utf.awk`
- **Purpose:** UTF Greek sigma case behavior under `IGNORECASE`.
- **Risk:** Unicode fold behavior differs from 8-bit test; both are needed.

### `sources/base-system/gawk/test/greek-utf.ok`
- **Purpose:** Expected true/false relations for `Σ σ ς`.
- **Risk:** Prevents regressions in Unicode case mapping.

### `sources/base-system/gawk/test/gsubasgn.awk`
- **Purpose:** Verifies assigning to function names via `gsub` target is rejected.
- **Key cases:** `gsub(..., test1)`/`test2` invalid; normal variable target valid.
- **Risk:** Parser/symbol-table safeguards around function identifiers.

### `sources/base-system/gawk/test/gsubasgn.ok`
- **Purpose:** Expected compile-time errors for function-as-variable misuse.
- **Risk:** Confirms failure mode and exit code.

### `sources/base-system/gawk/test/gsubind.awk`
- **Purpose:** Tests indirect call restrictions for `gsub`.
- **Key symbols:** `@fun(...)` where `fun="gsub"`.
- **Risk:** Indirect `gsub` only allowed with two args; fatal on three-arg form.

### `sources/base-system/gawk/test/gsubind.ok`
- **Purpose:** First substitution result then fatal diagnostic.
- **Risk:** Locks arity checks for indirect builtins.

### `sources/base-system/gawk/test/gsubnulli18n.awk`
- **Purpose:** Empty-regex `gsub(//,...)` behavior with multibyte Hebrew text.
- **Risk:** Ensures character-boundary, not byte-boundary, insertion counts.

### `sources/base-system/gawk/test/gsubnulli18n.ok`
- **Purpose:** Expected `4 xאxבxגx`.
- **Risk:** Validates Unicode-aware iteration.

### `sources/base-system/gawk/test/gsubtest.awk`
- **Purpose:** Core `gsub` semantics for greedy/empty matches and anchors.
- **Risk:** Empty-match rules are easy to break in regex engine changes.

### `sources/base-system/gawk/test/gsubtest.ok`
- **Purpose:** Expected substitution counts and resulting strings.
- **Risk:** Encodes fundamental replacement algorithm behavior.

### `sources/base-system/gawk/test/gsubtst2.awk`
- **Purpose:** Historical alternation bug reproduction (`$|2` end-anchor in alternation).
- **Risk:** Regression guard for null-string match at end-of-string.

### `sources/base-system/gawk/test/gsubtst2.ok`
- **Purpose:** Expected corrected outputs include trailing `x` where needed.
- **Risk:** Confirms bugfix across grouped alternation variants.

### `sources/base-system/gawk/test/gsubtst3.awk`
- **Purpose:** Data-driven version of alternation bug test (reads regex/input/expected from stdin).
- **Key flow:** `gsub(RE,"x")` then tabular compare.
- **Risk:** Broad coverage of alternation/order combinations.

### `sources/base-system/gawk/test/gsubtst3.in`
- **Purpose:** Regex/input/expected matrix.
- **Integration:** Feeds `gsubtst3.awk`.

### `sources/base-system/gawk/test/gsubtst3.ok`
- **Purpose:** Expected table with no `**BUG**` markers.
- **Risk:** Ensures all listed regex variants are fixed.

### `sources/base-system/gawk/test/gsubtst4.awk`
- **Purpose:** Expanded direct-script variant of alternation/anchor regression, including `{0}` patterns.
- **Risk:** Complements data-driven test; catches parser/runtime differences.

### `sources/base-system/gawk/test/gsubtst4.ok`
- **Purpose:** Expected outputs for all patterns.
- **Risk:** Anchors behavior in POSIX-ish ERE edge cases.

### `sources/base-system/gawk/test/gsubtst5.awk`
- **Purpose:** Bug report repro for character class with many escaped punctuation chars.
- **Key regex:** `/[\ \"-\/\\:;\[\]\@\?\.\,\$]/`.
- **Risk:** Warning-prone escape sequences; ensures replacement result still correct.

### `sources/base-system/gawk/test/gsubtst5.in`
- **Purpose:** Phrase with spaces and punctuation.
- **Integration:** Normalization target.

### `sources/base-system/gawk/test/gsubtst5.ok`
- **Purpose:** Expected warnings + `ThisIsaTitleMyTitle`.
- **Risk:** Warnings preserved while functional output remains correct.

### `sources/base-system/gawk/test/gsubtst6.awk`
- **Purpose:** `\B` regression (DFA vs non-DFA) simplified to one assertion.
- **Risk:** Locale/engine path consistency.

### `sources/base-system/gawk/test/gsubtst6.ok`
- **Purpose:** Expected `a:b:c:d`.
- **Risk:** Confirms non-word-boundary replacement at all internal positions.

### `sources/base-system/gawk/test/gsubtst7.awk`
- **Purpose:** Regression for `gsub` on field values inside loop preserving leading whitespace in printed record.
- **Risk:** Record rebuild side effects in gawk 4.0 era.

### `sources/base-system/gawk/test/gsubtst7.in`
- **Purpose:** Single line with leading space.
- **Integration:** Detects whitespace loss.

### `sources/base-system/gawk/test/gsubtst7.ok`
- **Purpose:** Expected line still starts with space.
- **Risk:** Guards field assignment→`$0` reconstruction behavior.

### `sources/base-system/gawk/test/gsubtst8.awk`
- **Purpose:** Tests modifying special variable `OFS` via `gsub`, then printing fields.
- **Risk:** Confirms mutable separator variables interact predictably with output formatting.

### `sources/base-system/gawk/test/gsubtst8.in`
- **Purpose:** Two records with middle token `bar`/`foo`.
- **Integration:** Demonstrates dynamic OFS replacement effect.

### `sources/base-system/gawk/test/gsubtst8.ok`
- **Purpose:** Expected custom separators (`bar` then `_`).
- **Risk:** Ensures OFS is value-substituted before `print`.

### `sources/base-system/gawk/test/gtlnbufv.awk`
- **Purpose:** Compact variant of `getlnbuf` marker+next-line preservation test.
- **Risk:** Quick-check script for getline buffering integrity.

### `sources/base-system/gawk/test/hello.awk`
- **Purpose:** Minimal include/program-file sentinel (`BEGIN { print "Hello" }`).
- **Integration:** Used by include-duplication tests.
- **Risk:** Distinguishes include semantics from primary program file usage.

### `sources/base-system/gawk/test/hex.awk`
- **Purpose:** Ambiguous token numeric coercion test (`e`, `ex`, `x`, octal-like forms).
- **Risk:** Parser and numeric conversion corner cases around `0x`, exponent notation, and string concatenation.

### `sources/base-system/gawk/test/hex.ok`
- **Purpose:** Expected coercion/concatenation outputs.
- **Risk:** Freezes subtle lexical interpretation behavior.

### `sources/base-system/gawk/test/hex2.awk`
- **Purpose:** Arithmetic with hex-looking field tokens.
- **Risk:** `0x4` and `-0x4` treated numerically in context.

### `sources/base-system/gawk/test/hex2.in`
- **Purpose:** `0x4`, `-0x4`.
- **Integration:** Numeric addition test lines.

### `sources/base-system/gawk/test/hex2.ok`
- **Purpose:** Expected `7`/`7`.
- **Risk:** Confirms sign/hex parse normalization.

### `sources/base-system/gawk/test/hex3.awk`
- **Purpose:** `strtonum` support for hex float with binary exponent (`0x1p-3`).
- **Risk:** Requires C99-style hexfloat parsing support.

### `sources/base-system/gawk/test/hex3.ok`
- **Purpose:** Expected `0.125`.
- **Risk:** Precision and parser correctness.

### `sources/base-system/gawk/test/hexfloat.awk`
- **Purpose:** Literal hexfloat parsing test in source code.
- **Risk:** Verifies parser accepts mixed-case hex digits and exponents.

### `sources/base-system/gawk/test/hexfloat.ok`
- **Purpose:** Expected numeric outputs in mixed integer/scientific forms.
- **Risk:** Locale/formatting-independent numeric correctness.

### `sources/base-system/gawk/test/hsprint.awk`
- **Purpose:** Exhaustive `sprintf` flag/format matrix based on Harbison & Steele examples.
- **Key symbols:** Combinations of `- + # 0 space` across integer/float/string/char formats.
- **Risk:** High coverage for formatter flag interactions and padding rules.

### `sources/base-system/gawk/test/hsprint.ok`
- **Purpose:** Gold output table for all format combinations.
- **Risk:** Sensitive to any formatting engine changes.

### `sources/base-system/gawk/test/icasefs.awk`
- **Purpose:** Tests interactions between `IGNORECASE`, `FS` assignment timing, and field splitting/split().
- **Risk:** Demonstrates cached vs dynamic regex compilation semantics for FS.

### `sources/base-system/gawk/test/icasefs.ok`
- **Purpose:** Six expected first-field results.
- **Risk:** Guards regressions in FS recompilation logic.

### `sources/base-system/gawk/test/icasers.awk`
- **Purpose:** Tests case-insensitive regex record separator toggling.
- **Key config:** `RS="[[:upper:]\\n]+"`, flip `IGNORECASE` each record.
- **Risk:** RS regex recompilation/stream parsing consistency.

### `sources/base-system/gawk/test/icasers.in`
- **Purpose:** Mixed-case token line.
- **Integration:** Drives two-record output.

### `sources/base-system/gawk/test/icasers.ok`
- **Purpose:** Expected `1111` and `2222`.
- **Risk:** Confirms RS+IGNORECASE interplay.

### `sources/base-system/gawk/test/id.awk`
- **Purpose:** Enumerates `PROCINFO["identifiers"]` and sorts output.
- **Risk:** Verifies runtime identifier classification (scalar/array/builtin/user/untyped).

### `sources/base-system/gawk/test/id.ok`
- **Purpose:** Expected identifier map for current runtime.
- **Risk:** Changes when builtin set or symbol classification changes.

### `sources/base-system/gawk/test/igncdym.awk`
- **Purpose:** Historical bug fixture for toggling `IGNORECASE` with dynamic regex strings.
- **Integration:** Pure program stored in comments; test behavior driven by companion input/ok.
- **Risk:** Regex recompilation when `IGNORECASE` changes.

### `sources/base-system/gawk/test/igncdym.in`
- **Purpose:** Two lines containing `foo` and `bar`.
- **Integration:** Drives match matrix.

### `sources/base-system/gawk/test/igncdym.ok`
- **Purpose:** Expected match positions under alternating ignorecase settings.
- **Risk:** Confirms runtime honors per-iteration `IGNORECASE`.

### `sources/base-system/gawk/test/igncfs.awk`
- **Purpose:** `IGNORECASE=1` with `FS="[^[:lower:]]+"` and field print loop.
- **Risk:** Case-insensitive class behavior in field splitting.

### `sources/base-system/gawk/test/igncfs.in`
- **Purpose:** Mixed-case sentences.
- **Integration:** Demonstrates split boundaries.

### `sources/base-system/gawk/test/igncfs.ok`
- **Purpose:** Expected tokens preserving original case.
- **Risk:** Ensures case-insensitive delimiter matching only.

### `sources/base-system/gawk/test/ignrcas2.awk`
- **Purpose:** Regression for internal error with character class under `IGNORECASE`.
- **Risk:** Stability test for class matcher.

### `sources/base-system/gawk/test/ignrcas2.ok`
- **Purpose:** Expected `OK`.
- **Risk:** Any failure indicates regex engine/class bug.

### `sources/base-system/gawk/test/ignrcas4.awk`
- **Purpose:** Type-coercion test when assigning non-null string numeric-looking value to `IGNORECASE`.
- **Risk:** Ensures truthiness semantics (`"0"` as non-null string) and no NUMCUR confusion.

### `sources/base-system/gawk/test/ignrcas4.ok`
- **Purpose:** Expected `0` then `1`.
- **Risk:** Distinguishes numeric conversion from boolean/string assignment semantics.

### `sources/base-system/gawk/test/ignrcase.awk`
- **Purpose:** Basic `IGNORECASE` test for `sub(/y/,"")` matching `Y`.
- **Risk:** Quick sanity for casefolded regex substitution.

### `sources/base-system/gawk/test/ignrcase.in`
- **Purpose:** `xYz`.
- **Integration:** One-line substitution case.

### `sources/base-system/gawk/test/ignrcase.ok`
- **Purpose:** Expected `xz`.
- **Risk:** Confirms ignorecase works in `sub`.

### `sources/base-system/gawk/test/incdupe.ok`
- **Purpose:** Expected warning when same include loaded twice plus normal execution.
- **Risk:** Include dedup should warn, not crash.

### `sources/base-system/gawk/test/incdupe2.ok`
- **Purpose:** Expected fatal function redefinition on duplicate include conflict.
- **Risk:** Validates symbol conflict diagnostics.

### `sources/base-system/gawk/test/incdupe3.ok`
- **Purpose:** Expected duplicate hello output case.
- **Risk:** Documents scenario where multiple program files intentionally both run.

### `sources/base-system/gawk/test/incdupe4.ok`
- **Purpose:** Fatal when file is both included and used as program file.
- **Risk:** Enforces include/program exclusivity rule.

### `sources/base-system/gawk/test/incdupe5.ok`
- **Purpose:** Same exclusivity fatal as incdupe4.
- **Risk:** Alternate invocation path coverage.

### `sources/base-system/gawk/test/incdupe6.ok`
- **Purpose:** Expected extension warning (`include`) plus fatal include/program conflict without `.awk`.
- **Risk:** Covers extension parsing and resolution path.

### `sources/base-system/gawk/test/incdupe7.ok`
- **Purpose:** Same as incdupe6 (variant invocation).
- **Risk:** Duplicate guard behavior consistency.

### `sources/base-system/gawk/test/inchello.awk`
- **Purpose:** Simple `@include "hello"` wrapper.
- **Integration:** Used by include conflict tests.
- **Risk:** Resolution of include without extension.

### `sources/base-system/gawk/test/inclib.awk`
- **Purpose:** Include library providing `BEGIN` side effect and `sandwich()` function.
- **Integration:** Imported by include tests.
- **Risk:** Used to validate include load and symbol availability.

### `sources/base-system/gawk/test/include.awk`
- **Purpose:** Canonical include usage test (`inclib.awk` + `sandwich` call).
- **Risk:** Verifies include order and function linkage.

### `sources/base-system/gawk/test/include.ok`
- **Purpose:** Expected library message and `abc`.
- **Risk:** Baseline include functionality.

### `sources/base-system/gawk/test/include2.ok`
- **Purpose:** Alternate invocation expected same output as include.ok.
- **Risk:** Confirms include path behavior stability.

### `sources/base-system/gawk/test/indirectbuiltin.awk`
- **Purpose:** Extensive parity test between direct builtins and indirect calls (`@fun`) across math/string/time/regexp/array/I/O.
- **Key symbols:** `print_result`, dynamic names (`fun="sin"` etc.), checks side effects (`$0`, `RSTART/RLENGTH`, arrays).
- **Risk:** Central compatibility suite for indirect builtin dispatch and argument marshalling.

### `sources/base-system/gawk/test/indirectbuiltin.ok`
- **Purpose:** All categories report `pass`.
- **Risk:** Any single fail pinpoints indirect-dispatch regression category.

### `sources/base-system/gawk/test/indirectbuiltin2.awk`
- **Purpose:** Negative tests for indirect builtin arity and namespaced/ext function call.
- **Key symbols:** `@load "ordchr"`, `switch(test)` branches.
- **Risk:** Validates fatal diagnostics for wrong argument counts.

### `sources/base-system/gawk/test/indirectbuiltin2.ok`
- **Purpose:** Expected success for ord call and fatal messages for bad arity cases.
- **Risk:** Error strings are test-significant.

### `sources/base-system/gawk/test/indirectbuiltin3.awk`
- **Purpose:** Indirect `isarray` call inside function with array argument.
- **Risk:** Array passing + indirect call stack correctness.

### `sources/base-system/gawk/test/indirectbuiltin3.ok`
- **Purpose:** Expected `1`.
- **Risk:** Confirms array type preserved through call frames.

### `sources/base-system/gawk/test/indirectbuiltin4.awk`
- **Purpose:** Namespaced builtin indirect call (`awk::gensub`) warning path.
- **Risk:** Third-arg empty-string coercion warning semantics.

### `sources/base-system/gawk/test/indirectbuiltin4.ok`
- **Purpose:** Expected warning about third argument treated as 1.
- **Risk:** Diagnostic stability for namespaced indirect builtins.

### `sources/base-system/gawk/test/indirectbuiltin5.awk`
- **Purpose:** Regression for prior internal crashes/assertions with nested indirect calls.
- **Risk:** Ensures graceful fatal (`patsplit` arg type) instead of internal error.

### `sources/base-system/gawk/test/indirectbuiltin5.ok`
- **Purpose:** Expected printed checkpoints then fatal type error.
- **Risk:** Confirms crash fixed and proper error surfaced.

### `sources/base-system/gawk/test/indirectbuiltin6.awk`
- **Purpose:** Namespaced assignment shadowing (`strtonum = "awk::strtonum"`) and indirect invocation from custom namespace.
- **Risk:** Symbol resolution in namespaced context.

### `sources/base-system/gawk/test/indirectbuiltin6.ok`
- **Purpose:** Empty expected output (no diagnostics).
- **Risk:** Confirms silent success path.

### `sources/base-system/gawk/test/indirectcall.awk`
- **Purpose:** Full function-pointer demo: dynamic aggregation (`sum`, `average`, `sort`, `rsort`) and internal quicksort using indirect comparator calls.
- **Key symbols:** `@the_function`, `@less_than`, `do_sort`, `quicksort`.
- **Integration:** Consumes class/score data from `indirectcall.in`.
- **Risk:** Exercises indirect user-function calls, array mutation, and recursion.

### `sources/base-system/gawk/test/indirectcall.in`
- **Purpose:** Three class records with metrics and function list.
- **Integration:** Drives pointer-dispatch pipeline.

### `sources/base-system/gawk/test/indirectcall.ok`
- **Purpose:** Expected per-class computed stats and sorted lists.
- **Risk:** Validates numeric handling and dynamic dispatch order.

### `sources/base-system/gawk/test/indirectcall2.awk`
- **Purpose:** Simple direct vs indirect builtin equivalence (`sin`, `substr`).
- **Risk:** Smoke test for core `@f(...)` semantics.

### `sources/base-system/gawk/test/indirectcall2.ok`
- **Purpose:** Expected identical pairs of outputs.
- **Risk:** Quick detection of indirect call breakage.

### `sources/base-system/gawk/test/indirectcall3.awk`
- **Purpose:** Defines helper functions illustrating nested indirect calls and workaround; mostly compile/parse fixture.
- **Risk:** Documents previously problematic pattern (`@f1(arg, @f2(arg))`).

### `sources/base-system/gawk/test/indirectcall3.ok`
- **Purpose:** Empty expected output (no execution body).
- **Risk:** Ensures script parses and loads without runtime output.

### `sources/base-system/gawk/test/inf-nan-torture.awk`
- **Purpose:** Numeric coercion matrix for inf/nan-like tokens.
- **Risk:** Distinguishes true infinities/NaNs from ordinary strings with similar prefixes.

### `sources/base-system/gawk/test/inf-nan-torture.in`
- **Purpose:** Mixed tokens: `-inf`, `inform`, `+nan`, numeric literals, etc.
- **Integration:** Conversion test corpus.

### `sources/base-system/gawk/test/inf-nan-torture.ok`
- **Purpose:** Expected per-field original and numeric-coerced values.
- **Risk:** Pins lexer/coercion edge semantics.

### `sources/base-system/gawk/test/inftest.awk`
- **Purpose:** Overflow progression test multiplying by 1000 until comparison fails or limit reached.
- **Risk:** Ensures eventual termination and sensible `+Inf` transition behavior.

### `sources/base-system/gawk/test/inftest.ok`
- **Purpose:** Long expected growth trace ending at `+Inf` and “loop terminated”.
- **Risk:** Highly sensitive to floating backend behavior; key invariant is eventual `+Inf` and termination.

### `sources/base-system/gawk/test/inplace.1.in`
- **Purpose:** First file input for inplace-edit tests (`foo` occurrences).
- **Integration:** Subject for replacement and backup checks.

### `sources/base-system/gawk/test/inplace.2.in`
- **Purpose:** Second input file for inplace-edit multi-file scenarios.
- **Integration:** Checks repeat replacement + untouched text.

### `sources/base-system/gawk/test/inplace.in`
- **Purpose:** Stdin stream for inplace tests.
- **Risk:** Used to verify inplace extension disables editing for `FILENAME=="-"`.

### `sources/base-system/gawk/test/inplace1.1.ok`
- **Purpose:** Expected edited content for file1 (`foo`→`bar`).
- **Integration:** Baseline in-place transform result.

### `sources/base-system/gawk/test/inplace1.2.ok`
- **Purpose:** Expected edited content for file2.
- **Risk:** Multi-file consistency.

### `sources/base-system/gawk/test/inplace1.ok`
- **Purpose:** Expected console output with warning disabling inplace for stdin.
- **Risk:** Confirms safe behavior when mixed stdin + file editing.

### `sources/base-system/gawk/test/inplace2.1.bak.ok`
- **Purpose:** Expected backup of original file1 when backup suffix enabled.
- **Risk:** Backup retention correctness.

### `sources/base-system/gawk/test/inplace2.1.ok`
- **Purpose:** Expected edited file1.
- **Risk:** Edit + backup coexistence.

### `sources/base-system/gawk/test/inplace2.2.bak.ok`
- **Purpose:** Expected original backup for file2.
- **Risk:** Multi-file backup generation.

### `sources/base-system/gawk/test/inplace2.2.ok`
- **Purpose:** Expected edited file2.
- **Risk:** File2 transform correctness.

### `sources/base-system/gawk/test/inplace2.ok`
- **Purpose:** Expected stdout/stderr for inplace mode with backups.
- **Risk:** Same stdin-disable warning path maintained.

### `sources/base-system/gawk/test/inplace2bcomp.1.ok`
- **Purpose:** Post-edit file1 content in backup-compat mode.
- **Risk:** Confirms compatibility naming mode still edits content.

### `sources/base-system/gawk/test/inplace2bcomp.1.orig.ok`
- **Purpose:** Expected `.orig` backup for file1.
- **Risk:** Backup filename convention correctness.

### `sources/base-system/gawk/test/inplace2bcomp.2.ok`
- **Purpose:** Post-edit file2 content.
- **Risk:** Complements `.orig` backup mode.

### `sources/base-system/gawk/test/inplace2bcomp.2.orig.ok`
- **Purpose:** Expected original file2 backup.
- **Risk:** Backup compatibility for second file.

### `sources/base-system/gawk/test/inplace2bcomp.ok`
- **Purpose:** Expected runtime warning/output in backup-compat scenario.
- **Risk:** Maintains stdin-disable invariant.

### `sources/base-system/gawk/test/inplace3.1.bak.ok`
- **Purpose:** Backup file1 from second pass (restore-like scenario).
- **Risk:** Confirms prior edited state preserved before reverse replacement.

### `sources/base-system/gawk/test/inplace3.1.ok`
- **Purpose:** File1 restored (`bar`→`foo`).
- **Risk:** Reverse transform correctness.

### `sources/base-system/gawk/test/inplace3.2.bak.ok`
- **Purpose:** Backup file2 from reverse pass.
- **Risk:** Multi-pass backup correctness.

### `sources/base-system/gawk/test/inplace3.2.ok`
- **Purpose:** File2 restored to `foo`.
- **Risk:** Ensures reversibility.

### `sources/base-system/gawk/test/inplace3.ok`
- **Purpose:** Combined expected outputs for forward and reverse inplace runs.
- **Risk:** Verifies idempotent workflow and consistent stdin warnings.

### `sources/base-system/gawk/test/inplace3bcomp.1.ok`
- **Purpose:** Final file1 after compatibility reverse run.
- **Risk:** `.orig` mode reversibility.

### `sources/base-system/gawk/test/inplace3bcomp.1.orig.ok`
- **Purpose:** Backup snapshot counterpart for file1.
- **Risk:** Backup correctness on reverse pass.

### `sources/base-system/gawk/test/inplace3bcomp.2.ok`
- **Purpose:** Final file2 after reverse.
- **Risk:** Complements file1 behavior.

### `sources/base-system/gawk/test/inplace3bcomp.2.orig.ok`
- **Purpose:** Backup snapshot for file2 reverse pass.
- **Risk:** Backup naming/contents consistency.

### `sources/base-system/gawk/test/inplace3bcomp.ok`
- **Purpose:** Expected console output for both forward/reverse compatibility runs.
- **Risk:** Consolidates two-pass behavior contract.

### `sources/base-system/gawk/test/inpref.awk`
- **Purpose:** Tests argument passing by value around `getline` side effects.
- **Key flow:** `test($0)` prints `x`, `getline`, prints `x` again.
- **Risk:** Ensures function parameter `x` is not auto-updated by subsequent input read.

### `sources/base-system/gawk/test/inpref.in`
- **Purpose:** `hello` then `goodbye`.
- **Integration:** Demonstrates `getline` advances record stream.

### `sources/base-system/gawk/test/inpref.ok`
- **Purpose:** Expected `hello` printed twice.
- **Risk:** Confirms parameter copy semantics.

### `sources/base-system/gawk/test/inputred.awk`
- **Purpose:** Parse test for concatenated string in input redirection (`"file" ".txt"`).
- **Risk:** Operator precedence in redirection expressions.

### `sources/base-system/gawk/test/inputred.ok`
- **Purpose:** Expected `-1.txt` output (getline return + `ERRNO` text concat quirk in harness).
- **Risk:** Captures exact legacy formatting behavior.

### `sources/base-system/gawk/test/intarray.awk`
- **Purpose:** Ensures array indices preserve original string form even after numeric conversion side effects.
- **Key flow:** Insert keys from mixed numeric-like strings, then iterate and compare.
- **Risk:** Prevents canonicalization bugs where `"05"` and `5` collapse unexpectedly.

### `sources/base-system/gawk/test/intarray.ok`
- **Purpose:** Empty expected output (no mismatches).
- **Risk:** Any line indicates key-normalization regression.

### `sources/base-system/gawk/test/intest.awk`
- **Purpose:** Regression for assignment in `in` expression: `((b = 1) in c)`.
- **Risk:** Ensures assignment value survives and prints as `1`.

### `sources/base-system/gawk/test/intest.ok`
- **Purpose:** Expected `0 1`.
- **Risk:** Guards variable clobber bug.

### `sources/base-system/gawk/test/intformat.awk`
- **Purpose:** Deep integer formatting correctness suite (`%d %o %x`, precision, large magnitudes, consistency checks).
- **Key symbols:** `check`, `check_cons`, `formats[]`, `HUGEVAL`.
- **Risk:** Detects rounding/format crashes and huge-value representation issues.

### `sources/base-system/gawk/test/intformat.ok`
- **Purpose:** Expected key lines only (no mismatch diagnostics).
- **Risk:** Silent pass implies broad formatter correctness.

### `sources/base-system/gawk/test/intprec.awk`
- **Purpose:** Precision padding test for integer formats.
- **Risk:** `% .10d` and `% .10x` zero-padding behavior.

### `sources/base-system/gawk/test/intprec.ok`
- **Purpose:** Expected `0000000005:000000000e`.
- **Risk:** Guards formatting flag regressions.

### `sources/base-system/gawk/test/iobug1.awk`
- **Purpose:** Minimal deadlock regression repro mixing open output pipe, EOF file read, then input pipe read.
- **Risk:** Historically hung in pipe wait logic; now should terminate silently.

### `sources/base-system/gawk/test/iobug1.ok`
- **Purpose:** Empty expected output.
- **Risk:** Any hang/failure is regression.

### `sources/base-system/gawk/test/iolint.awk`
- **Purpose:** Exercises `LINT` I/O warnings for conflicting redirection modes across same resource names.
- **Key symbols:** `LINT=1`, mixed `<`, `>`, `>>`, `|`, `|&`, repeated `close`/`fflush`.
- **Risk:** Warning coverage and resource-state tracking correctness.

### `sources/base-system/gawk/test/iolint.ok`
- **Purpose:** Expected warning set plus observable command outputs and close return codes.
- **Risk:** Diagnostics are part of behavior contract.

### `sources/base-system/gawk/test/isarrayunset.awk`
- **Purpose:** Tests `isarray` on unset variable.
- **Risk:** Type introspection baseline.

### `sources/base-system/gawk/test/isarrayunset.ok`
- **Purpose:** Expected `0`.
- **Risk:** Confirms unset is not auto-array.

### `sources/base-system/gawk/test/jarebug.awk`
- **Purpose:** Locale/encoding bug repro (`gsub("��","ERROR")`) over non-ASCII bytes.
- **Risk:** Ensures no unintended substitutions/mangling under Japanese EUC locale runs.

### `sources/base-system/gawk/test/jarebug.in`
- **Purpose:** Input lines containing problematic byte sequences.
- **Integration:** Paired with locale wrapper script.

### `sources/base-system/gawk/test/jarebug.ok`
- **Purpose:** Expected unchanged output.
- **Risk:** Confirms pattern does not falsely match/corrupt input.

### `sources/base-system/gawk/test/jarebug.sh`
- **Purpose:** Harness script to run `jarebug.awk` under available Japanese EUC locales.
- **Dependencies:** `locale -a`, environment `LANG/LC_ALL`.
- **Risk:** Test is locale-conditional; defaults to copying input when locale unavailable.

### `sources/base-system/gawk/test/lc_num1.awk`
- **Purpose:** Locale numeric formatting test for `%'\` thousands-grouping support.
- **Risk:** Portable acceptance: either grouped or plain output is considered pass.

### `sources/base-system/gawk/test/lc_num1.ok`
- **Purpose:** Expected permissive success message.
- **Risk:** Avoids false negatives on libc without quote-flag support.

### `sources/base-system/gawk/test/leaddig.awk`
- **Purpose:** Tests that string `"2E"` is not coerced to numeric exponent literal unintentionally.
- **Risk:** Leading-digit string parsing ambiguity.

### `sources/base-system/gawk/test/leaddig.ok`
- **Purpose:** Expected all comparisons false.
- **Risk:** Guards accidental numeric reinterpretation.

### `sources/base-system/gawk/test/leadnl.awk`
- **Purpose:** Paragraph-mode parsing test (`RS=""`, `FS="\n"`).
- **Risk:** Leading blank lines and record splitting correctness.

### `sources/base-system/gawk/test/leadnl.in`
- **Purpose:** Two multi-line address records separated by blank lines, with initial blank.
- **Integration:** Validates paragraph parsing start conditions.

### `sources/base-system/gawk/test/leadnl.ok`
- **Purpose:** Expected extracted name/address/city lines per record.
- **Risk:** Ensures first empty line does not create spurious record.

### `sources/base-system/gawk/test/lint.awk`
- **Purpose:** Tests runtime assignment to `LINT` enabling/disabling warnings.
- **Key flow:** Toggle `LINT` among `1`, `""`, `"true"`, `0` around `delete` of missing indices.
- **Risk:** Warning emission and “turning off --lint” messages must match semantics.

### `sources/base-system/gawk/test/lint.ok`
- **Purpose:** Expected warning sequence and final `done`.
- **Risk:** Pins lint-control side effects and diagnostic text.

