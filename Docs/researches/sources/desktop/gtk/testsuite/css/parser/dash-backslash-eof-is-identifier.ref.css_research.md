# Research: sources/desktop/gtk/testsuite/css/parser/dash-backslash-eof-is-identifier.ref.css

Source group: `group-010733-1f9514bddae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/parser/background-shorthand.css`
Purpose: stress-test `background` shorthand parsing/serialization across thousands of layer permutations. Key symbols/config: mixes `url()`, gradients, colors, positions, sizes (`/`), repeats, boxes, `none`, `currentColor`, deprecated `alpha()/shade()/mix()`-style GTK funcs, and invalid token `@home`. Dependencies/integration: consumed by GTK CSS parser test harness with paired `.errors` and normalization checks. Risks/study notes: very high regression sensitivity; parser recovery and token-order ambiguity are core focus.

### `sources/desktop/gtk/testsuite/css/parser/background-shorthand.errors`
Purpose: golden diagnostics for `background-shorthand.css`. Key symbols/config: many `GTK_CSS_PARSER_WARNING_DEPRECATED` entries with exact offsets. Dependencies/integration: validates warning stability (type + source span). Risks/study notes: any tokenizer/normalizer offset shift can break tests even if semantics unchanged.

### `sources/desktop/gtk/testsuite/css/parser/background-size.css`
Purpose: positive parsing cases for `background-size`. Key symbols/config: keywords (`cover/contain/auto`), one/two-value lengths/percentages, multi-layer lists. Dependencies/integration: compared against `.ref.css` canonical form. Risks/study notes: shorthand normalization (e.g., `auto auto` collapse) is expected.

### `sources/desktop/gtk/testsuite/css/parser/background-size.ref.css`
Purpose: canonical output for background-size normalization. Key symbols/config: collapses redundant forms (`auto auto`→`auto`, `10px auto`→`10px`). Dependencies/integration: oracle for serializer behavior. Risks/study notes: confirms GTK chooses compact normalized representation.

