# Research: sources/desktop/gtk/testsuite/css/parser/background-shorthand-single.ref.css

Source group: `group-010732-c2eb72fdd18e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/parser/animation-crash-3.12.css`
- **Purpose/role/deps:** Minimal crash-regression input for animation shorthand parsing in GTK CSS parser tests.
- **Key symbols + risks/study notes:** `animation: 2gra;` is intentionally invalid; study with paired `.errors`/empty `.ref` to confirm graceful syntax failure (no crash, no partial output).

### `sources/desktop/gtk/testsuite/css/parser/animation-crash-3.12.errors`
- **Purpose/role/deps:** Golden diagnostics file consumed by parser test harness for `animation-crash-3.12.css`.
- **Key symbols + risks/study notes:** Expects `GTK_CSS_PARSER_ERROR_SYNTAX` at `2:14-18`; parser location drift will break this test even if behavior is otherwise equivalent.

### `sources/desktop/gtk/testsuite/css/parser/animation-crash-3.12.ref.css`
- **Purpose/role/deps:** Canonical serialized output after parsing the crash input.
- **Key symbols + risks/study notes:** Empty output asserts full rejection of the rule; useful sentinel that invalid shorthand does not leak partially parsed declarations.

### `sources/desktop/gtk/testsuite/css/parser/animation-delay.css`
- **Purpose/role/deps:** Valid-value coverage for `animation-delay` including CSS-wide keywords and time lists.
- **Key symbols + risks/study notes:** Tests `initial|inherit|unset|0s|5ms|5ms,6s`; compare with `.ref` normalization of `0s -> 0`.

### `sources/desktop/gtk/testsuite/css/parser/animation-delay.ref.css`
- **Purpose/role/deps:** Expected normalization output for delay parsing.
- **Key symbols + risks/study notes:** Confirms serializer canonicalization (`0s` serialized as `0`) and preservation of list order/units for non-zero values.

### `sources/desktop/gtk/testsuite/css/parser/animation-direction.css`
- **Purpose/role/deps:** Valid parsing matrix for `animation-direction`.
- **Key symbols + risks/study notes:** Covers keywords `normal|reverse|alternate|alternate-reverse` and list parsing; no expected rewrite beyond formatting.

### `sources/desktop/gtk/testsuite/css/parser/animation-direction.ref.css`
- **Purpose/role/deps:** Canonical output for direction tests.
- **Key symbols + risks/study notes:** Identity-style ref indicates parser accepts tokens as-is; useful baseline for enum stability.

### `sources/desktop/gtk/testsuite/css/parser/animation-duration.css`
- **Purpose/role/deps:** Duration property parsing coverage including lists and CSS-wide keywords.
- **Key symbols + risks/study notes:** Exercises `0s`/`ms`/`s` list forms; key normalization check is zero-unit collapse.

### `sources/desktop/gtk/testsuite/css/parser/animation-duration.ref.css`
- **Purpose/role/deps:** Expected serialized duration output.
- **Key symbols + risks/study notes:** `0s -> 0` canonicalization is the substantive assertion; non-zero unit tokens remain explicit.

### `sources/desktop/gtk/testsuite/css/parser/animation-fill-mode.css`
- **Purpose/role/deps:** Valid enum/list parsing for fill mode.
- **Key symbols + risks/study notes:** Includes `none|forwards|backwards|both`; verifies multi-animation list handling.

### `sources/desktop/gtk/testsuite/css/parser/animation-fill-mode.ref.css`
- **Purpose/role/deps:** Canonicalized output for fill-mode parser behavior.
- **Key symbols + risks/study notes:** Pure pass-through ref; catches accidental enum aliasing/remapping regressions.

### `sources/desktop/gtk/testsuite/css/parser/animation-iteration-count.css`
- **Purpose/role/deps:** Numeric/infinite list parsing for iteration count.
- **Key symbols + risks/study notes:** Covers scalar, comma lists, and mixed `infinite`; important for tokenizer distinction between identifiers and numeric values.

### `sources/desktop/gtk/testsuite/css/parser/animation-iteration-count.ref.css`
- **Purpose/role/deps:** Golden output for iteration-count cases.
- **Key symbols + risks/study notes:** Confirms no unintended coercion of `infinite` and stable list serialization order.

