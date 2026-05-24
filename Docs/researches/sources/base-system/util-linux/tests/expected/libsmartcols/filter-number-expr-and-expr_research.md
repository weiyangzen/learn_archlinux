# Research: sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-expr-and-expr

Source group: `group-009340-ae3848ce0cca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-009340-ae3848ce0cca` Research Notes

### `sources/base-system/util-linux/tests/expected/libsmartcols/continuous-json`
- Purpose: Golden output for continuous JSON mode, where each row is emitted as a standalone JSON object (not one wrapped array).
- Key symbols/config: `count` and `text` fields across 10 records (`0..9`).
- Dependencies/integration: Validates libsmartcols JSON streaming formatter behavior used by test harness.
- Risks/study notes: Parsers expecting a single JSON document may fail; this confirms newline-delimited/concatenated object semantics.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter`
- Purpose: Sentinel success output for generic filter test path.
- Key symbols/config: Literal `...done.` only.
- Dependencies/integration: Confirms filter pipeline initializes/runs without visible row output requirement.
- Risks/study notes: Very low observability; regressions in formatting details could be missed here.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-and`
- Purpose: Tests boolean `&&` with mixed-type operands (`BOOL && NAME`).
- Key symbols/config: Expression header plus rows where `BOOL` is truthy (`1`, `true`, `TRUE`).
- Dependencies/integration: Exercises filter expression parser, truthiness coercion, column lookup.
- Risks/study notes: Confirms case-insensitive boolean text handling and short-circuit truthiness.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-as-string`
- Purpose: Ensures boolean column can be compared to string literal `"0"`.
- Key symbols/config: `expr: BOOL == "0"` with empty match set.
- Dependencies/integration: Type coercion path between boolean and string operands.
- Risks/study notes: Indicates string literal comparison is not equivalent to boolean false in this dataset/config.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-as-string2`
- Purpose: Ensures boolean column compared to string `"1"`.
- Key symbols/config: `expr: BOOL == "1"` with empty match set.
- Dependencies/integration: Same coercion branch as above.
- Risks/study notes: Confirms strict typing/coercion rules differ from numeric/boolean comparisons.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-eq-false`
- Purpose: Boolean equality against keyword `FALSE` (uppercase).
- Key symbols/config: `expr: BOOL == FALSE`; includes `0`, `false`, `FALSE`.
- Dependencies/integration: Parser keyword tokenization + evaluator normalization.
- Risks/study notes: Verifies case-insensitive boolean keyword acceptance.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-eq-false2`
- Purpose: Boolean equality against lowercase `false`.
- Key symbols/config: `expr: BOOL == false`; expected rows identical to uppercase variant.
- Dependencies/integration: Keyword normalization path.
- Risks/study notes: Guards against regressions in lexer case handling.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-eq-false3`
- Purpose: Boolean equality via numeric form (`BOOL == 0`).
- Key symbols/config: Includes `0`, `false`, `FALSE`, and one empty-looking boolean field row.
- Dependencies/integration: Numeric↔boolean coercion and null/empty semantics.
- Risks/study notes: Empty value matching falsey is important and potentially surprising behavior.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-eq-true`
- Purpose: Boolean equality with `TRUE`.
- Key symbols/config: `1`, `true`, `TRUE` rows selected.
- Dependencies/integration: Boolean evaluator canonical true path.
- Risks/study notes: Mirrors false tests for symmetry coverage.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-eq-true2`
- Purpose: Boolean equality with lowercase `true`.
- Key symbols/config: Same row set as uppercase `TRUE`.
- Dependencies/integration: Case-insensitive boolean lexical handling.
- Risks/study notes: Prevents case regression in parsing.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-eq-true3`
- Purpose: Boolean equality using numeric `1`.
- Key symbols/config: Same truthy row set.
- Dependencies/integration: Numeric-to-boolean coercion branch.
- Risks/study notes: Confirms cross-type true equivalence.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-is`
- Purpose: Truthiness test with bare boolean column (`expr: BOOL`).
- Key symbols/config: Returns only truthy rows.
- Dependencies/integration: Unary truthiness evaluation.
- Risks/study notes: Confirms implicit boolean cast for column-only expression.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-ne`
- Purpose: Inequality against false (`BOOL != false`).
- Key symbols/config: Should be equivalent to truthy selection.
- Dependencies/integration: `!=` operator + boolean coercion.
- Risks/study notes: Confirms de Morgan-style expectations for simple bool domain.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-ne2`
- Purpose: Inequality against true (`BOOL != true`).
- Key symbols/config: Should select falsey rows.
- Dependencies/integration: Boolean inequality evaluator.
- Risks/study notes: Complements prior test for full inequality symmetry.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-neg`
- Purpose: Unary negation on boolean column (`!BOOL`).
- Key symbols/config: Includes falsey rows, including empty field.
- Dependencies/integration: Unary `!` semantics and null handling.
- Risks/study notes: Empty values treated falsey, thus selected by negation.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-bool-or`
- Purpose: Logical OR across boolean and string columns (`BOOL || NAME`).
- Key symbols/config: All rows selected because `NAME` is populated.
- Dependencies/integration: Mixed-type OR truthiness path.
- Risks/study notes: Useful to verify non-boolean columns evaluate as truthy when non-empty.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-bad-column`
- Purpose: Negative test for unknown column reference.
- Key symbols/config: `XXX == 100`; explicit init failure messages.
- Dependencies/integration: Column resolver + error reporting in `sample-scols-fromfile`.
- Risks/study notes: Error text is contract-sensitive; changes can break tests.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-bad-float`
- Purpose: Syntax error case for malformed float token (`100 . 5`).
- Key symbols/config: Parse failure message with normalized bison message placeholder.
- Dependencies/integration: Lexer/parser diagnostics.
- Risks/study notes: Placeholder removes parser-version noise for stable expectations.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-bad-number`
- Purpose: Syntax error for invalid number literal (`1y0`).
- Key symbols/config: Parse failure expected.
- Dependencies/integration: Numeric tokenization in parser.
- Risks/study notes: Ensures non-numeric suffixes are rejected.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-bad-oper`
- Purpose: Unsupported operator rejection (`**`).
- Key symbols/config: Parse failure expected.
- Dependencies/integration: Grammar operator set enforcement.
- Risks/study notes: Protects against accidental operator acceptance.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-bad-oper2`
- Purpose: Assignment-like single `=` must fail in expression grammar.
- Key symbols/config: `NUM = 100` parse error.
- Dependencies/integration: Grammar distinguishes comparison `==`.
- Risks/study notes: Prevents ambiguous SQL-like operator drift.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-no-close`
- Purpose: Unclosed parenthesis parse failure.
- Key symbols/config: `(NUM == 100` -> parse error.
- Dependencies/integration: Parenthesis balancing in parser.
- Risks/study notes: Basic grammar integrity coverage.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-no-column`
- Purpose: Missing left operand parse failure.
- Key symbols/config: `== 100`.
- Dependencies/integration: Grammar operand requirement.
- Risks/study notes: Ensures incomplete expressions fail early.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-no-param`
- Purpose: Missing right operand parse failure.
- Key symbols/config: `NUM ==`.
- Dependencies/integration: Expression completeness validation.
- Risks/study notes: Complements no-column case for both sides.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-broken-no-start`
- Purpose: Extra closing parenthesis parse failure.
- Key symbols/config: `NUM == 100)`.
- Dependencies/integration: Parenthesis matching.
- Risks/study notes: Guards parser robustness on trailing tokens.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-and`
- Purpose: Logical `&&` with numeric float column and string column.
- Key symbols/config: `NUM && NAME` excludes only zero row.
- Dependencies/integration: Numeric truthiness where `0` is false.
- Risks/study notes: Demonstrates float/nonzero truth semantics.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-as-string`
- Purpose: Float/int numeric column compared to string `"100"`.
- Key symbols/config: Matches numeric 100 row.
- Dependencies/integration: String literal to numeric coercion.
- Risks/study notes: Confirms permissive coercion in numeric context.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-as-string2`
- Purpose: Float column compared to string `"100.5"`.
- Key symbols/config: Matches float row `100.5`.
- Dependencies/integration: Decimal string parsing in comparator.
- Risks/study notes: Precision/coercion behavior validated at single decimal.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-eq`
- Purpose: Numeric equality for float-capable column using integer literal.
- Key symbols/config: `NUM == 100`.
- Dependencies/integration: Numeric comparator normalization.
- Risks/study notes: Distinguishes exact equality from ranges.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-eq2`
- Purpose: Numeric equality with decimal literal.
- Key symbols/config: `NUM == 100.5`.
- Dependencies/integration: Floating-point parsing/comparison.
- Risks/study notes: Guards decimal exact-match path.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-ge`
- Purpose: `>=` with integer threshold on float column.
- Key symbols/config: Includes 100 and above.
- Dependencies/integration: Ordered numeric comparison.
- Risks/study notes: Boundary inclusion at exact threshold.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-ge2`
- Purpose: `>= 100.5` boundary behavior.
- Key symbols/config: Excludes 100, includes 100.5+.
- Dependencies/integration: Decimal boundary compare.
- Risks/study notes: Confirms threshold precision at first fractional boundary.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-gt`
- Purpose: Strict greater-than with integer threshold.
- Key symbols/config: `> 8000` includes `8000.5` and larger.
- Dependencies/integration: Numeric ordering logic.
- Risks/study notes: Useful boundary test (`8000` excluded).

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-gt2`
- Purpose: Strict `> 8000.5`.
- Key symbols/config: Excludes exactly `8000.5`.
- Dependencies/integration: Strict inequality semantics.
- Risks/study notes: Verifies no accidental `>=` behavior.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-is`
- Purpose: Bare numeric column truthiness (`expr: NUM`).
- Key symbols/config: All non-zero numeric rows selected.
- Dependencies/integration: Implicit cast to boolean.
- Risks/study notes: Zero row omitted confirms falsey zero treatment.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-le`
- Purpose: `<= 100` range test.
- Key symbols/config: Includes `0`, `99.9`, `100`.
- Dependencies/integration: Numeric comparator with fractional values.
- Risks/study notes: Boundary inclusion check.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-le2`
- Purpose: `<= 100.5` range test.
- Key symbols/config: Adds `100.5` row over prior case.
- Dependencies/integration: Decimal compare.
- Risks/study notes: Confirms stepwise boundary expansion.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-lt`
- Purpose: `< 100` strict less-than.
- Key symbols/config: Includes `0`, `99.9`; excludes `100`.
- Dependencies/integration: Strict comparator.
- Risks/study notes: Boundary exclusivity.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-lt2`
- Purpose: `< 100.5`.
- Key symbols/config: Includes `100` but excludes `100.5`.
- Dependencies/integration: Decimal strict inequality.
- Risks/study notes: Complements `<=` and `==` matrix.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-ne`
- Purpose: `!= 100`.
- Key symbols/config: All rows except `100`.
- Dependencies/integration: Numeric inequality.
- Risks/study notes: Regression guard for exclusion logic.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-ne2`
- Purpose: `!= 100.5`.
- Key symbols/config: All rows except `100.5`.
- Dependencies/integration: Decimal inequality.
- Risks/study notes: Completes decimal inequality coverage.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-neg`
- Purpose: Unary negation on numeric column (`!NUM`).
- Key symbols/config: Only zero row selected.
- Dependencies/integration: Numeric falsey definition.
- Risks/study notes: Critical for scripts using numeric truthiness filters.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-float-or`
- Purpose: `NUM || NAME` mixed OR.
- Key symbols/config: All rows selected due to non-empty `NAME`.
- Dependencies/integration: Mixed-type boolean evaluation.
- Risks/study notes: Demonstrates OR fallback behavior with textual truthy operand.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-and`
- Purpose: Integer-number dataset version of `NUM && NAME`.
- Key symbols/config: Excludes zero row.
- Dependencies/integration: Integer truthiness path.
- Risks/study notes: Mirrors float tests for integer mode consistency.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-and-or`
- Purpose: Compound expression with parentheses and OR.
- Key symbols/config: `(NUM >= 3 && NUM <= 100) || NUM == 0`.
- Dependencies/integration: Operator precedence and parenthetical grouping.
- Risks/study notes: High-value parser/evaluator integration test.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-as-string`
- Purpose: Integer compare against string literal `"100"`.
- Key symbols/config: Single match `100`.
- Dependencies/integration: String-to-number coercion.
- Risks/study notes: Confirms compatibility with quoted numeric filters.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-eq`
- Purpose: Integer equality baseline.
- Key symbols/config: `NUM == 100`.
- Dependencies/integration: Basic comparator path.
- Risks/study notes: Core sanity check.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-expr-and-expr`
- Purpose: Two-expression range via `&&`.
- Key symbols/config: `NUM > 10 && NUM < 8000`.
- Dependencies/integration: Combined inequality logic.
- Risks/study notes: Validates strict bounds and conjunction behavior.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-expr-or-expr`
- Purpose: Discrete value matching via OR.
- Key symbols/config: `NUM == 3 || NUM == 100`.
- Dependencies/integration: OR branch evaluation.
- Risks/study notes: Useful for multi-target filter correctness.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-ge`
- Purpose: Integer `>= 100`.
- Key symbols/config: Returns threshold and larger values.
- Dependencies/integration: Ordered compare on integer column.
- Risks/study notes: Confirms threshold inclusion.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-gt`
- Purpose: Integer `> 8000`.
- Key symbols/config: Returns large-number subset.
- Dependencies/integration: Strict compare.
- Risks/study notes: Boundary exclusion at 8000.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-is`
- Purpose: Bare integer truthiness.
- Key symbols/config: Non-zero rows only.
- Dependencies/integration: Implicit numeric-to-bool cast.
- Risks/study notes: Zero omission mirrors float mode.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-le`
- Purpose: Integer `<= 100`.
- Key symbols/config: Includes `0, 3, 21, 100`.
- Dependencies/integration: Inclusive upper bound compare.
- Risks/study notes: Complements `>=` coverage.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-lt`
- Purpose: Integer `< 100`.
- Key symbols/config: Excludes exactly `100`.
- Dependencies/integration: Strict less-than.
- Risks/study notes: Boundary strictness check.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-ne`
- Purpose: Integer inequality `!= 100`.
- Key symbols/config: All except 100.
- Dependencies/integration: Not-equal comparator.
- Risks/study notes: Ensures non-matching set correctness.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-neg`
- Purpose: Unary `!NUM` on integer dataset.
- Key symbols/config: Only zero row.
- Dependencies/integration: Numeric negation truth semantics.
- Risks/study notes: Equivalent behavior across int/float families.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-number-or`
- Purpose: `NUM || NAME`.
- Key symbols/config: All rows selected.
- Dependencies/integration: Mixed truthiness OR.
- Risks/study notes: Confirms non-empty text operand can satisfy expression.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-eq`
- Purpose: String equality comparison.
- Key symbols/config: `NAME == "bbb"`.
- Dependencies/integration: String comparator exact match.
- Risks/study notes: Baseline lexical equality behavior.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-ge`
- Purpose: Lexicographic `>=` on strings.
- Key symbols/config: Includes `"bbb"` and later names.
- Dependencies/integration: Locale/byte-order dependent string compare path.
- Risks/study notes: Potential locale sensitivity if collation not fixed.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-gt`
- Purpose: Lexicographic strict `>` comparison.
- Key symbols/config: Excludes `"bbb"`, includes later names.
- Dependencies/integration: Ordered string compare.
- Risks/study notes: Boundary exclusivity in lexical domain.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-is`
- Purpose: Bare string column truthiness.
- Key symbols/config: All non-empty names selected (all rows here).
- Dependencies/integration: String-to-bool cast.
- Risks/study notes: Empty-string behavior not covered by this fixture.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-le`
- Purpose: Lexicographic `<=`.
- Key symbols/config: Includes `"aaaa"` and `"bbb"`.
- Dependencies/integration: String compare ordering.
- Risks/study notes: Confirms lower-bound inclusion.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-lt`
- Purpose: Lexicographic `<`.
- Key symbols/config: Only `"aaaa"` for threshold `"bbb"`.
- Dependencies/integration: Strict lexical compare.
- Risks/study notes: Clean single-row boundary test.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-ne`
- Purpose: String inequality.
- Key symbols/config: Excludes `"bbb"`.
- Dependencies/integration: Not-equal string compare.
- Risks/study notes: Complements equality case.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-neg`
- Purpose: Unary negation on string column (`!NAME`).
- Key symbols/config: Empty result set.
- Dependencies/integration: String truthiness (all provided names truthy).
- Risks/study notes: Confirms non-empty strings evaluate true.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-nreg`
- Purpose: Negative regex match (`!~`).
- Key symbols/config: Excludes names matching `aaa.*` (drops `aaaa`).
- Dependencies/integration: Regex engine integration in filter evaluator.
- Risks/study notes: Pattern syntax/engine compatibility is a portability risk.

### `sources/base-system/util-linux/tests/expected/libsmartcols/filter-string-reg`
- Purpose: Positive regex match (`=~`).
- Key symbols/config: `NAME =~ "aaa.*"` returns `aaaa`.
- Dependencies/integration: Regex matching operator path.
- Risks/study notes: Validates anchor-free prefix pattern behavior.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile`
- Purpose: Sentinel completion output for from-file reading workflow.
- Key symbols/config: `...done.` only.
- Dependencies/integration: Indicates input parsing + table construction path succeeded.
- Risks/study notes: Low-detail assertion; may miss subtle formatting regressions.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-column-separator`
- Purpose: Verifies custom column separator rendering (`|` with spacing/alignment).
- Key symbols/config: Output columns `NAME | NUM|TRUNC`.
- Dependencies/integration: Column layout engine and separator config.
- Risks/study notes: Whitespace-sensitive; terminal/font assumptions can affect perceived alignment.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-export`
- Purpose: Export mode emitting shell-style `KEY="VALUE"` pairs.
- Key symbols/config: `NAME`, `NUM`, `TRUNC` exported per row.
- Dependencies/integration: Export formatter path used for scripting integration.
- Risks/study notes: Quoting/escaping edge cases (special chars) not covered here.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-hidden`
- Purpose: Validates hidden-column behavior (TRUNC omitted).
- Key symbols/config: Only `NAME` and `NUM` visible.
- Dependencies/integration: Column visibility flags in table model.
- Risks/study notes: Ensures hidden fields do not leak into output.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-noextremes`
- Purpose: Tests no-extremes behavior (suppression/reshaping of extreme-width cells) in side-by-side layout.
- Key symbols/config: `NOEXTREME` column with shortened forms and split visual row for long value.
- Dependencies/integration: Width negotiation and extreme-cell handling algorithm.
- Risks/study notes: Complex formatting prone to regressions across terminal width logic.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-padding-default`
- Purpose: Default padding behavior using dot fill for visibility.
- Key symbols/config: Dotted spacing across columns.
- Dependencies/integration: Padding character and default spacing configuration.
- Risks/study notes: Good snapshot for alignment drift; includes blank `STRINGS` cell case.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-padding-maxout`
- Purpose: Maximum output padding stress case.
- Key symbols/config: Heavy dot-filled wide columns.
- Dependencies/integration: Max width/padding limits in formatter.
- Risks/study notes: Large fixed-width expectations can be brittle across width policy changes.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-padding-minout`
- Purpose: Minimum output padding variant.
- Key symbols/config: Similar to default but more compact handling (blank cell line retained).
- Dependencies/integration: Min width and padding constraints.
- Risks/study notes: Compares against max/default for width policy regression triage.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-raw`
- Purpose: Raw output mode without alignment padding.
- Key symbols/config: Space-delimited headers/values.
- Dependencies/integration: Raw renderer bypassing pretty alignment.
- Risks/study notes: Preferred baseline when stable machine parsing is needed.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-right`
- Purpose: Right-alignment behavior for numeric column with standard layout.
- Key symbols/config: `NUM` values right-aligned under header.
- Dependencies/integration: Column alignment flags.
- Risks/study notes: Important for readability and consistent numeric scanning.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-right-maxout`
- Purpose: Right alignment under very wide output constraints.
- Key symbols/config: Extremely spaced table showing preserved right-aligned `NUM`.
- Dependencies/integration: Width expansion + right-justify logic.
- Risks/study notes: Sensitive to terminal width assumptions in test harness.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-strictwidth`
- Purpose: Strict-width column enforcement test.
- Key symbols/config: `STRICT` column constrained width values (`0..9`) with controlled alignment.
- Dependencies/integration: Strict width policy in layout engine.
- Risks/study notes: Confirms fixed-width behavior even with mixed-size numeric columns.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-tree`
- Purpose: Tree rendering with branch glyphs in first column.
- Key symbols/config: `TREE`, `ID`, `PARENT`, `STRINGS`; ASCII tree connectors.
- Dependencies/integration: Hierarchy building from `ID/PARENT` + tree drawer.
- Risks/study notes: Tree shape correctness depends on stable parent-link resolution.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-tree-end`
- Purpose: Tree column rendered at end instead of start.
- Key symbols/config: Reordered columns with preserved tree connectors.
- Dependencies/integration: Column ordering + tree decoration placement.
- Risks/study notes: Verifies tree metadata can be displayed independent of column position.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-tree-json`
- Purpose: JSON serialization of hierarchical table including nested `children`.
- Key symbols/config: Root `testtable` array with recursive child objects.
- Dependencies/integration: Tree-to-JSON serializer and type conversion (`id` numeric, `parent` string).
- Risks/study notes: Mixed numeric/string types for IDs/parents may affect downstream strict parsers.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-tree-middle`
- Purpose: Tree column rendered in middle position.
- Key symbols/config: `ID PARENT TREE STRINGS` with connector prefixes.
- Dependencies/integration: Mid-table tree formatting and alignment.
- Risks/study notes: Confirms indentation does not break adjacent column formatting.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-trunc`
- Purpose: Truncation behavior for long text fields.
- Key symbols/config: `TRUNC` column clipped to width; some values end without explicit marker.
- Dependencies/integration: Cell truncation policy.
- Risks/study notes: Absence/presence of truncation markers can be policy-dependent and regression-prone.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-wrap`
- Purpose: Word/character wrapping behavior for long cell content.
- Key symbols/config: `WRAP` column spans continuation lines aligned under wrapped column.
- Dependencies/integration: Multi-line cell renderer.
- Risks/study notes: Continuation indentation is critical for readability and can regress with spacing changes.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-wrap-tree`
- Purpose: Combined tree + wrapped text rendering.
- Key symbols/config: `TREE`, `ID`, `PARENT`, `WRAP` with multi-line wrapped children.
- Dependencies/integration: Interaction between hierarchy indentation and wrap engine.
- Risks/study notes: High-complexity layout path likely to reveal alignment bugs.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-wrapnl`
- Purpose: Wrap behavior for data containing explicit newlines.
- Key symbols/config: `WRAPNL` shows intentional line breaks preserved.
- Dependencies/integration: Newline-aware cell splitting and display.
- Risks/study notes: Confirms distinction between forced breaks and auto-wrap.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-wrapnl-tree`
- Purpose: Tree rendering combined with explicit newline wrapping.
- Key symbols/config: Hierarchical rows where wrapped continuation lines align under content column.
- Dependencies/integration: Tree indentation + newline-preserving renderer.
- Risks/study notes: Continuation lines under root/leaf nodes are common breakpoints for formatting bugs.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-wrapzero`
- Purpose: Zero-terminated/mode variant for wrapped newline-like content (expected visually same as wrapnl here).
- Key symbols/config: `WRAPZERO` output mirrors `WRAPNL`.
- Dependencies/integration: Alternate input parsing mode feeding same wrap renderer.
- Risks/study notes: Equality with `wrapnl` output confirms mode compatibility on this fixture.

### `sources/base-system/util-linux/tests/expected/libsmartcols/fromfile-wrapzero-tree`
- Purpose: Tree + wrapzero variant baseline.
- Key symbols/config: Same hierarchical wrapped shape as wrapnl-tree with `WRAPZERO` column.
- Dependencies/integration: Tree renderer with alternate input-splitting mode.
- Risks/study notes: Ensures no tree-layout divergence between newline/zero-based split modes.

### `sources/base-system/util-linux/tests/expected/libsmartcols/termreduce-loop`
- Purpose: Regression case for terminal reduction loop (likely repeated redraw/fit attempts).
- Key symbols/config: Repeated `DATA` blocks with truncated long string.
- Dependencies/integration: Terminal-width reduction/truncation loop in formatter.
- Risks/study notes: Designed to catch infinite-loop/unstable-width behavior by expecting stable repeated output.

### `sources/base-system/util-linux/tests/expected/libsmartcols/title`
- Purpose: Validates table title rendering positions and padding styles.
- Key symbols/config: Right title, left title (no padding), centered with `=`, left with `-`.
- Dependencies/integration: Title alignment/padding configuration in output header renderer.
- Risks/study notes: Width-dependent string centering/padding can drift; this fixture captures exact visual contracts.

