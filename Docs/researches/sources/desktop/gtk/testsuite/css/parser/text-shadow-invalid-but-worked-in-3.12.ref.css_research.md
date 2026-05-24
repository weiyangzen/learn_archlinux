# Research: sources/desktop/gtk/testsuite/css/parser/text-shadow-invalid-but-worked-in-3.12.ref.css

Source group: `group-010735-84d87e3a81c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/parser/keyframes-empty.ref.css`
- **Purpose/Symbols:** Canonicalized output for a stress test of many empty `@keyframes` blocks (`aaaa`…`aeue`), validating parser acceptance and stable serialization at scale.
- **Deps/Integration/Risks/Study:** Compared by `test-css-parser.c` against `keyframes-empty.css`; risk is high brittleness to ordering/format changes and parser perf regressions on large rule counts.

### `sources/desktop/gtk/testsuite/css/parser/keyframes-selectors.css`
- **Purpose/Symbols:** Input fixture for keyframe selector parsing (`from`, `to`, `10%, 50%`, `20%`).
- **Deps/Integration/Risks/Study:** Feeds parser normalization tested via `.ref`; checks selector list splitting/order behavior.

### `sources/desktop/gtk/testsuite/css/parser/keyframes-selectors.ref.css`
- **Purpose/Symbols:** Expected normalized keyframes with split selectors and ordered blocks (`from`, `10%`, `20%`, `50%`, `to`).
- **Deps/Integration/Risks/Study:** Guards canonical emission; failures indicate keyframe selector ordering/expansion regressions.

### `sources/desktop/gtk/testsuite/css/parser/letter-spacing.css`
- **Purpose/Symbols:** Valid value coverage for `letter-spacing` (`initial/inherit/unset`, `px`, `em`, `in`).
- **Deps/Integration/Risks/Study:** Baseline property acceptance test; ensures unit parsing remains broad.

### `sources/desktop/gtk/testsuite/css/parser/letter-spacing.ref.css`
- **Purpose/Symbols:** Identity reference for `letter-spacing` inputs.
- **Deps/Integration/Risks/Study:** Confirms no unexpected normalization beyond semantic equivalence.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid1.css`
- **Purpose/Symbols:** Negative unitless `line-height: -1` invalid-value fixture.
- **Deps/Integration/Risks/Study:** Paired with `.errors` and empty `.ref`; verifies rejection path.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid1.errors`
- **Purpose/Symbols:** Expected `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE` span for invalid line-height.
- **Deps/Integration/Risks/Study:** Exact location assertions are brittle to tokenizer/parser diagnostics changes.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid1.ref.css`
- **Purpose/Symbols:** Empty expected stylesheet after full rejection.
- **Deps/Integration/Risks/Study:** Confirms invalid declaration is not serialized into output.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid2.css`
- **Purpose/Symbols:** Invalid negative percent `line-height: -200%`.
- **Deps/Integration/Risks/Study:** Another semantic-invalid path for line-height constraints.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid2.errors`
- **Purpose/Symbols:** Expected unknown-value error span for negative percentage.
- **Deps/Integration/Risks/Study:** Tracks diagnostic code and location stability.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid2.ref.css`
- **Purpose/Symbols:** Empty output expectation.
- **Deps/Integration/Risks/Study:** Ensures rejection strips rule body from serialized result.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid3.css`
- **Purpose/Symbols:** Invalid negative length `line-height: -2em`.
- **Deps/Integration/Risks/Study:** Completes invalid-space coverage (number/percent/length negatives).

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid3.errors`
- **Purpose/Symbols:** Expected unknown-value error for negative length.
- **Deps/Integration/Risks/Study:** Diagnostic fidelity test.

### `sources/desktop/gtk/testsuite/css/parser/line-height-invalid3.ref.css`
- **Purpose/Symbols:** Empty reference output.
- **Deps/Integration/Risks/Study:** Confirms parser drops invalid content.

### `sources/desktop/gtk/testsuite/css/parser/line-height.css`
- **Purpose/Symbols:** Valid `line-height` matrix (`normal`, number, `%`, `em`, CSS-wide keywords).
- **Deps/Integration/Risks/Study:** Baseline acceptance and serialization stability for all supported syntactic forms.

### `sources/desktop/gtk/testsuite/css/parser/line-height.ref.css`
- **Purpose/Symbols:** Identity expected output for valid line-height cases.
- **Deps/Integration/Risks/Study:** Flags unintended canonicalization behavior changes.

### `sources/desktop/gtk/testsuite/css/parser/linear-gradient-invalid.css`
- **Purpose/Symbols:** Invalid linear-gradient grammar cases: malformed directions, duplicate tokens, bad color-space clauses.
- **Deps/Integration/Risks/Study:** Exercises parser error recovery across `background-image` and `border-image-source`.

### `sources/desktop/gtk/testsuite/css/parser/linear-gradient-invalid.errors`
- **Purpose/Symbols:** Dense syntax-error expectations (often duplicated per property per rule).
- **Deps/Integration/Risks/Study:** High maintenance due strict span matching and duplicate error emission behavior.

### `sources/desktop/gtk/testsuite/css/parser/linear-gradient-invalid.ref.css`
- **Purpose/Symbols:** Empty output expected from fully invalid gradient set.
- **Deps/Integration/Risks/Study:** Ensures invalid gradients never survive serialization.

### `sources/desktop/gtk/testsuite/css/parser/linear-gradient.css`
- **Purpose/Symbols:** Broad valid gradient coverage: directions, angles, stop lists, stop ranges, color spaces/hue interpolation, repeating variants.
- **Deps/Integration/Risks/Study:** Core compatibility fixture for modern gradient grammar support.