### `sources/desktop/gtk/testsuite/css/parser/animation-name.css`
- **Purpose/role/deps:** Name parsing coverage for keyword `none`, identifiers, and lists.
- **Key symbols + risks/study notes:** Uses `bob`, `alice`; ensures parser treats bare identifiers as animation names.

### `sources/desktop/gtk/testsuite/css/parser/animation-name.ref.css`
- **Purpose/role/deps:** Canonical output for animation-name.
- **Key symbols + risks/study notes:** Identity ref validates straightforward name token round-trip.

### `sources/desktop/gtk/testsuite/css/parser/animation-play-state.css`
- **Purpose/role/deps:** Enum/list parsing for play state.
- **Key symbols + risks/study notes:** Tests `running|paused` with mixed lists; good guard for per-animation state list parsing.

### `sources/desktop/gtk/testsuite/css/parser/animation-play-state.ref.css`
- **Purpose/role/deps:** Expected serialization for play-state inputs.
- **Key symbols + risks/study notes:** No normalization changes expected; catches parser enum ordering/token acceptance regressions.

### `sources/desktop/gtk/testsuite/css/parser/animation-shorthand-crash.css`
- **Purpose/role/deps:** Regression for shorthand parsing of multiple animation entries with fill-mode tokens.
- **Key symbols + risks/study notes:** `animation: foo forwards, bar backwards;` stresses shorthand disambiguation between name and subproperties.

### `sources/desktop/gtk/testsuite/css/parser/animation-shorthand-crash.ref.css`
- **Purpose/role/deps:** Expanded longhand canonicalization of shorthand parse result.
- **Key symbols + risks/study notes:** Confirms defaults injected (`delay/duration=0`, direction `normal`, iteration `1`, timing `ease`) and names/fill-modes mapped per item.

### `sources/desktop/gtk/testsuite/css/parser/animation-timing-function.css`
- **Purpose/role/deps:** Broad timing-function coverage: keywords, `cubic-bezier`, and `steps`.
- **Key symbols + risks/study notes:** Includes `steps(5,start)` and `steps(7,end)` to test default-equivalent behavior and function argument parsing.