### `sources/desktop/gtk/testsuite/css/parser/backslash-eof-is-identifier.css`
Purpose: EOF escape edge case in identifier parsing. Key symbols/config: trailing `\` in `animation-name`. Dependencies/integration: syntax recovery test with `.errors` + `.ref`. Risks/study notes: tests tokenizer EOF handling, not semantic animation behavior.

### `sources/desktop/gtk/testsuite/css/parser/backslash-eof-is-identifier.errors`
Purpose: expected warnings for unterminated escape-at-EOF case. Key symbols/config: `GTK_CSS_PARSER_WARNING_SYNTAX` spans. Dependencies/integration: verifies recoverable diagnostics. Risks/study notes: dual-location warnings indicate both declaration and block recovery paths.

### `sources/desktop/gtk/testsuite/css/parser/backslash-eof-is-identifier.ref.css`
Purpose: recovered output after EOF escape case. Key symbols/config: replacement char `�` in identifier. Dependencies/integration: confirms parser recovers with substitution token. Risks/study notes: encoding-sensitive; renderer/editor may display replacement char differently.

### `sources/desktop/gtk/testsuite/css/parser/backslash.css`
Purpose: minimal invalid-token file (`\` only). Key symbols/config: single backslash token. Dependencies/integration: hard syntax-error path test. Risks/study notes: ensures parser doesn’t hang/crash on degenerate input.

### `sources/desktop/gtk/testsuite/css/parser/backslash.errors`
Purpose: expected fatal syntax diagnostic for lone backslash. Key symbols/config: `GTK_CSS_PARSER_ERROR_SYNTAX`. Dependencies/integration: verifies non-recoverable token path. Risks/study notes: offset precision matters.

### `sources/desktop/gtk/testsuite/css/parser/backslash.ref.css`
Purpose: expected empty normalized output after fatal parse failure. Key symbols/config: empty file. Dependencies/integration: confirms no partial AST emission. Risks/study notes: good sentinel for “reject all” behavior.

### `sources/desktop/gtk/testsuite/css/parser/border-color-currentcolor.css`
Purpose: shorthand-ish check that `currentColor` is accepted for border color. Key symbols/config: `border-color: currentColor`. Dependencies/integration: expands to side-specific properties in `.ref`. Risks/study notes: case normalization expected (`currentcolor`).

### `sources/desktop/gtk/testsuite/css/parser/border-color-currentcolor.ref.css`
Purpose: canonical expansion of `border-color`. Key symbols/config: 4 side properties, lowercase `currentcolor`. Dependencies/integration: verifies shorthand expansion + casing normalization. Risks/study notes: ordering of emitted longhands is part of golden output.

### `sources/desktop/gtk/testsuite/css/parser/border-color.css`
Purpose: direct longhand coverage for border color values. Key symbols/config: CSS-wide keywords, `currentColor`, explicit `rgb()`. Dependencies/integration: should round-trip to equivalent `.ref`. Risks/study notes: serves as baseline for color-token canonicalization.

### `sources/desktop/gtk/testsuite/css/parser/border-color.ref.css`
Purpose: canonicalized border color longhands. Key symbols/config: `currentColor` normalized to `currentcolor`; `rgb` formatting normalized. Dependencies/integration: serializer oracle. Risks/study notes: highlights case-insensitive keyword normalization.

### `sources/desktop/gtk/testsuite/css/parser/border-crash-3.24.css`
Purpose: regression test for historical parser crash path. Key symbols/config: missing semicolon after `border` using deprecated `alpha()`. Dependencies/integration: paired with hard error expectations and empty ref output. Risks/study notes: validates robust error recovery after deprecated function parse.

### `sources/desktop/gtk/testsuite/css/parser/border-crash-3.24.errors`
Purpose: expected deprecated warning + syntax error for malformed declaration sequence. Key symbols/config: `WARNING_DEPRECATED` then `ERROR_SYNTAX`. Dependencies/integration: checks diagnostic ordering and recovery point. Risks/study notes: ordering regressions can fail tests.

### `sources/desktop/gtk/testsuite/css/parser/border-crash-3.24.ref.css`
Purpose: no surviving declarations after malformed crash case. Key symbols/config: empty file. Dependencies/integration: confirms parser drops invalid rule body. Risks/study notes: regression guard against partial garbage output.

### `sources/desktop/gtk/testsuite/css/parser/border-image-repeat.css`
Purpose: valid-value matrix for `border-image-repeat`. Key symbols/config: single and pair keywords. Dependencies/integration: normalized against `.ref`. Risks/study notes: two-value defaults may collapse.

### `sources/desktop/gtk/testsuite/css/parser/border-image-repeat.ref.css`
Purpose: canonical form for repeat property. Key symbols/config: `stretch stretch` normalized to `stretch`; mixed pairs preserved. Dependencies/integration: serializer normalization oracle. Risks/study notes: confirms 1-value canonical preference when equivalent.

### `sources/desktop/gtk/testsuite/css/parser/border-image-slice.css`
Purpose: syntax coverage for numeric/percent/fill combinations. Key symbols/config: 1–4 values, `%`, `fill` in varying positions, duplicate selector `f`. Dependencies/integration: compared to `.ref` for canonical reorder. Risks/study notes: `fill` ordering normalization is key behavior.

### `sources/desktop/gtk/testsuite/css/parser/border-image-slice.ref.css`
Purpose: canonical serialization of slice forms. Key symbols/config: `fill` serialized at end; value preservation otherwise. Dependencies/integration: oracle for parser+serializer canonical order rules. Risks/study notes: duplicate selector survives verbatim, so cascade-order assumptions matter.

### `sources/desktop/gtk/testsuite/css/parser/border-image-source.css`
Purpose: valid inputs for border image source. Key symbols/config: CSS-wide keywords, `none`, `linear-gradient`. Dependencies/integration: gradient colors normalized in `.ref`. Risks/study notes: confirms image-source accepts gradients in GTK parser.

### `sources/desktop/gtk/testsuite/css/parser/border-image-source.ref.css`
Purpose: canonicalized output for border-image-source. Key symbols/config: named colors converted to numeric RGB in gradients. Dependencies/integration: serializer color normalization oracle. Risks/study notes: ensure gradient token order is stable.

### `sources/desktop/gtk/testsuite/css/parser/border-image-width.css`
Purpose: full grammar coverage for border-image-width value types. Key symbols/config: numbers, lengths, percentages, `auto`, mixed quadruples. Dependencies/integration: compared to `.ref` for shorthand compaction. Risks/study notes: unitless `1 1 1 1` collapses to `1`.

### `sources/desktop/gtk/testsuite/css/parser/border-image-width.ref.css`
Purpose: canonical width serialization. Key symbols/config: 4 equal values compacted; mixed retained. Dependencies/integration: oracle for list compaction rules. Risks/study notes: compaction must preserve semantic equivalence.

### `sources/desktop/gtk/testsuite/css/parser/border-infloop-3.12.css`
Purpose: regression test for old infinite-loop bug in border parser. Key symbols/config: invalid `dot` style token. Dependencies/integration: expected syntax error and empty ref. Risks/study notes: protects against non-terminating parser state.

### `sources/desktop/gtk/testsuite/css/parser/border-infloop-3.12.errors`
Purpose: expected parser rejection for invalid border style token. Key symbols/config: `GTK_CSS_PARSER_ERROR_SYNTAX`. Dependencies/integration: validates strict token set for border style. Risks/study notes: tiny file, high signal for loop regressions.

### `sources/desktop/gtk/testsuite/css/parser/border-infloop-3.12.ref.css`
Purpose: empty output for rejected rule. Key symbols/config: none. Dependencies/integration: verifies no partial recovery accepted. Risks/study notes: sentinel for fatal parse path.

### `sources/desktop/gtk/testsuite/css/parser/border-radius-shorthand.css`
Purpose: positive and negative grammar coverage for `border-radius` shorthand. Key symbols/config: 1–4 horizontal/vertical radii with `/`, decimals, zero cases, then invalid negatives/empty/too-many tokens. Dependencies/integration: positive cases serialized in `.ref`, invalids reported in `.errors`. Risks/study notes: corner mapping and slash-expansion are core behaviors.

### `sources/desktop/gtk/testsuite/css/parser/border-radius-shorthand.errors`
Purpose: expected diagnostics for invalid radius forms. Key symbols/config: unknown-value for negatives; syntax errors for malformed slash/arity cases. Dependencies/integration: asserts strict non-negative constraints and grammar boundaries. Risks/study notes: distinguishes semantic invalid vs pure syntax invalid.

### `sources/desktop/gtk/testsuite/css/parser/border-radius-shorthand.ref.css`
Purpose: expanded longhand oracle for valid shorthand cases. Key symbols/config: full per-corner `x y` radii output; compact zero handling. Dependencies/integration: verifies expansion mapping and positional repetition rules. Risks/study notes: easiest file to inspect corner-assignment correctness.

### `sources/desktop/gtk/testsuite/css/parser/border-radius.css`
Purpose: direct longhand acceptance tests for radius properties. Key symbols/config: keywords, length, percent, two-value ellipses. Dependencies/integration: round-trips to matching `.ref`. Risks/study notes: baseline for longhand parser independent of shorthand expansion.

### `sources/desktop/gtk/testsuite/css/parser/border-radius.ref.css`
Purpose: canonical longhand serialization for radius values. Key symbols/config: unchanged valid tokens. Dependencies/integration: validates lossless parse for longhands. Risks/study notes: low-risk control file.

### `sources/desktop/gtk/testsuite/css/parser/border-shorthand.css`
Purpose: broad permutation corpus for `border` and side shorthands with mixed order and partial omission. Key symbols/config: `border`, `border-top/right/bottom/left`, color/style/width permutations, repeated overwrites. Dependencies/integration: `.ref` expands to explicit longhands and border-image resets. Risks/study notes: excellent for cascade overwrite and defaulting semantics.

### `sources/desktop/gtk/testsuite/css/parser/border-shorthand.ref.css`
Purpose: canonical expansion and final-cascade result for border shorthand corpus. Key symbols/config: side-specific `*-color/style/width` plus `border-image-*` resets when full `border` used. Dependencies/integration: main oracle for shorthand decomposition and declaration override ordering. Risks/study notes: very sensitive to declaration order and default-value rules.

### `sources/desktop/gtk/testsuite/css/parser/border-spacing.css`
Purpose: parser coverage for single/two-value `border-spacing`. Key symbols/config: zero, length units, mixed units. Dependencies/integration: compared with `.ref` expansion. Risks/study notes: single value should duplicate to two axes.

### `sources/desktop/gtk/testsuite/css/parser/border-spacing.ref.css`
Purpose: canonical two-axis output for border spacing. Key symbols/config: one-value inputs duplicated (`x y`). Dependencies/integration: serializer normalization check. Risks/study notes: verifies table-layout related value normalization path.

### `sources/desktop/gtk/testsuite/css/parser/border-style.css`
Purpose: accepted keyword set for border style longhands. Key symbols/config: CSS-wide keywords + style keywords (`none`, `solid`, `inset`, etc.). Dependencies/integration: round-trip control with `.ref`. Risks/study notes: validates full accepted enum.

### `sources/desktop/gtk/testsuite/css/parser/border-style.ref.css`
Purpose: canonical output for border-style longhands. Key symbols/config: unchanged valid values. Dependencies/integration: confirms no unexpected normalization. Risks/study notes: low complexity baseline.

### `sources/desktop/gtk/testsuite/css/parser/border-width.css`
Purpose: border width longhand value acceptance. Key symbols/config: CSS-wide keywords, `0`, `10px`. Dependencies/integration: matched to `.ref`. Risks/study notes: simple control for width parser.

### `sources/desktop/gtk/testsuite/css/parser/border-width.ref.css`
Purpose: canonical width output for valid longhands. Key symbols/config: unchanged values. Dependencies/integration: baseline oracle. Risks/study notes: useful sanity check during parser refactors.

### `sources/desktop/gtk/testsuite/css/parser/border.css`
Purpose: negative/positive grammar tests for `border-image-width`. Key symbols/config: valid numeric forms, then invalid tokens (`oops`, booleans, negatives, bad units, too many values, malformed semicolon). Dependencies/integration: `.errors` records failures; `.ref` keeps only accepted rules. Risks/study notes: demonstrates parser dropping invalid declarations selectively.

### `sources/desktop/gtk/testsuite/css/parser/border.errors`
Purpose: expected syntax/unknown-value diagnostics for invalid `border.css` cases. Key symbols/config: mix of `ERROR_SYNTAX` and `ERROR_UNKNOWN_VALUE`. Dependencies/integration: validates classification of lexical vs semantic invalidity. Risks/study notes: line mapping tied to exact malformed token location.

### `sources/desktop/gtk/testsuite/css/parser/border.ref.css`
Purpose: canonical surviving declarations from mixed-validity input. Key symbols/config: compaction (`0 0 0 0`→`0`), invalid selectors omitted. Dependencies/integration: verifies partial-recovery behavior. Risks/study notes: confirms parser keeps later valid rule `n` despite earlier failures.

### `sources/desktop/gtk/testsuite/css/parser/box-shadow.css`
Purpose: syntax coverage for box-shadow forms. Key symbols/config: keywords, `none`, blur/spread arities, explicit/inferred color, `inset`, comma-separated list. Dependencies/integration: normalized against `.ref`. Risks/study notes: default color insertion is key behavior.

### `sources/desktop/gtk/testsuite/css/parser/box-shadow.ref.css`
Purpose: canonical shadow serialization. Key symbols/config: implicit color resolved to `currentcolor`, named colors converted to RGB, token order normalized (`inset` moved). Dependencies/integration: serializer oracle. Risks/study notes: ordering/canonical color output often trips diffs.

### `sources/desktop/gtk/testsuite/css/parser/calc-errors.css`
Purpose: intentionally invalid `calc()` expressions across type/domain/operator/parenthesis errors. Key symbols/config: unit mismatch, illegal multiplication/division, bad nesting, stray tokens. Dependencies/integration: should generate only errors and no ref output. Risks/study notes: high-value grammar guard for expression parser.

### `sources/desktop/gtk/testsuite/css/parser/calc-errors.errors`
Purpose: expected syntax diagnostics for each invalid calc case. Key symbols/config: all `GTK_CSS_PARSER_ERROR_SYNTAX` with precise spans. Dependencies/integration: validates robust rejection and recovery per declaration. Risks/study notes: expression parser changes can shift many offsets.

### `sources/desktop/gtk/testsuite/css/parser/calc-errors.ref.css`
Purpose: empty oracle for all-invalid calc file. Key symbols/config: none. Dependencies/integration: ensures no invalid declaration is accepted. Risks/study notes: binary pass/fail sentinel.

### `sources/desktop/gtk/testsuite/css/parser/calc-simple.css`
Purpose: valid `calc()` usage in multiple property grammars. Key symbols/config: margin shorthand, background-position/gradient stop math, border radius math, border widths in shorthand contexts. Dependencies/integration: compared to `.ref` for evaluated/canonicalized results. Risks/study notes: cross-property calc coercion is being exercised.

### `sources/desktop/gtk/testsuite/css/parser/calc-simple.ref.css`
Purpose: normalized/evaluated output for simple calc cases. Key symbols/config: calc simplification to literals where possible; shorthand expansion for margin/border/radius. Dependencies/integration: oracle for both math engine and property-specific serialization. Risks/study notes: shows where GTK keeps `calc()` vs reduces fully.

### `sources/desktop/gtk/testsuite/css/parser/calc.css`
Purpose: advanced valid calc coverage (unit algebra, nested calc, precedence). Key symbols/config: time arithmetic, percent-length combos, multiplication/division nesting, calc-in-calc. Dependencies/integration: expected simplifications in `.ref`. Risks/study notes: floating precision and canonical term ordering are key.

### `sources/desktop/gtk/testsuite/css/parser/calc.ref.css`
Purpose: evaluated canonical results from `calc.css`. Key symbols/config: reduced literals (`24px`, `1px`), reordered sums (`calc(1em + 3px)`), float artifact in duration. Dependencies/integration: oracle for evaluator + canonicalizer. Risks/study notes: exact float formatting (`0.800000...`) is intentional and brittle.

### `sources/desktop/gtk/testsuite/css/parser/cdo-cdc.css`
Purpose: CSS 2.1 CDO/CDC token handling (`<!--`/`-->`). Key symbols/config: comment-like wrappers around real rule. Dependencies/integration: parser should ignore wrappers and keep inner rule. Risks/study notes: legacy HTML-style token compatibility.

### `sources/desktop/gtk/testsuite/css/parser/cdo-cdc.ref.css`
Purpose: canonical surviving rule from CDO/CDC input. Key symbols/config: `label { color: red; }` normalized RGB. Dependencies/integration: confirms token filtering behavior. Risks/study notes: regression target for tokenizer front-end.

### `sources/desktop/gtk/testsuite/css/parser/close-at-end-of-file.css`
Purpose: missing closing `}` and missing semicolon at EOF recovery test. Key symbols/config: single color declaration in unterminated block. Dependencies/integration: paired with warning diagnostics and recovered ref. Risks/study notes: EOF recovery policy validation.

### `sources/desktop/gtk/testsuite/css/parser/close-at-end-of-file.errors`
Purpose: expected warnings for unclosed declaration/block at EOF. Key symbols/config: two `WARNING_SYNTAX` entries spanning to EOF. Dependencies/integration: ensures parser reports but still recovers. Risks/study notes: line/column end-span semantics are explicit.

### `sources/desktop/gtk/testsuite/css/parser/close-at-end-of-file.ref.css`
Purpose: recovered canonical rule with inserted semicolon/closure. Key symbols/config: normalized `rgb(...)` declaration retained. Dependencies/integration: demonstrates graceful recovery with AST emission. Risks/study notes: distinguishes warnings from fatal errors.

### `sources/desktop/gtk/testsuite/css/parser/color-mix.css`
Purpose: broad coverage of `color-mix()` grammar, color spaces, hue interpolation keywords, percentages, error cases. Key symbols/config: srgb/srgb-linear/hsl/hwb/oklab/oklch/display-p3/xyz/rec2020/rec2100-pq, `currentColor`, `transparent`, invalid forms p–u. Dependencies/integration: `.errors` for invalid subset and `.ref` for canonical or computed results. Risks/study notes: mixes both legacy and modern color pipeline paths.

### `sources/desktop/gtk/testsuite/css/parser/color-mix.errors`
Purpose: expected syntax errors for malformed `color-mix()` invocations. Key symbols/config: six `ERROR_SYNTAX` entries for missing arguments/invalid modifiers. Dependencies/integration: validates strict grammar boundaries. Risks/study notes: hue-method validation is specifically exercised.

### `sources/desktop/gtk/testsuite/css/parser/color-mix.ref.css`
Purpose: canonical/computed outputs for valid color-mix cases. Key symbols/config: some mixes reduced to absolute `color(...)`/`oklab` values; some retained as `color-mix(...)` with normalized arguments. Dependencies/integration: verifies both compile-time folding and deferred evaluation decisions. Risks/study notes: space-conversion math outputs are precision-sensitive.

### `sources/desktop/gtk/testsuite/css/parser/color.css`
Purpose: comprehensive color parser coverage (legacy + modern syntax). Key symbols/config: named/hex/rgb(a), space-separated `rgb`, calc channels, `color()` spaces, `oklab/oklch/hwb`, deprecated GTK funcs (`lighter/darker/shade/alpha/mix`), `@define-color`/`@name`. Dependencies/integration: `.errors` logs deprecation warnings; `.ref` shows normalization. Risks/study notes: bridges GTK legacy color API with CSS Color 4 features.

### `sources/desktop/gtk/testsuite/css/parser/color.errors`
Purpose: expected deprecated warnings for legacy color functions. Key symbols/config: six `WARNING_DEPRECATED` entries. Dependencies/integration: ensures deprecated-but-accepted behavior stays stable. Risks/study notes: warning count/location changes can indicate parser policy shifts.

### `sources/desktop/gtk/testsuite/css/parser/color.ref.css`
Purpose: canonicalized output for wide color syntax set. Key symbols/config: keyword/case normalization, numeric conversion, alpha normalization, modern color-space preservation, computed outputs for legacy functions. Dependencies/integration: main oracle for color normalization pipeline. Risks/study notes: mixed “computed vs preserved” behavior should be studied before changing serializer.

### `sources/desktop/gtk/testsuite/css/parser/colors-errors.css`
Purpose: invalid color syntax corpus. Key symbols/config: bad hex lengths, unknown names, malformed rgb/rgba separators/arity, invalid `color()` arguments. Dependencies/integration: all cases should fail with `.errors`; empty `.ref`. Risks/study notes: tests strict parsing across comma and space syntaxes.

### `sources/desktop/gtk/testsuite/css/parser/colors-errors.errors`
Purpose: expected diagnostics for invalid color cases. Key symbols/config: early unknown-value for invalid hex; many syntax errors for malformed functions. Dependencies/integration: diagnostic regression oracle. Risks/study notes: important for validating tokenizer vs semantic error boundaries.

### `sources/desktop/gtk/testsuite/css/parser/colors-errors.ref.css`
Purpose: empty output for fully invalid color file. Key symbols/config: none. Dependencies/integration: confirms no invalid declaration leakage. Risks/study notes: strict rejection baseline.

### `sources/desktop/gtk/testsuite/css/parser/colors-red.css`
Purpose: equivalence corpus for many “red” syntactic forms. Key symbols/config: named, rgb(a), hex (case variants), whitespace/comment-heavy syntaxes, modern space-separated form with `/`. Dependencies/integration: normalized to identical output in `.ref`. Risks/study notes: tokenizer robustness and comment handling are central.

### `sources/desktop/gtk/testsuite/css/parser/colors-red.ref.css`
Purpose: canonical equivalence oracle. Key symbols/config: every valid input serialized to `rgb(255,0,0)`. Dependencies/integration: validates normalization idempotence. Risks/study notes: useful quick smoke test for color parser regressions.

### `sources/desktop/gtk/testsuite/css/parser/comment-detection.css`
Purpose: comment delimiter edge-case detection. Key symbols/config: tricky `/*/`, `/*\*/`, `/**/` patterns around rules. Dependencies/integration: parser should ignore/comment out first rule and keep later valid ones. Risks/study notes: lexer comment-state correctness test.

### `sources/desktop/gtk/testsuite/css/parser/comment-detection.ref.css`
Purpose: expected surviving rules after comment parsing. Key symbols/config: only `b` and `c` remain with `inherit`. Dependencies/integration: confirms comment parsing boundaries. Risks/study notes: regression here usually indicates lexer bug, not property parser bug.

### `sources/desktop/gtk/testsuite/css/parser/conic.css`
Purpose: valid conic-gradient grammar coverage. Key symbols/config: `from`, `at`, angle units, color-space/hue modifiers, stop position shortcuts. Dependencies/integration: normalized/serialized in `.ref`. Risks/study notes: ordering normalization (`at ... from ...`) is explicit.

### `sources/desktop/gtk/testsuite/css/parser/conic.ref.css`
Purpose: canonical conic-gradient serialization. Key symbols/config: named colors→RGB, reordered gradient clauses, preserved stop lists including implicit stop tokens. Dependencies/integration: oracle for gradient parser+serializer. Risks/study notes: clause reordering rules are easy to break.

### `sources/desktop/gtk/testsuite/css/parser/cross-fade-basic.css`
Purpose: valid baseline for `cross-fade()` image function, including nested cross-fade. Key symbols/config: optional percentage, image/gradient arguments. Dependencies/integration: no companion ref shown here; likely parse-only acceptance test. Risks/study notes: nested function recursion path tested.

### `sources/desktop/gtk/testsuite/css/parser/cross-fade-crash-4101.css`
Purpose: crash regression for malformed `cross-fade()` with `-gtk-icontheme()` and empty `image()`. Key symbols/config: percentage + GTK-specific image source + invalid second arg. Dependencies/integration: should error and produce empty ref. Risks/study notes: protects mixed legacy/modern image-function parser boundary.

### `sources/desktop/gtk/testsuite/css/parser/cross-fade-crash-4101.errors`
Purpose: expected syntax error location for crash case. Key symbols/config: one `ERROR_SYNTAX` near closing function. Dependencies/integration: diagnostic oracle. Risks/study notes: confirms fail-fast without crash.

### `sources/desktop/gtk/testsuite/css/parser/cross-fade-crash-4101.ref.css`
Purpose: empty output for malformed cross-fade regression. Key symbols/config: none. Dependencies/integration: ensures invalid rule dropped. Risks/study notes: fatal-path sentinel.

### `sources/desktop/gtk/testsuite/css/parser/css-21-malformed-declarations.css`
Purpose: CSS 2.1 error-recovery behavior for malformed declarations. Key symbols/config: missing `:`, missing value, unexpected `{}` inside declaration list. Dependencies/integration: `.errors` tracks syntax/warnings; `.ref` checks final valid declaration wins. Risks/study notes: tests declaration-list recovery, not property semantics.

### `sources/desktop/gtk/testsuite/css/parser/css-21-malformed-declarations.errors`
Purpose: expected mixed syntax errors/warnings during malformed declaration recovery. Key symbols/config: both `ERROR_SYNTAX` and `WARNING_SYNTAX` with spans. Dependencies/integration: validates recovery granularity. Risks/study notes: warning vs error classification is part of contract.

### `sources/desktop/gtk/testsuite/css/parser/css-21-malformed-declarations.ref.css`
Purpose: recovered canonical result per selector after malformed declarations. Key symbols/config: each rule ends as `color: green`. Dependencies/integration: confirms parser skips bad fragments and keeps later valid declaration. Risks/study notes: essential for standards-style robustness.

### `sources/desktop/gtk/testsuite/css/parser/css-21-malformed-statements.css`
Purpose: malformed top-level statement recovery tests. Key symbols/config: unexpected at-keywords, stray braces/parentheses. Dependencies/integration: paired with errors and empty ref. Risks/study notes: validates stylesheet-level synchronization logic.

### `sources/desktop/gtk/testsuite/css/parser/css-21-malformed-statements.errors`
Purpose: expected syntax errors for malformed statements. Key symbols/config: four top-level `ERROR_SYNTAX` entries. Dependencies/integration: parser should reject without output rules. Risks/study notes: crucial for avoiding parser state corruption.

### `sources/desktop/gtk/testsuite/css/parser/css-21-malformed-statements.ref.css`
Purpose: empty oracle for completely malformed statement file. Key symbols/config: none. Dependencies/integration: no valid rules expected. Risks/study notes: ensures strict top-level recovery behavior.

### `sources/desktop/gtk/testsuite/css/parser/currentcolor-everywhere.css`
Purpose: validates `currentColor` usage across legacy and modern color functions. Key symbols/config: `@define-color`, `shade/alpha/mix`, `color-mix`, `color(from ...)`. Dependencies/integration: `.errors` captures legacy deprecation warnings; `.ref` normalizes casing/formulas. Risks/study notes: intersects legacy GTK color API and CSS Color 5 relative-color syntax.

### `sources/desktop/gtk/testsuite/css/parser/currentcolor-everywhere.errors`
Purpose: expected deprecation warnings for legacy functions using `currentColor`. Key symbols/config: multiple `WARNING_DEPRECATED` entries on `shade/alpha/mix`. Dependencies/integration: ensures warnings emitted while declarations remain usable. Risks/study notes: warning positions include both function and named-color references.

### `sources/desktop/gtk/testsuite/css/parser/currentcolor-everywhere.ref.css`
Purpose: canonical output for currentColor cross-feature tests. Key symbols/config: lowercase `currentcolor`, normalized relative-color calc (`alpha * 0.5`), red keyword normalized in `color-mix`. Dependencies/integration: serializer and expression-normalization oracle. Risks/study notes: relative color expression serialization is a likely churn area.

### `sources/desktop/gtk/testsuite/css/parser/dash-backslash-eof-is-identifier.css`
Purpose: identifier edge case `-\` at EOF. Key symbols/config: malformed `animation-name`. Dependencies/integration: recoverable warnings + ref substitution. Risks/study notes: tests dash-prefix identifier lexing with EOF escape.

### `sources/desktop/gtk/testsuite/css/parser/dash-backslash-eof-is-identifier.errors`
Purpose: expected warnings for dash+escape EOF case. Key symbols/config: two `WARNING_SYNTAX` diagnostics. Dependencies/integration: confirms parser recovery path. Risks/study notes: offsets prove tokenization enters identifier context before EOF.

### `sources/desktop/gtk/testsuite/css/parser/dash-backslash-eof-is-identifier.ref.css`
Purpose: recovered serialized identifier for malformed token. Key symbols/config: `animation-name: -�;`. Dependencies/integration: recovery output oracle. Risks/study notes: replacement char behavior mirrors non-dash case.

### `sources/desktop/gtk/testsuite/css/parser/dash-backslash-newline-is-delim.css`
Purpose: checks `-\` followed by newline tokenization as delimiter error case. Key symbols/config: interrupted declaration at newline. Dependencies/integration: should fail and yield empty ref. Risks/study notes: distinguishes newline-escaped behavior from EOF escape behavior.

### `sources/desktop/gtk/testsuite/css/parser/dash-backslash-newline-is-delim.errors`
Purpose: expected syntax/warning set for newline-delim case. Key symbols/config: one `ERROR_SYNTAX` plus two `WARNING_SYNTAX`. Dependencies/integration: ensures layered diagnostics from token + block recovery. Risks/study notes: good lexer newline handling regression test.

### `sources/desktop/gtk/testsuite/css/parser/dash-backslash-newline-is-delim.ref.css`
Purpose: empty output for invalid newline delimiter case. Key symbols/config: none. Dependencies/integration: validates declaration rejection. Risks/study notes: contrasts with EOF-recovery identifier tests.

### `sources/desktop/gtk/testsuite/css/parser/dash-dash-eof-is-identifier.css`
Purpose: EOF handling for `--` custom-ident-like token in `animation-name`. Key symbols/config: terminal `--` without terminator. Dependencies/integration: recoverable warning with preserved identifier in ref. Risks/study notes: custom-property-like tokenization boundary check.

### `sources/desktop/gtk/testsuite/css/parser/dash-dash-eof-is-identifier.errors`
Purpose: expected warnings for unterminated declaration at EOF. Key symbols/config: two `WARNING_SYNTAX` entries. Dependencies/integration: parser should still capture identifier token. Risks/study notes: ensures no misclassification as delim error.

### `sources/desktop/gtk/testsuite/css/parser/dash-dash-eof-is-identifier.ref.css`
Purpose: recovered rule with `animation-name: --;`. Key symbols/config: identifier preserved verbatim. Dependencies/integration: confirms EOF closure insertion behavior. Risks/study notes: useful for custom property tokenizer parity.

### `sources/desktop/gtk/testsuite/css/parser/dash-eof-is-delim.css`
Purpose: single `-` EOF should be delimiter/syntax error, not identifier. Key symbols/config: `animation-name: -` at EOF. Dependencies/integration: paired with errors and empty ref. Risks/study notes: lexical distinction from `--` and `-\` tests.

### `sources/desktop/gtk/testsuite/css/parser/dash-eof-is-delim.errors`
Purpose: expected syntax/warning diagnostics for lone dash at EOF. Key symbols/config: one `ERROR_SYNTAX`, two warnings. Dependencies/integration: verifies invalid token classification. Risks/study notes: span details important for lexer regression triage.

### `sources/desktop/gtk/testsuite/css/parser/dash-eof-is-delim.ref.css`
Purpose: no recovered declarations for lone-dash case. Key symbols/config: empty file. Dependencies/integration: confirms hard rejection. Risks/study notes: complements nearby identifier edge tests.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-01.css`
Purpose: minimal invalid declaration (missing colon/value). Key symbols/config: `* { color }`. Dependencies/integration: should error and produce empty ref. Risks/study notes: baseline malformed declaration unit test.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-01.errors`
Purpose: expected syntax + warning diagnostics for invalid declaration. Key symbols/config: `ERROR_SYNTAX` and `WARNING_SYNTAX`. Dependencies/integration: tests parser recovery messaging. Risks/study notes: tiny but high-signal sanity check.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-01.ref.css`
Purpose: empty oracle for entirely invalid rule body. Key symbols/config: none. Dependencies/integration: ensures no declaration salvage. Risks/study notes: baseline reject case.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-02.css`
Purpose: valid declaration followed by malformed one in same block. Key symbols/config: `color:green; color`. Dependencies/integration: recovery should preserve first declaration. Risks/study notes: declaration-list synchronization test.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-02.errors`
Purpose: expected diagnostics for malformed trailing declaration. Key symbols/config: syntax error + warning span. Dependencies/integration: validates recovery doesn’t discard prior valid tokens. Risks/study notes: precise failure point after semicolon.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-02.ref.css`
Purpose: recovered output keeps valid `color: green`. Key symbols/config: normalized RGB value. Dependencies/integration: confirms partial-block salvage behavior. Risks/study notes: important for robust editor/live-reload experience.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-03.css`
Purpose: malformed middle declaration with later valid override. Key symbols/config: `color:red; color; color:green`. Dependencies/integration: parser should recover and keep final declaration result. Risks/study notes: tests forward recovery past malformed token.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-03.errors`
Purpose: expected diagnostics around malformed middle token and recovery span. Key symbols/config: syntax error + warning covering skipped chunk. Dependencies/integration: ensures parser resumes at next valid declaration. Risks/study notes: skip-window correctness matters.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-03.ref.css`
Purpose: final recovered value should be green. Key symbols/config: single normalized color output. Dependencies/integration: oracle for “last valid wins” after recovery. Risks/study notes: confirms cascade still applied after errors.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-04.css`
Purpose: missing value after colon case. Key symbols/config: `color:` trailing. Dependencies/integration: should keep previous valid declaration in same block. Risks/study notes: value-missing specific grammar failure.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-04.errors`
Purpose: expected syntax + warning for empty value. Key symbols/config: error at `}` boundary. Dependencies/integration: recovery diagnostics oracle. Risks/study notes: boundary-token error anchoring.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-04.ref.css`
Purpose: recovered preserved green color. Key symbols/config: normalized RGB output only. Dependencies/integration: partial recovery verification. Risks/study notes: consistent with CSS 2.1 recovery model.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-05.css`
Purpose: invalid empty declaration between valid ones. Key symbols/config: `color:red; color:; color:green`. Dependencies/integration: parser should recover to final valid value. Risks/study notes: tests intra-block restart after colon error.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-05.errors`
Purpose: diagnostics for empty declaration and skipped text. Key symbols/config: syntax + warning pair. Dependencies/integration: recovery-coverage oracle. Risks/study notes: span determines what parser drops.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-05.ref.css`
Purpose: recovered result retains final green value. Key symbols/config: one normalized color declaration. Dependencies/integration: confirms forward recovery semantics. Risks/study notes: same pattern as malformed-declarations suite.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-06.css`
Purpose: unexpected `{}` tokens inside declaration list. Key symbols/config: `color{;color:maroon}` fragment. Dependencies/integration: parser should ignore malformed fragment and keep prior valid declaration. Risks/study notes: brace-driven synchronization behavior.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-06.errors`
Purpose: expected syntax + warning for unexpected `{` in declaration context. Key symbols/config: one hard syntax point with broad warning span. Dependencies/integration: confirms parser skips until block end safely. Risks/study notes: parser-state recovery stressor.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-06.ref.css`
Purpose: recovered output keeps only valid green color. Key symbols/config: normalized RGB. Dependencies/integration: oracle for malformed sub-block rejection. Risks/study notes: prevents nested-block confusion in declarations.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-07.css`
Purpose: malformed sub-block then trailing valid declaration. Key symbols/config: `color{...}; color:green`. Dependencies/integration: parser should recover and honor trailing valid declaration. Risks/study notes: important for post-error continuation.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-07.errors`
Purpose: diagnostics for malformed sub-block plus recovery span to next valid token. Key symbols/config: syntax + warning. Dependencies/integration: verifies resynchronization point. Risks/study notes: watch for over-skipping that would drop trailing valid declarations.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-07.ref.css`
Purpose: recovered output with final green declaration. Key symbols/config: normalized color. Dependencies/integration: confirms successful continuation after malformed chunk. Risks/study notes: recovery quality indicator.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-08.css`
Purpose: unterminated string in declaration value. Key symbols/config: `content: 'Hello` EOF. Dependencies/integration: should emit errors/warnings and no ref output. Risks/study notes: lexer string-termination robustness test.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-08.errors`
Purpose: expected unknown-value plus syntax warnings for unterminated string/EOF. Key symbols/config: mixed error classes with EOF spans. Dependencies/integration: validates tokenizer+parser coordinated recovery. Risks/study notes: distinguishes lexical unknown value from structural syntax warnings.

### `sources/desktop/gtk/testsuite/css/parser/declarations-invalid-08.ref.css`
Purpose: empty output for unterminated-string file. Key symbols/config: none. Dependencies/integration: ensures invalid value not serialized. Risks/study notes: fatal lexical error sentinel.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-01.css`
Purpose: minimal valid empty declaration block. Key symbols/config: `* {}`. Dependencies/integration: parse-only/empty-output acceptance case. Risks/study notes: confirms empty rules are legal and ignored semantically.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-01.ref.css`
Purpose: expected empty normalized output for empty rule. Key symbols/config: empty file. Dependencies/integration: no declarations serialized. Risks/study notes: baseline no-op case.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-02.css`
Purpose: valid declaration using shorthand-like `font` syntax. Key symbols/config: `font: 15px Sans`. Dependencies/integration: has warning file, so parser accepts but flags syntax policy nuance. Risks/study notes: likely GTK-specific partial font shorthand support/restriction path.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-02.errors`
Purpose: expected warning for `font` declaration handling. Key symbols/config: `GTK_CSS_PARSER_WARNING_SYNTAX` over declaration span. Dependencies/integration: indicates recoverable/non-fatal parse with warning contract. Risks/study notes: this case should be reviewed when touching font shorthand parser behavior.