### `sources/desktop/gtk/testsuite/css/parser/linear-gradient.ref.css`
- **Purpose/Symbols:** Canonicalized gradients: named colors -> `rgb(...)`, directional normalization, stop expansion.
- **Deps/Integration/Risks/Study:** Reveals parser normalization policy (e.g., default direction collapse, range stop expansion).

### `sources/desktop/gtk/testsuite/css/parser/margin.css`
- **Purpose/Symbols:** Longhand `margin-*` validity set (keywords, zero, length).
- **Deps/Integration/Risks/Study:** Regression guard for per-side box-model properties.

### `sources/desktop/gtk/testsuite/css/parser/margin.ref.css`
- **Purpose/Symbols:** Identity expected serialization.
- **Deps/Integration/Risks/Study:** Detects accidental normalization drift.

### `sources/desktop/gtk/testsuite/css/parser/math.css`
- **Purpose/Symbols:** Math-function acceptance/evaluation (`min/max/clamp/round/rem/mod`, trig/log/exp/pow/hypot/sign`, constants `pi/e/infinity`).
- **Deps/Integration/Risks/Study:** High-value semantics fixture; tests which expressions fold at parse time vs remain symbolic.

### `sources/desktop/gtk/testsuite/css/parser/math.ref.css`
- **Purpose/Symbols:** Expected constant-folding results incl. `NaN` propagation and numeric precision.
- **Deps/Integration/Risks/Study:** Sensitive to float formatting/precision policy and function domain handling.

### `sources/desktop/gtk/testsuite/css/parser/math2.css`
- **Purpose/Symbols:** Edge-domain math tests: divide-by-zero-like cases, infinities, signed modulo/remainder, rounding modes.
- **Deps/Integration/Risks/Study:** Validates robust exceptional-value semantics (`NaN`, `infinite`, `-infinite`).

### `sources/desktop/gtk/testsuite/css/parser/math2.ref.css`
- **Purpose/Symbols:** Canonical exceptional outputs and finite edge-case results.
- **Deps/Integration/Risks/Study:** Critical for consistent undefined/overflow behavior across platforms.

### `sources/desktop/gtk/testsuite/css/parser/media-errors.css`
- **Purpose/Symbols:** Invalid/unknown media-query syntax and feature handling (`and/or`, unknown feature, missing parens/values).
- **Deps/Integration/Risks/Study:** Confirms parser can recover and still apply valid later rules.

### `sources/desktop/gtk/testsuite/css/parser/media-errors.errors`
- **Purpose/Symbols:** Mix of hard syntax errors and warning diagnostics for unknown feature usage.
- **Deps/Integration/Risks/Study:** Tests warning vs error classification, not just failure.

### `sources/desktop/gtk/testsuite/css/parser/media-errors.ref.css`
- **Purpose/Symbols:** Only rules from media expressions that evaluate/apply after recovery.
- **Deps/Integration/Risks/Study:** Demonstrates selective retention despite earlier broken blocks.

### `sources/desktop/gtk/testsuite/css/parser/media.css`
- **Purpose/Symbols:** Valid media integration: nested `@media`, `@import`, `@define-color`, `@keyframes`, logical ops (`not/and/comma`).
- **Deps/Integration/Risks/Study:** Exercises conditional rule inclusion with provider color-scheme set to light.

### `sources/desktop/gtk/testsuite/css/parser/media.ref.css`
- **Purpose/Symbols:** Expanded/selected output under light mode (includes imported `simple.css` rule `foo`).
- **Deps/Integration/Risks/Study:** Integration reference for at-rule scoping, import resolution, and condition evaluation.

### `sources/desktop/gtk/testsuite/css/parser/meson.build`
- **Purpose/Symbols:** Builds `test-css-parser` and registers parser fixtures from `test_data`.
- **Deps/Integration/Risks/Study:** Central test manifest; missing entries silently skip coverage, stale entries break CI consistency.

### `sources/desktop/gtk/testsuite/css/parser/min-height.css`
- **Purpose/Symbols:** Valid `min-height` values including `0px` normalization candidate.
- **Deps/Integration/Risks/Study:** Box constraint parser baseline.

### `sources/desktop/gtk/testsuite/css/parser/min-height.ref.css`
- **Purpose/Symbols:** Canonicalizes `0px` to `0`; others preserved.
- **Deps/Integration/Risks/Study:** Captures zero-unit normalization rule.

### `sources/desktop/gtk/testsuite/css/parser/min-width.css`
- **Purpose/Symbols:** Valid `min-width` mirror of `min-height`.
- **Deps/Integration/Risks/Study:** Ensures consistent horizontal/vertical parsing behavior.

### `sources/desktop/gtk/testsuite/css/parser/min-width.ref.css`
- **Purpose/Symbols:** Same normalization pattern (`0px` -> `0`).
- **Deps/Integration/Risks/Study:** Regression anchor for canonical zero formatting.

### `sources/desktop/gtk/testsuite/css/parser/newline-after-backslash-original.css`
- **Purpose/Symbols:** Realistic snippet with standalone `\` token mid-file to reproduce syntax handling.
- **Deps/Integration/Risks/Study:** Verifies parser reports error but still keeps prior valid rules.

### `sources/desktop/gtk/testsuite/css/parser/newline-after-backslash-original.errors`
- **Purpose/Symbols:** Expected syntax error at lone backslash.
- **Deps/Integration/Risks/Study:** Guards lexer escape/newline behavior.

### `sources/desktop/gtk/testsuite/css/parser/newline-after-backslash-original.ref.css`
- **Purpose/Symbols:** Output includes only valid preceding selectors; later section skipped.
- **Deps/Integration/Risks/Study:** Tests recovery boundary after fatal token.

### `sources/desktop/gtk/testsuite/css/parser/newline-after-backslash.css`
- **Purpose/Symbols:** Minimal lone-backslash file for isolated lexer error.
- **Deps/Integration/Risks/Study:** Fast smoke test of the same tokenization edge case.

### `sources/desktop/gtk/testsuite/css/parser/newline-after-backslash.errors`
- **Purpose/Symbols:** Single expected syntax error.
- **Deps/Integration/Risks/Study:** Ensures deterministic diagnostic on minimal input.

### `sources/desktop/gtk/testsuite/css/parser/newline-after-backslash.ref.css`
- **Purpose/Symbols:** Empty output expected.
- **Deps/Integration/Risks/Study:** Confirms no accidental serialization on invalid-only input.

### `sources/desktop/gtk/testsuite/css/parser/no-semicolon.css`
- **Purpose/Symbols:** Missing semicolon scenarios at declaration end and inline rule.
- **Deps/Integration/Risks/Study:** Tests warning-level recovery with retained declarations.

### `sources/desktop/gtk/testsuite/css/parser/no-semicolon.errors`
- **Purpose/Symbols:** Expected syntax warnings (not hard errors).
- **Deps/Integration/Risks/Study:** Classification accuracy matters for editor/tooling UX.

### `sources/desktop/gtk/testsuite/css/parser/no-semicolon.ref.css`
- **Purpose/Symbols:** Canonical output with inserted semicolons/normalized formatting.
- **Deps/Integration/Risks/Study:** Verifies tolerant parse + strict reserialization.

### `sources/desktop/gtk/testsuite/css/parser/not-unclosed.css`
- **Purpose/Symbols:** Invalid `:not(...)` grammar and unclosed pseudo-class input.
- **Deps/Integration/Risks/Study:** Selector parser robustness test for malformed functional pseudo-classes.

### `sources/desktop/gtk/testsuite/css/parser/not-unclosed.errors`
- **Purpose/Symbols:** Syntax errors/warnings for invalid args and EOF-unclosed function.
- **Deps/Integration/Risks/Study:** Confirms multi-error emission and span boundaries.

### `sources/desktop/gtk/testsuite/css/parser/not-unclosed.ref.css`
- **Purpose/Symbols:** Empty expected output.
- **Deps/Integration/Risks/Study:** Ensures invalid selector blocks are dropped entirely.

### `sources/desktop/gtk/testsuite/css/parser/not.css`
- **Purpose/Symbols:** Whitespace-normalization matrix for `:not()` with type/class/id/pseudo/universal arguments.
- **Deps/Integration/Risks/Study:** Stresses selector tokenizer normalization without changing semantics.

### `sources/desktop/gtk/testsuite/css/parser/not.ref.css`
- **Purpose/Symbols:** Canonicalized `:not(...)` forms, deduplicated spacing/argument formatting.
- **Deps/Integration/Risks/Study:** Useful reference for selector canonical serialization rules.

### `sources/desktop/gtk/testsuite/css/parser/nth-child.css`
- **Purpose/Symbols:** Exhaustive `an+b` parsing stress test with comments/whitespace/sign variants across `:nth-child`/`:nth-last-child`.
- **Deps/Integration/Risks/Study:** Major grammar conformance fixture; catches subtle token-join and normalization bugs.

### `sources/desktop/gtk/testsuite/css/parser/nth-child.ref.css`
- **Purpose/Symbols:** Canonical forms (`odd/even`, `n+k`, aliases `first-child/last-child` where reduced).
- **Deps/Integration/Risks/Study:** Documents parser simplifications and equivalence rewrites.

### `sources/desktop/gtk/testsuite/css/parser/number-values.css`
- **Purpose/Symbols:** Numeric literal parsing coverage (`int`, float, scientific notation with signs).
- **Deps/Integration/Risks/Study:** Uses `-gtk-dpi` as numeric sink; tests tokenizer/number normalizer.

### `sources/desktop/gtk/testsuite/css/parser/number-values.ref.css`
- **Purpose/Symbols:** Canonical numeric formatting (`2.6e2`->`260`, exponent normalization).
- **Deps/Integration/Risks/Study:** Sensitive to serializer float format policy.

### `sources/desktop/gtk/testsuite/css/parser/opacity.css`
- **Purpose/Symbols:** `opacity` valid values: keywords, decimals, percent.
- **Deps/Integration/Risks/Study:** Basic scalar/percentage acceptance coverage.

### `sources/desktop/gtk/testsuite/css/parser/opacity.ref.css`
- **Purpose/Symbols:** Identity reference output.
- **Deps/Integration/Risks/Study:** Guards against unwanted clamping/normalization shifts.

### `sources/desktop/gtk/testsuite/css/parser/outline-color.css`
- **Purpose/Symbols:** `outline-color` values including `currentColor` and explicit RGB.
- **Deps/Integration/Risks/Study:** Case-insensitive keyword handling baseline.

### `sources/desktop/gtk/testsuite/css/parser/outline-color.ref.css`
- **Purpose/Symbols:** Canonical keyword casing (`currentcolor`).
- **Deps/Integration/Risks/Study:** Validates color token normalization.

### `sources/desktop/gtk/testsuite/css/parser/outline-offset.css`
- **Purpose/Symbols:** `outline-offset` including positive/negative lengths.
- **Deps/Integration/Risks/Study:** Ensures signed length support.

### `sources/desktop/gtk/testsuite/css/parser/outline-offset.ref.css`
- **Purpose/Symbols:** Identity expected output.
- **Deps/Integration/Risks/Study:** Detects offset normalization regressions.

### `sources/desktop/gtk/testsuite/css/parser/outline-radius.css`
- **Purpose/Symbols:** Corner radius longhands with single/two-value lengths and percentages.
- **Deps/Integration/Risks/Study:** Radius grammar compatibility coverage beyond shorthand.

### `sources/desktop/gtk/testsuite/css/parser/outline-radius.ref.css`
- **Purpose/Symbols:** Identity output for accepted radius forms.
- **Deps/Integration/Risks/Study:** Confirms preserved syntax in serializer.

### `sources/desktop/gtk/testsuite/css/parser/outline-style.css`
- **Purpose/Symbols:** Enumerates supported `outline-style` keywords.
- **Deps/Integration/Risks/Study:** Guards enum table and parser keyword mapping.

### `sources/desktop/gtk/testsuite/css/parser/outline-style.ref.css`
- **Purpose/Symbols:** Identity reference.
- **Deps/Integration/Risks/Study:** Stable enumeration serialization check.

### `sources/desktop/gtk/testsuite/css/parser/outline-width.css`
- **Purpose/Symbols:** `outline-width` keyword + numeric coverage.
- **Deps/Integration/Risks/Study:** Basic width grammar acceptance.

### `sources/desktop/gtk/testsuite/css/parser/outline-width.ref.css`
- **Purpose/Symbols:** Identity expected output.
- **Deps/Integration/Risks/Study:** Detects serializer drift on simple widths.

### `sources/desktop/gtk/testsuite/css/parser/padding.css`
- **Purpose/Symbols:** Longhand `padding-*` baseline with keywords/zero/length.
- **Deps/Integration/Risks/Study:** Box model property parser regression guard.

### `sources/desktop/gtk/testsuite/css/parser/padding.ref.css`
- **Purpose/Symbols:** Identity expected serialization.
- **Deps/Integration/Risks/Study:** Confirms no unintended canonical changes.

### `sources/desktop/gtk/testsuite/css/parser/property-name-errors.css`
- **Purpose/Symbols:** Unknown property name handling (`nonexisting-property`, `-gtk-...` unknown).
- **Deps/Integration/Risks/Study:** Validates strict property registry enforcement.

### `sources/desktop/gtk/testsuite/css/parser/property-name-errors.errors`
- **Purpose/Symbols:** Expected unknown-value errors for invalid property names.
- **Deps/Integration/Risks/Study:** Diagnostic taxonomy may look odd (`UNKNOWN_VALUE`) but is contractually tested.

### `sources/desktop/gtk/testsuite/css/parser/property-name-errors.ref.css`
- **Purpose/Symbols:** Empty result after dropping invalid declarations.
- **Deps/Integration/Risks/Study:** Ensures invalid properties are not retained.

### `sources/desktop/gtk/testsuite/css/parser/pseudo-classes-known.css`
- **Purpose/Symbols:** Supported pseudo-class selector set (`:active`, `:dir`, `:drop(active)`, etc.).
- **Deps/Integration/Risks/Study:** Valid-selector acceptance matrix for GTK selector engine.

### `sources/desktop/gtk/testsuite/css/parser/pseudo-classes-known.ref.css`
- **Purpose/Symbols:** Same selectors with normalized color values.
- **Deps/Integration/Risks/Study:** Confirms parser accepts all listed known pseudos.

### `sources/desktop/gtk/testsuite/css/parser/pseudo-classes-unknown.css`
- **Purpose/Symbols:** Unknown/invalid pseudo-class and functional pseudo syntax cases.
- **Deps/Integration/Risks/Study:** Ensures selector invalidation and error reporting for unsupported pseudos.

### `sources/desktop/gtk/testsuite/css/parser/pseudo-classes-unknown.errors`
- **Purpose/Symbols:** Expected unknown-value/syntax diagnostics per malformed selector.
- **Deps/Integration/Risks/Study:** Precision of selector error spans can be fragile.

### `sources/desktop/gtk/testsuite/css/parser/pseudo-classes-unknown.ref.css`
- **Purpose/Symbols:** Empty expected output.
- **Deps/Integration/Risks/Study:** Verifies invalid selectors remove corresponding rules.

### `sources/desktop/gtk/testsuite/css/parser/radial-background-position-error.css`
- **Purpose/Symbols:** Invalid radial position phrase (`at your mom`).
- **Deps/Integration/Risks/Study:** Simple grammar negative test for radial gradient position parser.

### `sources/desktop/gtk/testsuite/css/parser/radial-background-position-error.errors`
- **Purpose/Symbols:** Expected syntax error span.
- **Deps/Integration/Risks/Study:** Tracks tokenizer/parser boundary around `at` clause.

### `sources/desktop/gtk/testsuite/css/parser/radial-background-position-error.ref.css`
- **Purpose/Symbols:** Empty output expectation.
- **Deps/Integration/Risks/Study:** Confirms invalid gradient is discarded.

### `sources/desktop/gtk/testsuite/css/parser/radial-positions.css`
- **Purpose/Symbols:** Invalid orderings of radial size/position/shape tokens.
- **Deps/Integration/Risks/Study:** Negative coverage for ambiguous positional grammar.

### `sources/desktop/gtk/testsuite/css/parser/radial-positions.errors`
- **Purpose/Symbols:** Syntax errors for each malformed radial rule.
- **Deps/Integration/Risks/Study:** Ensures parser rejects unsupported token ordering.

### `sources/desktop/gtk/testsuite/css/parser/radial-positions.ref.css`
- **Purpose/Symbols:** Empty expected output.
- **Deps/Integration/Risks/Study:** No fallback serialization for invalid radial expressions.

### `sources/desktop/gtk/testsuite/css/parser/radial.css`
- **Purpose/Symbols:** Valid radial/repeating-radial gradient coverage: shapes, size keywords, positions, color spaces, stop ranges.
- **Deps/Integration/Risks/Study:** Core fixture for radial gradient parser and serializer capability.

### `sources/desktop/gtk/testsuite/css/parser/radial.ref.css`
- **Purpose/Symbols:** Canonical radial form expansion (`ellipse farthest-corner at center` defaults, color normalization, stop expansion).
- **Deps/Integration/Risks/Study:** Defines authoritative normalization behavior for radial gradients.

### `sources/desktop/gtk/testsuite/css/parser/relative-color.css`
- **Purpose/Symbols:** Relative color syntax tests across `color()/rgb()/hsl()/hwb()/oklab()/oklch()` with channel math.
- **Deps/Integration/Risks/Study:** Exercises modern color parsing plus currentcolor-relative behavior; includes one invalid construct case.

### `sources/desktop/gtk/testsuite/css/parser/relative-color.errors`
- **Purpose/Symbols:** Single syntax error expectation (invalid channel usage in one rule).
- **Deps/Integration/Risks/Study:** Confirms partial-file recovery while preserving valid relative-color rules.

### `sources/desktop/gtk/testsuite/css/parser/relative-color.ref.css`
- **Purpose/Symbols:** Canonical resolved/normalized relative colors, with invalid rule omitted.
- **Deps/Integration/Risks/Study:** Important for color-space conversion precision and serializer format policy.

### `sources/desktop/gtk/testsuite/css/parser/resource-url.css`
- **Purpose/Symbols:** `resource://` URL handling with empty and missing targets.
- **Deps/Integration/Risks/Study:** Integration with image loading path; ensures unresolved resources degrade cleanly.

### `sources/desktop/gtk/testsuite/css/parser/resource-url.ref.css`
- **Purpose/Symbols:** Expected fallback `background-image: none /* invalid image */`.
- **Deps/Integration/Risks/Study:** Confirms parser/provider marks invalid images deterministically.

### `sources/desktop/gtk/testsuite/css/parser/rotate3d-crash.css`
- **Purpose/Symbols:** Invalid `rotate3d` arity regression case.
- **Deps/Integration/Risks/Study:** Crash-prevention test for transform-function argument validation.

### `sources/desktop/gtk/testsuite/css/parser/rotate3d-crash.errors`
- **Purpose/Symbols:** Expected syntax error at missing angle argument area.
- **Deps/Integration/Risks/Study:** Ensures graceful diagnostics rather than crash.

### `sources/desktop/gtk/testsuite/css/parser/rotate3d-crash.ref.css`
- **Purpose/Symbols:** Empty output expected.
- **Deps/Integration/Risks/Study:** Invalid transform must not serialize.

### `sources/desktop/gtk/testsuite/css/parser/selector-original.css`
- **Purpose/Symbols:** Legacy/basic selector corpus used as parser smoke coverage.
- **Deps/Integration/Risks/Study:** Historical compatibility probe; unlike many fixtures, paired ref is intentionally empty in this snapshot.

### `sources/desktop/gtk/testsuite/css/parser/selector-original.ref.css`
- **Purpose/Symbols:** Empty reference placeholder.
- **Deps/Integration/Risks/Study:** Suggests this fixture may be diagnostic-only or currently non-assertive on output.

### `sources/desktop/gtk/testsuite/css/parser/selector.css`
- **Purpose/Symbols:** Comprehensive combinator/class/id/pseudo selector matrix with many permutations.
- **Deps/Integration/Risks/Study:** Stress-tests selector normalization and legality filtering.

### `sources/desktop/gtk/testsuite/css/parser/selector.ref.css`
- **Purpose/Symbols:** Canonicalized selector output with normalized order/forms (e.g., `.b:hover`, `#b:hover`).
- **Deps/Integration/Risks/Study:** Defines selector serializer rewrite rules and retained permutations.

### `sources/desktop/gtk/testsuite/css/parser/shadow-ordering.css`
- **Purpose/Symbols:** Equivalent `box-shadow` token permutations (color/inset/order variants).
- **Deps/Integration/Risks/Study:** Validates flexible grammar parsing and normalized output ordering.

### `sources/desktop/gtk/testsuite/css/parser/shadow-ordering.ref.css`
- **Purpose/Symbols:** Canonical `box-shadow` serialization with default color injection and stable token order.
- **Deps/Integration/Risks/Study:** Ensures parse tree normalizes semantically equivalent inputs identically.

### `sources/desktop/gtk/testsuite/css/parser/shadow.css`
- **Purpose/Symbols:** Large, randomized-looking `box-shadow` grammar corpus including deprecated `alpha(@bg_color, ...)`.
- **Deps/Integration/Risks/Study:** Deep fuzz-like coverage for order, optional args, inset, color functions, and legacy syntax.

### `sources/desktop/gtk/testsuite/css/parser/shadow.errors`
- **Purpose/Symbols:** Expected deprecation warnings for `alpha(@bg_color, ...)` occurrences.
- **Deps/Integration/Risks/Study:** Distinguishes deprecated-but-accepted paths from hard parser failures.

### `sources/desktop/gtk/testsuite/css/parser/shadow.ref.css`
- **Purpose/Symbols:** Canonical shadow serialization (token order, color normalization, defaults).
- **Deps/Integration/Risks/Study:** High-sensitivity regression file for shadow parser+serializer behavior.

### `sources/desktop/gtk/testsuite/css/parser/shorthand.css`
- **Purpose/Symbols:** Simple shorthand expansion test using `border-width: 1pc 2pt 3em`.
- **Deps/Integration/Risks/Study:** Verifies 3-value shorthand expansion semantics.

### `sources/desktop/gtk/testsuite/css/parser/shorthand.ref.css`
- **Purpose/Symbols:** Expanded longhands (`top/right/bottom/left`) as expected.
- **Deps/Integration/Risks/Study:** Canonical reference for shorthand decomposer correctness.

### `sources/desktop/gtk/testsuite/css/parser/simple.css`
- **Purpose/Symbols:** Minimal valid stylesheet (`foo { color: rgb(0,0,0); }`), also imported by media tests.
- **Deps/Integration/Risks/Study:** Integration dependency for `@import` behavior in `media.css`.

### `sources/desktop/gtk/testsuite/css/parser/single-slash.css`
- **Purpose/Symbols:** Minimal invalid token file containing `/`.
- **Deps/Integration/Risks/Study:** Lexer syntax smoke test.

### `sources/desktop/gtk/testsuite/css/parser/single-slash.errors`
- **Purpose/Symbols:** Single syntax error expectation for lone slash.
- **Deps/Integration/Risks/Study:** Ensures deterministic handling of non-comment slash.

### `sources/desktop/gtk/testsuite/css/parser/single-slash.ref.css`
- **Purpose/Symbols:** Empty expected output.
- **Deps/Integration/Risks/Study:** Invalid-only file should produce no CSS.

### `sources/desktop/gtk/testsuite/css/parser/string-values.css`
- **Purpose/Symbols:** String escape parsing (`\A`, escaped quotes, backslash).
- **Deps/Integration/Risks/Study:** Ensures CSS string unescaping/normalization semantics.

### `sources/desktop/gtk/testsuite/css/parser/string-values.ref.css`
- **Purpose/Symbols:** Canonical string serialization (notably `"\’"` normalized to `'`).
- **Deps/Integration/Risks/Study:** Serializer correctness for escapes and quote choice.

### `sources/desktop/gtk/testsuite/css/parser/test-css-parser.c`
- **Purpose/Symbols:** Main parser test harness: loads CSS, captures `parsing-error`, serializes provider, diffs with `.ref.css`/`.errors`.
- **Deps/Integration/Risks/Study:** Depends on GTK/GLib and `diff_string_with_file`; central integration point for all fixtures, sensitive to diagnostic text and serialization format changes.

### `sources/desktop/gtk/testsuite/css/parser/test.png`
- **Purpose/Symbols:** Tiny PNG asset used by image-related parser tests in this suite.
- **Deps/Integration/Risks/Study:** External binary dependency for URL/image fixtures; corruption would cause unrelated test failures.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration-color.css`
- **Purpose/Symbols:** `text-decoration-color` values (`currentColor`, named, transparent, hex).
- **Deps/Integration/Risks/Study:** Color parser/keyword normalization coverage.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration-color.ref.css`
- **Purpose/Symbols:** Canonical color forms (`currentcolor`, `rgb`, `rgba`).
- **Deps/Integration/Risks/Study:** Tracks color serialization policy for text decoration subproperty.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration-line.css`
- **Purpose/Symbols:** `text-decoration-line` accepted keywords and multi-value combination.
- **Deps/Integration/Risks/Study:** Enum/list grammar coverage.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration-line.ref.css`
- **Purpose/Symbols:** Identity reference output.
- **Deps/Integration/Risks/Study:** Guards line-list parsing stability.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration-style.css`
- **Purpose/Symbols:** `text-decoration-style` keyword coverage.
- **Deps/Integration/Risks/Study:** Enumeration acceptance test.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration-style.ref.css`
- **Purpose/Symbols:** Identity output.
- **Deps/Integration/Risks/Study:** Confirms serializer preserves valid style keywords.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration.css`
- **Purpose/Symbols:** Shorthand parsing with mixed color/line/style tokens.
- **Deps/Integration/Risks/Study:** Verifies decomposition into three subproperties.

### `sources/desktop/gtk/testsuite/css/parser/text-decoration.ref.css`
- **Purpose/Symbols:** Expanded `text-decoration-*` longhands with defaults and normalized colors.
- **Deps/Integration/Risks/Study:** Canonical contract for shorthand expansion behavior.

### `sources/desktop/gtk/testsuite/css/parser/text-shadow-invalid-but-worked-in-3.12.css`
- **Purpose/Symbols:** Legacy-accepted but now-invalid `text-shadow` forms (`inset`, extra length).
- **Deps/Integration/Risks/Study:** Backward-compat regression guard ensuring strict modern parsing.

### `sources/desktop/gtk/testsuite/css/parser/text-shadow-invalid-but-worked-in-3.12.errors`
- **Purpose/Symbols:** Expected syntax errors (including repeated emission).
- **Deps/Integration/Risks/Study:** Documents changed acceptance semantics since 3.12.

### `sources/desktop/gtk/testsuite/css/parser/text-shadow-invalid-but-worked-in-3.12.ref.css`
- **Purpose/Symbols:** Empty expected output.
- **Deps/Integration/Risks/Study:** Invalid legacy forms must not serialize.

### `sources/desktop/gtk/testsuite/css/parser/text-shadow.css`
- **Purpose/Symbols:** Valid `text-shadow` values including keywords/default color behavior.
- **Deps/Integration/Risks/Study:** Baseline parse coverage for text shadow grammar.

### `sources/desktop/gtk/testsuite/css/parser/text-shadow.ref.css`
- **Purpose/Symbols:** Canonical defaults (`currentcolor`) and color normalization.
- **Deps/Integration/Risks/Study:** Ensures consistent implicit-color semantics.

### `sources/desktop/gtk/testsuite/css/parser/text-transform.css`
- **Purpose/Symbols:** `text-transform` enum coverage.
- **Deps/Integration/Risks/Study:** Straightforward keyword acceptance regression test.

### `sources/desktop/gtk/testsuite/css/parser/text-transform.ref.css`
- **Purpose/Symbols:** Identity output.
- **Deps/Integration/Risks/Study:** Confirms no unintended transformation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid1.css`
- **Purpose/Symbols:** Invalid `matrix()` arity.
- **Deps/Integration/Risks/Study:** Function argument-count enforcement.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid1.errors`
- **Purpose/Symbols:** Expected syntax error for bad `matrix` args.
- **Deps/Integration/Risks/Study:** Diagnostics guard.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid1.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid transform dropped.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid10.css`
- **Purpose/Symbols:** Invalid unit type for `scaleY(45deg)`.
- **Deps/Integration/Risks/Study:** Enforces scalar-vs-angle typing.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid10.errors`
- **Purpose/Symbols:** Syntax error at invalid angle argument.
- **Deps/Integration/Risks/Study:** Typed-argument validation check.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid10.ref.css`
- **Purpose/Symbols:** Empty expected output.
- **Deps/Integration/Risks/Study:** No serialization for invalid transform.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid11.css`
- **Purpose/Symbols:** Invalid `scaleZ(45deg)` type mismatch.
- **Deps/Integration/Risks/Study:** Same typed-arg guard for Z variant.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid11.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Consistency across scale-axis validators.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid11.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Rejection-path fixture.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid12.css`
- **Purpose/Symbols:** Invalid `skew(1,2,3)` extra arg.
- **Deps/Integration/Risks/Study:** Arity enforcement for skew.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid12.errors`
- **Purpose/Symbols:** Syntax error for 3rd parameter.
- **Deps/Integration/Risks/Study:** Function-grammar guard.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid12.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid transforms stripped.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid13.css`
- **Purpose/Symbols:** Invalid `skewX` extra args.
- **Deps/Integration/Risks/Study:** Axis-specific arity validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid13.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Regression check for argument counting.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid13.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Ensures rejection.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid14.css`
- **Purpose/Symbols:** Invalid `skewY` extra args.
- **Deps/Integration/Risks/Study:** Same as `skewX` path.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid14.errors`
- **Purpose/Symbols:** Expected syntax error.
- **Deps/Integration/Risks/Study:** Maintains consistent diagnostics.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid14.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Rejection serialization behavior.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid15.css`
- **Purpose/Symbols:** Invalid `translate(1,2,3)` arity/type.
- **Deps/Integration/Risks/Study:** Translate function signature enforcement.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid15.errors`
- **Purpose/Symbols:** Syntax error for excess args.
- **Deps/Integration/Risks/Study:** Parser strictness guard.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid15.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid transform discarded.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid16.css`
- **Purpose/Symbols:** Invalid `translate3d(1,2,3)` units/types.
- **Deps/Integration/Risks/Study:** 3D translate argument typing validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid16.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Prevents permissive parsing regressions.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid16.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Confirms full drop.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid17.css`
- **Purpose/Symbols:** Invalid `translateX(1)` missing length unit.
- **Deps/Integration/Risks/Study:** Axis translate type validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid17.errors`
- **Purpose/Symbols:** Expected syntax error.
- **Deps/Integration/Risks/Study:** Guards strict unit requirements.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid17.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid-only rule omitted.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid18.css`
- **Purpose/Symbols:** Invalid `translateY(1)` unitless value.
- **Deps/Integration/Risks/Study:** Same vertical axis validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid18.errors`
- **Purpose/Symbols:** Expected syntax error.
- **Deps/Integration/Risks/Study:** Type-check regression guard.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid18.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Rejection path.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid19.css`
- **Purpose/Symbols:** Invalid `translateZ(1)` unitless value.
- **Deps/Integration/Risks/Study:** 3D axis translate validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid19.errors`
- **Purpose/Symbols:** Expected syntax error.
- **Deps/Integration/Risks/Study:** Keeps Z-path behavior aligned.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid19.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid transform removed.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid2.css`
- **Purpose/Symbols:** Invalid `matrix3d` arity.
- **Deps/Integration/Risks/Study:** Large-arg-count validator coverage.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid2.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Prevents silent truncation/acceptance.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid2.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** No serialization for malformed matrix.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid3.css`
- **Purpose/Symbols:** Invalid `perspective(1,2,3)` arity.
- **Deps/Integration/Risks/Study:** Function signature enforcement test.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid3.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Guards perspective parser strictness.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid3.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid path behavior.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid4.css`
- **Purpose/Symbols:** Invalid `rotateZ(1,2,3)` extra args.
- **Deps/Integration/Risks/Study:** Rotation arity/type validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid4.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Ensures no permissive multi-arg parsing.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid4.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid dropped.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid5.css`
- **Purpose/Symbols:** Invalid `rotateX(2)` (missing angle unit).
- **Deps/Integration/Risks/Study:** Type enforcement for rotate axis functions.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid5.errors`
- **Purpose/Symbols:** Expected syntax error.
- **Deps/Integration/Risks/Study:** Unit requirement guard.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid5.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Rejection serialization behavior.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid6.css`
- **Purpose/Symbols:** Invalid `rotateY(2)` unitless angle.
- **Deps/Integration/Risks/Study:** Mirrors rotateX invalid typing.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid6.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Consistency across rotate axes.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid6.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid transform omitted.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid7.css`
- **Purpose/Symbols:** Invalid `scale(1,2,3)` extra parameter.
- **Deps/Integration/Risks/Study:** Scale arity validation.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid7.errors`
- **Purpose/Symbols:** Syntax error at extra arg.
- **Deps/Integration/Risks/Study:** Prevents permissive 3-arg scale parsing.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid7.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Rejection-path fixture.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid8.css`
- **Purpose/Symbols:** Invalid `scale3d(1,2,3,4,5,6)` arity.
- **Deps/Integration/Risks/Study:** 3D scale signature enforcement.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid8.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Catches over-argument acceptance bugs.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid8.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid transform removed.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid9.css`
- **Purpose/Symbols:** Invalid `scaleX(45deg)` angle where scalar expected.
- **Deps/Integration/Risks/Study:** Type checker coverage.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid9.errors`
- **Purpose/Symbols:** Syntax error expectation.
- **Deps/Integration/Risks/Study:** Prevents type-coercion regressions.

### `sources/desktop/gtk/testsuite/css/parser/transform-invalid9.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid dropped.

### `sources/desktop/gtk/testsuite/css/parser/transform.css`
- **Purpose/Symbols:** Valid transform chain with rotateX/rotateY/scale/translate.
- **Deps/Integration/Risks/Study:** Baseline transform parsing and function canonicalization coverage.

### `sources/desktop/gtk/testsuite/css/parser/transform.ref.css`
- **Purpose/Symbols:** Canonical rewrite into `rotate3d` and `translate3d` forms.
- **Deps/Integration/Risks/Study:** Defines transform normalization semantics in serializer.

### `sources/desktop/gtk/testsuite/css/parser/transition-delay.css`
- **Purpose/Symbols:** `transition-delay` valid values incl. lists and `0s`.
- **Deps/Integration/Risks/Study:** Time-value parsing and list handling baseline.

### `sources/desktop/gtk/testsuite/css/parser/transition-delay.ref.css`
- **Purpose/Symbols:** Normalizes `0s` to `0`; others preserved.
- **Deps/Integration/Risks/Study:** Time-zero canonicalization rule.

### `sources/desktop/gtk/testsuite/css/parser/transition-duration.css`
- **Purpose/Symbols:** Duration analog of delay fixture.
- **Deps/Integration/Risks/Study:** Confirms same grammar and list behavior.

### `sources/desktop/gtk/testsuite/css/parser/transition-duration.ref.css`
- **Purpose/Symbols:** `0s` -> `0` canonicalization.
- **Deps/Integration/Risks/Study:** Serializer consistency with delay property.

### `sources/desktop/gtk/testsuite/css/parser/transition-property.css`
- **Purpose/Symbols:** `transition-property` valid keywords/ident lists.
- **Deps/Integration/Risks/Study:** Property-list parser baseline.

### `sources/desktop/gtk/testsuite/css/parser/transition-property.ref.css`
- **Purpose/Symbols:** Identity output.
- **Deps/Integration/Risks/Study:** Guards list serialization stability.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid.css`
- **Purpose/Symbols:** Invalid cubic-bezier x1 out of range (`-1`).
- **Deps/Integration/Risks/Study:** Semantic validation beyond pure syntax.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid.errors`
- **Purpose/Symbols:** Expected unknown-value error.
- **Deps/Integration/Risks/Study:** Ensures constraints enforced.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid timing functions dropped.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid2.css`
- **Purpose/Symbols:** Invalid `steps(-1)` negative step count.
- **Deps/Integration/Risks/Study:** Numeric domain validation test.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid2.errors`
- **Purpose/Symbols:** Expected unknown-value error.
- **Deps/Integration/Risks/Study:** Confirms semantic-invalid classification.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid2.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid declaration not retained.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid3.css`
- **Purpose/Symbols:** Invalid `steps(3,middle)` unsupported second arg.
- **Deps/Integration/Risks/Study:** Keyword-set validation for function arg2.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid3.errors`
- **Purpose/Symbols:** Expected syntax error.
- **Deps/Integration/Risks/Study:** Guards parser rejection of unknown mode token.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function-invalid3.ref.css`
- **Purpose/Symbols:** Empty output.
- **Deps/Integration/Risks/Study:** Invalid timing function removal.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function.css`
- **Purpose/Symbols:** Valid timing functions (`ease*`, `linear`, `cubic-bezier`, `steps` start/end).
- **Deps/Integration/Risks/Study:** Functional-notation and keyword coverage.

### `sources/desktop/gtk/testsuite/css/parser/transition-timing-function.ref.css`
- **Purpose/Symbols:** Canonicalizes `steps(7,end)` to `steps(7)` (default end omitted).
- **Deps/Integration/Risks/Study:** Encodes default-value serialization rule.

### `sources/desktop/gtk/testsuite/css/parser/transition.css`
- **Purpose/Symbols:** Massive fuzz-like shorthand corpus for `transition` permutations of property/duration/delay/timing-function.
- **Deps/Integration/Risks/Study:** High-coverage parser stress input; paired ref (listed in manifest) is the key oracle for shorthand disambiguation and canonical ordering.