### `sources/desktop/gtk/testsuite/css/parser/animation-timing-function.ref.css`
- **Purpose/role/deps:** Canonical output for timing-function parsing.
- **Key symbols + risks/study notes:** `steps(7,end)` serialized as `steps(7)` (default end collapse); useful for semantic-equivalence normalization checks.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-01.css`
- **Purpose/role/deps:** Invalid `@import` syntax sample.
- **Key symbols + risks/study notes:** Missing quoted/url form (`@import ./test.css ;`); validates strict at-rule grammar enforcement.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-01.errors`
- **Purpose/role/deps:** Expected diagnostics for `at-invalid-01.css`.
- **Key symbols + risks/study notes:** One syntax error at import token span; offset sensitivity makes this a brittle-but-precise parser regression guard.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-01.ref.css`
- **Purpose/role/deps:** Expected emitted stylesheet after invalid import handling.
- **Key symbols + risks/study notes:** Empty output confirms invalid at-rule is discarded.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-02.css`
- **Purpose/role/deps:** Invalid `url (...)` tokenization case for `@import`.
- **Key symbols + risks/study notes:** Space between `url` and `(` plus stray `xyz` media-ish token tests parser strictness.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-02.errors`
- **Purpose/role/deps:** Golden diagnostics for invalid import-url formatting.
- **Key symbols + risks/study notes:** Syntax error span near `url`; confirms tokenizer/parser boundary handling.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-02.ref.css`
- **Purpose/role/deps:** Expected canonical output for rejected at-rule.
- **Key symbols + risks/study notes:** Empty ref ensures no fallback import accepted.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-03.css`
- **Purpose/role/deps:** Unterminated double-quoted URL in import.
- **Key symbols + risks/study notes:** Tests error recovery for unclosed string and cascading warnings across rule/file extent.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-03.errors`
- **Purpose/role/deps:** Multi-diagnostic expectation for unterminated string.
- **Key symbols + risks/study notes:** One syntax error plus warning spans to EOF; good study case for GTK parser recovery semantics.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-03.ref.css`
- **Purpose/role/deps:** Canonical post-error output.
- **Key symbols + risks/study notes:** Empty output confirms no partial at-rule salvage.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-04.css`
- **Purpose/role/deps:** Unterminated single-quoted URL variant.
- **Key symbols + risks/study notes:** Mirrors invalid-03 but with `'`; checks quote-type parity in lexer behavior.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-04.errors`
- **Purpose/role/deps:** Diagnostics baseline for single-quote untermination.
- **Key symbols + risks/study notes:** Same error/warning pattern as double-quote case; ensures consistent recovery regardless of quote char.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-04.ref.css`
- **Purpose/role/deps:** Expected empty output after parse failure.
- **Key symbols + risks/study notes:** Asserts invalid at-rule is fully dropped.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-05.css`
- **Purpose/role/deps:** Mismatched quote delimiters inside `url("abc')`.
- **Key symbols + risks/study notes:** Tests tokenizer’s handling of mixed quote closure and cascading parse failure.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-05.errors`
- **Purpose/role/deps:** Golden diagnostics for mismatched quote case.
- **Key symbols + risks/study notes:** Syntax error plus parser warnings confirm both immediate token failure and broader rule invalidation.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-05.ref.css`
- **Purpose/role/deps:** Canonical output for invalid case.
- **Key symbols + risks/study notes:** Empty ref expected.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-06.css`
- **Purpose/role/deps:** Invalid whitespace-split at-keyword (`@ import`).
- **Key symbols + risks/study notes:** Verifies that `@` must be directly attached to identifier; catches lax tokenizer regressions.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-06.errors`
- **Purpose/role/deps:** Expected single syntax error for malformed at-keyword.
- **Key symbols + risks/study notes:** Error at file start; ensures early tokenization rejection.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-06.ref.css`
- **Purpose/role/deps:** Post-parse canonical stylesheet.
- **Key symbols + risks/study notes:** Empty as invalid at-rule cannot contribute declarations.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-07.css`
- **Purpose/role/deps:** Legacy at-rule spelling error (`@define_color` vs `@define-color`).
- **Key symbols + risks/study notes:** Confirms only GTK-supported dashed form is accepted.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-07.errors`
- **Purpose/role/deps:** Error baseline for wrong at-rule identifier.
- **Key symbols + risks/study notes:** Syntax error over at-rule name span; flags strict keyword matching.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-07.ref.css`
- **Purpose/role/deps:** Canonical output for rejected rule.
- **Key symbols + risks/study notes:** Empty output.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-08.css`
- **Purpose/role/deps:** Invalid hex color length in `@define-color`.
- **Key symbols + risks/study notes:** `#12234` should trigger unknown-value path, not generic syntax.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-08.errors`
- **Purpose/role/deps:** Expected semantic-value diagnostic.
- **Key symbols + risks/study notes:** Uses `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`; distinguishes lexical validity from semantic invalidity.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-08.ref.css`
- **Purpose/role/deps:** Expected emitted stylesheet after unknown value.
- **Key symbols + risks/study notes:** Empty output confirms declaration is discarded on value error.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-09.css`
- **Purpose/role/deps:** Non-hex character in color literal (`#12g234`).
- **Key symbols + risks/study notes:** Exercises invalid-character handling in color parser.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-09.errors`
- **Purpose/role/deps:** Golden unknown-value diagnostic for malformed hex.
- **Key symbols + risks/study notes:** Same error class as invalid length case; confirms consistent value-level failure path.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-09.ref.css`
- **Purpose/role/deps:** Expected no surviving stylesheet output.
- **Key symbols + risks/study notes:** Empty ref.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-10.css`
- **Purpose/role/deps:** Invalid symbol token as color value (`@@`).
- **Key symbols + risks/study notes:** Checks syntax rejection when token stream cannot form a value expression.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-10.errors`
- **Purpose/role/deps:** Syntax-error golden for symbolic junk value.
- **Key symbols + risks/study notes:** Narrow error span indicates precise token failure location.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-10.ref.css`
- **Purpose/role/deps:** Canonical output for invalid declaration.
- **Key symbols + risks/study notes:** Empty output.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-11.css`
- **Purpose/role/deps:** Stress invalid random token sequence as color value.
- **Key symbols + risks/study notes:** Ensures parser doesn’t over-consume garbage and still reports stable syntax error.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-11.errors`
- **Purpose/role/deps:** Diagnostic baseline for garbage token stream.
- **Key symbols + risks/study notes:** Error anchored near first invalid numeric/symbol token; useful recovery regression check.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-11.ref.css`
- **Purpose/role/deps:** Expected no output after invalid declaration.
- **Key symbols + risks/study notes:** Empty ref.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-12.css`
- **Purpose/role/deps:** Invalid `mix()` arity/order with deprecated color-name refs.
- **Key symbols + risks/study notes:** Triggers multiple `WARNING_DEPRECATED` for `@color` refs and final syntax error for bad signature.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-12.errors`
- **Purpose/role/deps:** Ordered warning+error baseline.
- **Key symbols + risks/study notes:** Mixed warning/error sequencing is important: parser both warns on deprecated syntax and fails on argument structure.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-12.ref.css`
- **Purpose/role/deps:** Canonical post-failure stylesheet.
- **Key symbols + risks/study notes:** Empty output.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-13.css`
- **Purpose/role/deps:** Invalid `mix()` argument order (color, number, color).
- **Key symbols + risks/study notes:** Combines deprecated color refs with syntax failure on parameter placement.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-13.errors`
- **Purpose/role/deps:** Golden diagnostics for invalid mix signature variant.
- **Key symbols + risks/study notes:** Warning spans identify deprecated tokens; syntax error pinpoints wrong numeric position.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-13.ref.css`
- **Purpose/role/deps:** Expected serialization on failure.
- **Key symbols + risks/study notes:** Empty ref.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-14.css`
- **Purpose/role/deps:** Invalid `mix()` starting with numeric arg.
- **Key symbols + risks/study notes:** Tests parser rejection of non-color first operand.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-14.errors`
- **Purpose/role/deps:** Diagnostics for malformed function argument type/order.
- **Key symbols + risks/study notes:** Deprecation warning still emitted before syntax error, showing token-level processing precedes full validation.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-14.ref.css`
- **Purpose/role/deps:** Expected empty canonical output.
- **Key symbols + risks/study notes:** No declaration survives.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-15.css`
- **Purpose/role/deps:** Invalid `mix()` with missing third numeric argument.
- **Key symbols + risks/study notes:** Deprecated references parsed, then syntax error at function close.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-15.errors`
- **Purpose/role/deps:** Baseline warnings/errors for missing-arg case.
- **Key symbols + risks/study notes:** Multiple warnings plus terminal syntax error test robust argument-count validation.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-15.ref.css`
- **Purpose/role/deps:** Post-parse expected stylesheet.
- **Key symbols + risks/study notes:** Empty output.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-16.css`
- **Purpose/role/deps:** Invalid `mix()` with only one argument.
- **Key symbols + risks/study notes:** Exercises low-arity failure and warning emission for deprecated token usage.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-16.errors`
- **Purpose/role/deps:** Golden diagnostics for too-few-arguments case.
- **Key symbols + risks/study notes:** Warning then syntax error near `)` captures argument parser boundary behavior.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-16.ref.css`
- **Purpose/role/deps:** Canonical output for rejected declaration.
- **Key symbols + risks/study notes:** Empty.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-17.css`
- **Purpose/role/deps:** Zero-argument `mix()` invalidity test.
- **Key symbols + risks/study notes:** Minimum-content failure case for function parser.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-17.errors`
- **Purpose/role/deps:** Diagnostic expectations for empty function args.
- **Key symbols + risks/study notes:** One deprecation warning (rule context) plus syntax error; useful for parser recovery from empty parens.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-17.ref.css`
- **Purpose/role/deps:** Expected stylesheet serialization.
- **Key symbols + risks/study notes:** Empty ref.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-18.css`
- **Purpose/role/deps:** Invalid `rgba()` arity (missing alpha channel).
- **Key symbols + risks/study notes:** Value resembles `rgb` percentages but called as `rgba`; checks strict function signature.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-18.errors`
- **Purpose/role/deps:** Syntax error baseline for rgba arity mismatch.
- **Key symbols + risks/study notes:** Error at closing paren boundary confirms deferred validation after argument scan.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-18.ref.css`
- **Purpose/role/deps:** Expected output after invalid color function.
- **Key symbols + risks/study notes:** Empty output.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-19.css`
- **Purpose/role/deps:** Invalid token (`a`) in `rgb()` arguments.
- **Key symbols + risks/study notes:** Tests mixed valid percentage + invalid identifier handling.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-19.errors`
- **Purpose/role/deps:** Diagnostic golden for invalid `rgb()` component.
- **Key symbols + risks/study notes:** Syntax error at offending identifier location; checks component-type enforcement.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-19.ref.css`
- **Purpose/role/deps:** Expected stylesheet output for failure case.
- **Key symbols + risks/study notes:** Empty ref.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-20.css`
- **Purpose/role/deps:** Invalid `@define-color` identifier (`1col` starts numeric).
- **Key symbols + risks/study notes:** Confirms variable-name grammar constraints.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-20.errors`
- **Purpose/role/deps:** Syntax error baseline for bad color-name token.
- **Key symbols + risks/study notes:** Error span over identifier confirms early rejection before value parse.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-20.ref.css`
- **Purpose/role/deps:** Canonical output for invalid rule.
- **Key symbols + risks/study notes:** Empty stylesheet.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-21.css`
- **Purpose/role/deps:** Unknown at-rule block with extra trailing tokens.
- **Key symbols + risks/study notes:** `@three-dee { ... };` validates unknown at-rule handling and block-end recovery.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-21.errors`
- **Purpose/role/deps:** Multi-error baseline for unknown at-rule and trailing syntax.
- **Key symbols + risks/study notes:** First error on unknown at-keyword, second near trailing `;`; useful for recovery correctness.

### `sources/desktop/gtk/testsuite/css/parser/at-invalid-21.ref.css`
- **Purpose/role/deps:** Expected serialization post failure.
- **Key symbols + risks/study notes:** Empty output.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-01.css`
- **Purpose/role/deps:** Valid `@import` using double-quoted path.
- **Key symbols + risks/study notes:** Depends on `./simple.css`; integration proves loader+parser path resolution in tests.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-01.ref.css`
- **Purpose/role/deps:** Resolved imported stylesheet content.
- **Key symbols + risks/study notes:** Inlined `foo { color: rgb(0,0,0); }` confirms import execution and canonical color serialization.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-02.css`
- **Purpose/role/deps:** Valid `@import` using single quotes.
- **Key symbols + risks/study notes:** Quote-style parity test for import parser.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-02.ref.css`
- **Purpose/role/deps:** Expected output of successful import.
- **Key symbols + risks/study notes:** Same as valid-01 ref; ensures equivalent semantics across quote styles.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-03.css`
- **Purpose/role/deps:** Valid `@import url("...")` form.
- **Key symbols + risks/study notes:** Confirms URL functional notation is accepted.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-03.ref.css`
- **Purpose/role/deps:** Canonical imported output.
- **Key symbols + risks/study notes:** Equivalent to other valid import refs, validating syntax variants map identically.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-04.css`
- **Purpose/role/deps:** Valid `@import url('...')` single-quoted variant.
- **Key symbols + risks/study notes:** Quote-style variation within `url()`.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-04.ref.css`
- **Purpose/role/deps:** Expected imported stylesheet output.
- **Key symbols + risks/study notes:** Same canonical result, reinforcing normalization stability.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-05.css`
- **Purpose/role/deps:** Whitespace-tolerant valid import syntax.
- **Key symbols + risks/study notes:** Newline/tab/space around `url(...)` and `;` tests permissive CSS whitespace grammar.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-05.ref.css`
- **Purpose/role/deps:** Expected output for whitespace-variant import.
- **Key symbols + risks/study notes:** Identical import result verifies whitespace normalization.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-06.css`
- **Purpose/role/deps:** Valid `@define-color` with hex literal.
- **Key symbols + risks/study notes:** `#f9a039` should canonicalize to `rgb(249,160,57)`.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-06.ref.css`
- **Purpose/role/deps:** Canonical output for defined color.
- **Key symbols + risks/study notes:** Hex-to-rgb normalization is core assertion.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-07.css`
- **Purpose/role/deps:** Valid but deprecated color reference assignment (`@bg_color`).
- **Key symbols + risks/study notes:** Tests warning path for deprecated symbolic color references.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-07.errors`
- **Purpose/role/deps:** Warning-only expectations for deprecated syntax.
- **Key symbols + risks/study notes:** No hard error; integration significance is backward-compat acceptance with deprecation signal.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-08.css`
- **Purpose/role/deps:** Valid `rgb()` numeric color definition.
- **Key symbols + risks/study notes:** Simple numeric channel parse and formatting normalization test.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-08.ref.css`
- **Purpose/role/deps:** Canonicalized color output.
- **Key symbols + risks/study notes:** Whitespace stripped in serializer (`rgb(100,99,88)`).

### `sources/desktop/gtk/testsuite/css/parser/at-valid-09.css`
- **Purpose/role/deps:** Valid percent-based `rgba()` color input.
- **Key symbols + risks/study notes:** Tests percent-to-8bit conversion plus alpha preservation.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-09.ref.css`
- **Purpose/role/deps:** Canonical rgba output.
- **Key symbols + risks/study notes:** `50%` channels normalized to `128`; alpha remains `0.5`.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-10.css`
- **Purpose/role/deps:** Deprecated `lighter()` function compatibility test.
- **Key symbols + risks/study notes:** Accepts deprecated function while emitting warning and computing resolved color.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-10.errors`
- **Purpose/role/deps:** Warning baseline for deprecated color function use.
- **Key symbols + risks/study notes:** Keeps test suite alert to deprecation behavior changes.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-10.ref.css`
- **Purpose/role/deps:** Computed canonical output of deprecated function.
- **Key symbols + risks/study notes:** Verifies deterministic transformation to `rgb(255,203,143)`.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-11.css`
- **Purpose/role/deps:** Deprecated `darker(@blue)` path with deprecated symbolic reference.
- **Key symbols + risks/study notes:** Multi-warning case checks stacked deprecation reporting.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-11.errors`
- **Purpose/role/deps:** Warning expectations for both function and argument forms.
- **Key symbols + risks/study notes:** Two warnings ensure each deprecated construct is individually flagged.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-11.ref.css`
- **Purpose/role/deps:** Canonical rewritten expression.
- **Key symbols + risks/study notes:** Rewrites to `shade(@blue, 0.69999999999999996)`; floating precision artifacts are part of golden behavior.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-12.css`
- **Purpose/role/deps:** Deprecated `shade(@blue,1.3)` acceptance test.
- **Key symbols + risks/study notes:** Checks that deprecated but supported function survives unchanged semantically.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-12.errors`
- **Purpose/role/deps:** Warning baseline for deprecated function and deprecated symbolic ref.
- **Key symbols + risks/study notes:** Dual warnings expected; no hard parse failure.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-12.ref.css`
- **Purpose/role/deps:** Canonical output for shade usage.
- **Key symbols + risks/study notes:** Expression preserved; useful for backward compatibility tracking.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-13.css`
- **Purpose/role/deps:** Deprecated `alpha(@blue,1.3)` compatibility case.
- **Key symbols + risks/study notes:** Same warning model as shade; tests function parsing and argument range handling path.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-13.errors`
- **Purpose/role/deps:** Expected deprecation warnings.
- **Key symbols + risks/study notes:** Two warnings confirm legacy support policy remains warning-only.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-13.ref.css`
- **Purpose/role/deps:** Canonical serialized function expression.
- **Key symbols + risks/study notes:** Preserves original function call textually.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-14.css`
- **Purpose/role/deps:** Deprecated `mix(@blue,@red,0.2)` valid signature test.
- **Key symbols + risks/study notes:** Ensures parser accepts old-style symbolic references and numeric blend factor.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-14.errors`
- **Purpose/role/deps:** Warning baseline for deprecated function and refs.
- **Key symbols + risks/study notes:** Three warnings expected (function + both `@...` args).

### `sources/desktop/gtk/testsuite/css/parser/at-valid-14.ref.css`
- **Purpose/role/deps:** Canonical expression with normalized float representation.
- **Key symbols + risks/study notes:** `0.2` becomes `0.20000000000000001`; precision stability may be fragile across numeric changes.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-15.css`
- **Purpose/role/deps:** Named CSS color value acceptance in `@define-color`.
- **Key symbols + risks/study notes:** `red` should resolve to numeric RGB.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-15.ref.css`
- **Purpose/role/deps:** Canonical named-color conversion output.
- **Key symbols + risks/study notes:** Confirms `red -> rgb(255,0,0)` normalization.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-16.css`
- **Purpose/role/deps:** Complex nested deprecated color functions composition.
- **Key symbols + risks/study notes:** Stress-tests function nesting, percent rgb parsing, deprecated refs, and evaluation order.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-16.errors`
- **Purpose/role/deps:** Warning baseline for multiple deprecated constructs in one expression.
- **Key symbols + risks/study notes:** Four warnings expected; confirms per-token warning emission under nesting.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-16.ref.css`
- **Purpose/role/deps:** Canonical partially evaluated nested expression.
- **Key symbols + risks/study notes:** Inner numeric colors reduced (`rgb(9,9,9)`, `rgb(26,51,255)`), symbolic `@blue` kept where unresolved.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-17.css`
- **Purpose/role/deps:** Self-referential deprecated color alias (`blue @blue`) acceptance test.
- **Key symbols + risks/study notes:** Focuses on warning behavior for deprecated symbolic value reference.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-17.errors`
- **Purpose/role/deps:** Warning expectation for deprecated symbolic use.
- **Key symbols + risks/study notes:** No `.ref` provided here; study with harness behavior for warning-only tests without serialized assertion.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-18.css`
- **Purpose/role/deps:** Valid identifier grammar for color names (`blue123_a-b`) plus short hex value.
- **Key symbols + risks/study notes:** Confirms allowed chars in custom color identifiers and `#123` expansion handling.

### `sources/desktop/gtk/testsuite/css/parser/at-valid-18.ref.css`
- **Purpose/role/deps:** Canonical output for identifier+hex parsing.
- **Key symbols + risks/study notes:** `#123` normalized to `rgb(17,34,51)`.

### `sources/desktop/gtk/testsuite/css/parser/background-blend-mode.css`
- **Purpose/role/deps:** Enum/list coverage for `background-blend-mode`.
- **Key symbols + risks/study notes:** Exhaustive keyword list checks acceptance of all supported blend modes and list serialization order.

### `sources/desktop/gtk/testsuite/css/parser/background-blend-mode.ref.css`
- **Purpose/role/deps:** Expected canonical output for blend mode tests.
- **Key symbols + risks/study notes:** Identity ref indicates no semantic rewrite expected.

### `sources/desktop/gtk/testsuite/css/parser/background-clip.css`
- **Purpose/role/deps:** Parsing coverage for clip box keywords and comma lists.
- **Key symbols + risks/study notes:** Validates `border-box|padding-box|content-box` and multi-layer parsing behavior.

### `sources/desktop/gtk/testsuite/css/parser/background-clip.ref.css`
- **Purpose/role/deps:** Canonical output for clip parsing.
- **Key symbols + risks/study notes:** Pass-through ref; catches enum grammar regressions.

### `sources/desktop/gtk/testsuite/css/parser/background-image.css`
- **Purpose/role/deps:** High-coverage background-image parser tests: `none`, URL, gradients, repeating gradients, cross-fade, GTK-specific image functions.
- **Key symbols + risks/study notes:** Uses `url("test.png")`, `-gtk-icontheme`, `-gtk-scaled`; includes malformed/minimal `cross-fade` variant and direction/stop syntax coverage.

### `sources/desktop/gtk/testsuite/css/parser/background-image.ref.css`
- **Purpose/role/deps:** Canonical serialization and normalization of background-image inputs.
- **Key symbols + risks/study notes:** Named colors normalize to RGB; many URL cases become `none /* FIXME */` indicating unresolved/unsupported serialization path for external image loading.

### `sources/desktop/gtk/testsuite/css/parser/background-origin.css`
- **Purpose/role/deps:** Parsing coverage for `background-origin`.
- **Key symbols + risks/study notes:** Validates box keywords and comma list support across layers.

### `sources/desktop/gtk/testsuite/css/parser/background-origin.ref.css`
- **Purpose/role/deps:** Expected canonical output for origin values.
- **Key symbols + risks/study notes:** Identity ref; stability check for enum parsing.

### `sources/desktop/gtk/testsuite/css/parser/background-position-errors.css`
- **Purpose/role/deps:** Targeted invalid input for background-position.
- **Key symbols + risks/study notes:** `background-position: auto;` should fail syntax in GTK parser grammar.

### `sources/desktop/gtk/testsuite/css/parser/background-position-errors.errors`
- **Purpose/role/deps:** Golden diagnostic for invalid background-position keyword.
- **Key symbols + risks/study notes:** Single syntax error location assertion; useful to detect accepted-but-unsupported keyword regressions.

### `sources/desktop/gtk/testsuite/css/parser/background-position-errors.ref.css`
- **Purpose/role/deps:** Canonical output for error case.
- **Key symbols + risks/study notes:** Empty output expected.

### `sources/desktop/gtk/testsuite/css/parser/background-position.css`
- **Purpose/role/deps:** Comprehensive combinatorial coverage of keyword/percentage position grammar.
- **Key symbols + risks/study notes:** Intentionally mixes valid and invalid combos (`top top`, `left left`, etc.) to test parser acceptance, normalization, and rejection boundaries.

### `sources/desktop/gtk/testsuite/css/parser/background-position.errors`
- **Purpose/role/deps:** Expected error list for invalid selectors/lines in `background-position.css`.
- **Key symbols + risks/study notes:** Precise line/column diagnostics tie failures to specific invalid pairings; fragile to source line edits but strong parser-regression detector.

### `sources/desktop/gtk/testsuite/css/parser/background-position.ref.css`
- **Purpose/role/deps:** Canonical output containing only accepted rules from mixed-validity input file.
- **Key symbols + risks/study notes:** Shows normalization (e.g., reordering/simplification like `center top -> top`) and omission of invalid entries; key integration artifact for recovery behavior.

### `sources/desktop/gtk/testsuite/css/parser/background-repeat.css`
- **Purpose/role/deps:** Coverage for legacy and modern repeat syntax, two-axis forms, CSS-wide keywords, and layer lists.
- **Key symbols + risks/study notes:** Includes duplicate selectors (`g`, `h` redefined) intentionally/incidentally; exercises shorthand equivalences like `repeat no-repeat -> repeat-x`.

### `sources/desktop/gtk/testsuite/css/parser/background-repeat.ref.css`
- **Purpose/role/deps:** Canonical repeat serialization after parsing.
- **Key symbols + risks/study notes:** Validates normalization to canonical shorthands (`repeat-x`, `repeat-y`, `space`, `round`, `no-repeat`) and last-declaration-wins behavior with duplicate selectors.

### `sources/desktop/gtk/testsuite/css/parser/background-shorthand-single.css`
- **Purpose/role/deps:** Massive permutation suite for single-layer `background` shorthand token ordering (image/origin/clip/repeat/color).
- **Key symbols + risks/study notes:** Uses hundreds of selector cases to validate parser disambiguation across permutations; depends on `url("test.png")` and color keyword `pink`.

### `sources/desktop/gtk/testsuite/css/parser/background-shorthand-single.ref.css`
- **Purpose/role/deps:** Expanded longhand canonicalization for every shorthand permutation in the previous file.
- **Key symbols + risks/study notes:** Critical integration oracle: verifies default fills (`position: left top`, `size: auto`, default repeat), origin/clip mapping, and ongoing `background-image: none /* FIXME */` serialization gaps for URL-backed images.

