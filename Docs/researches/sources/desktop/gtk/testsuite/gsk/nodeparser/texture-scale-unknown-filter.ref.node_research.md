# Research: sources/desktop/gtk/testsuite/gsk/nodeparser/texture-scale-unknown-filter.ref.node

Source group: `group-010753-85fe5212fc0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/at-rule.errors`
- **Purpose:** Expected diagnostics for invalid/unsupported at-rules.
- **Key symbols/config:** `GTK_CSS_PARSER_ERROR_SYNTAX`, `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE` at specific ranges.
- **Deps/integration:** Consumed by nodeparser test harness with `at-rule.node`/`.ref.node`.
- **Risks/study:** Line/column-sensitive; useful for checking error recovery path stability.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/at-rule.node`
- **Purpose:** Inputs covering unknown rule block (`@foo`), disallowed `@import`, and malformed/unsupported `@cicp`.
- **Key symbols/config:** `@foo {}`, `@import "foo";`, `@cicp "foo" {}`.
- **Deps/integration:** Feeds parser; should match `at-rule.errors` and empty ref output.
- **Risks/study:** At-rule grammar boundaries and whitelist enforcement.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/at-rule.ref.node`
- **Purpose:** Empty canonical output after rejecting all top-level entries.
- **Key symbols/config:** No nodes emitted.
- **Deps/integration:** Confirms parser drops invalid at-rule content.
- **Risks/study:** Distinguishes “error + no AST” behavior from fallback-node behavior.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/blend-unknown-mode.errors`
- **Purpose:** Verifies invalid blend mode token produces syntax error.
- **Key symbols/config:** Error at `mode: diff`.
- **Deps/integration:** Paired with fallback ref node.
- **Risks/study:** Token classification for blend mode enum.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/blend-unknown-mode.node`
- **Purpose:** Negative test for unsupported `blend.mode`.
- **Key symbols/config:** `mode: diff;`.
- **Deps/integration:** Parser should ignore bad mode and keep node defaults.
- **Risks/study:** Ensures invalid property does not invalidate whole node.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/blend-unknown-mode.ref.node`
- **Purpose:** Canonical fallback blend with default `bottom`/`top` colors.
- **Key symbols/config:** No `mode` retained.
- **Deps/integration:** Demonstrates partial recovery behavior.
- **Risks/study:** Confirms default child injection for missing required inputs.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/blend.node`
- **Purpose:** Positive coverage for blend node ordering and mode parsing.
- **Key symbols/config:** Explicit `bottom`, `top`; modes `color-dodge`, `difference`.
- **Deps/integration:** Compared against normalized property order in ref.
- **Risks/study:** Tests property order independence and default handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/blend.ref.node`
- **Purpose:** Normalized blend AST serialization.
- **Key symbols/config:** Canonical ordering (`mode` then children), implicit defaults for empty `color`.
- **Deps/integration:** Golden output for blend parser/serializer.
- **Risks/study:** Helpful for detecting order/regression noise in formatter.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/border.node`
- **Purpose:** Border parsing with rounded outlines, widths, and modern color spaces.
- **Key symbols/config:** `outline`, `widths`, multiple color syntaxes including `color(rec2100-pq ...)`.
- **Deps/integration:** Exercises color parser + border shorthand expansion.
- **Risks/study:** Component count normalization and color conversion precision.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/border.ref.node`
- **Purpose:** Canonical border output after normalization.
- **Key symbols/config:** Width list compressed (`2 1 3`), colors normalized to canonical forms.
- **Deps/integration:** Validates serializer compaction rules.
- **Risks/study:** Potential mismatch if width/alpha canonicalization changes.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/box-shadow.node`
- **Purpose:** Tests outset-shadow with non-sRGB color space and blur.
- **Key symbols/config:** `outset-shadow`, `blur: 2`, `color(rec2100-pq ... / 0.75)`.
- **Deps/integration:** Parser should add missing default outline.
- **Risks/study:** Default geometry insertion for shadow nodes.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/box-shadow.ref.node`
- **Purpose:** Canonical shadow node including implicit outline.
- **Key symbols/config:** Added `outline: 0 0 50 50`.
- **Deps/integration:** Golden for default-field filling.
- **Risks/study:** Detects default-bounds contract changes.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/cairo.node`
- **Purpose:** Cairo node parsing with embedded pixel PNG and Cairo script payload.
- **Key symbols/config:** `pixels: url(data:image/png...)`, `script: url(data:;base64,...)`, explicit bounds.
- **Deps/integration:** Depends on URL/data-decoding path in parser.
- **Risks/study:** Robustness against data-URL parsing and multiline escaped strings.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color-matrix.node`
- **Purpose:** Color matrix parsing from `matrix3d(...)` and transform shorthand `scale3d(...)`.
- **Key symbols/config:** `matrix`, optional `offset`.
- **Deps/integration:** Requires matrix function parser shared with transform logic.
- **Risks/study:** Conversion of shorthand functions to full 4x4 matrix.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color-matrix.ref.node`
- **Purpose:** Canonicalized color-matrix nodes with injected default child/bounds.
- **Key symbols/config:** Expanded matrix literals, default `child: color`, `bounds`.
- **Deps/integration:** Demonstrates auto-child injection for filter-like nodes.
- **Risks/study:** Bounds propagation and matrix formatting stability.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color.node`
- **Purpose:** Color node parsing across named colors, fractional RGB, and wide-gamut CSS color.
- **Key symbols/config:** `color: red`, `rgb(255,127.5,63.75)`, `color(rec2100-pq ... / 20%)`.
- **Deps/integration:** Uses CSS color parser + percent normalization.
- **Risks/study:** Rounding/space conversions and percentage interpretation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color.ref.node`
- **Purpose:** Canonical color outputs.
- **Key symbols/config:** Named color -> `rgb`, normalized percent to fractions.
- **Deps/integration:** Golden for color canonicalization.
- **Risks/study:** Precision policy changes may cause churn.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color2.node`
- **Purpose:** Tests custom CICP color-space declaration and use in `color()`.
- **Key symbols/config:** `@cicp "cs1" { primaries/transfer/matrix/range }`, `color("cs1" ...)`.
- **Deps/integration:** Integrates at-rule context into later node property parse.
- **Risks/study:** Name normalization/registration behavior.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color2.ref.node`
- **Purpose:** Canonicalized CICP registration and color usage.
- **Key symbols/config:** Renamed to `"cicp1"`, `range` omitted from output, normalized percentages.
- **Deps/integration:** Confirms parser-managed namespace for color spaces.
- **Risks/study:** Implicit renaming can break assumptions in downstream tools.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color3.errors`
- **Purpose:** Ensures empty/invalid `@cicp` block reports unknown value.
- **Key symbols/config:** `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.
- **Deps/integration:** Paired with empty ref.
- **Risks/study:** Validates mandatory-field checks in at-rule body.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color3.node`
- **Purpose:** Minimal invalid `@cicp` declaration.
- **Key symbols/config:** `@cicp "foo" {}`.
- **Deps/integration:** Should not register space.
- **Risks/study:** Ensures no partial/empty definitions leak into context.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color3.ref.node`
- **Purpose:** Expected empty output for invalid `@cicp`.
- **Key symbols/config:** none.
- **Deps/integration:** Confirms no AST from failed at-rule.
- **Risks/study:** Detects accidental tolerant behavior.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color4.errors`
- **Purpose:** Captures syntax failure for overlong `color(srgb ...)` argument list.
- **Key symbols/config:** Error at second node’s extra components.
- **Deps/integration:** First node accepted even out-of-range values.
- **Risks/study:** Distinguishes arity errors from value-range handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color4.node`
- **Purpose:** Tests srgb color arity/range behavior.
- **Key symbols/config:** `color(srgb 1 2 3)` and six-component invalid form.
- **Deps/integration:** Parser clamps/falls back on malformed second case.
- **Risks/study:** Value clamping semantics vs hard failures.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/color4.ref.node`
- **Purpose:** Canonical output for mixed valid/invalid color cases.
- **Key symbols/config:** First preserved, second becomes fallback `rgb(255,255,255)`.
- **Deps/integration:** Shows per-node recovery.
- **Risks/study:** Fallback choice may be renderer-dependent policy.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/component-transfer.node`
- **Purpose:** Exercises component-transfer per-channel function parsing.
- **Key symbols/config:** `none`, `levels`, `linear`, `gamma`, `discrete`, `table`.
- **Deps/integration:** Shared with filter/effect pipeline.
- **Risks/study:** Function signature validation and channel defaults.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/component-transfer.ref.node`
- **Purpose:** Canonical transfer nodes with default child insertion.
- **Key symbols/config:** Missing channels omitted, default child color present.
- **Deps/integration:** Confirms partial channel specs are legal.
- **Risks/study:** Channel-default behavior critical for consistent rendering.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/conic-gradient.node`
- **Purpose:** Basic conic gradient parsing.
- **Key symbols/config:** `center`, `rotation`, `stops` with hex colors.
- **Deps/integration:** Uses gradient stop parser and color normalization.
- **Risks/study:** Stop ordering and color shorthand expansion.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/conic-gradient.ref.node`
- **Purpose:** Canonical conic gradient serialization.
- **Key symbols/config:** Hex -> `rgb(...)`.
- **Deps/integration:** Golden for conic parser path.
- **Risks/study:** Numeric formatting drift.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash1.errors`
- **Purpose:** Regression test for malformed `opacity` syntax not crashing parser.
- **Key symbols/config:** Syntax error + warning spans.
- **Deps/integration:** Paired with fallback ref node.
- **Risks/study:** Recovery strategy under truncated input.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash1.node`
- **Purpose:** Intentionally broken property assignment (`child = ...`) and missing closure.
- **Key symbols/config:** `opacity { child = color {`.
- **Deps/integration:** Parser recovery path.
- **Risks/study:** Token synchronization after unexpected `=`.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash1.ref.node`
- **Purpose:** Recovered canonical opacity node.
- **Key symbols/config:** `child: color` defaulted.
- **Deps/integration:** Shows tolerant fallback despite broken input.
- **Risks/study:** Recovery may hide syntax issues if over-tolerant.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash2.errors`
- **Purpose:** Another truncated-input crash regression (`cross-fade`).
- **Key symbols/config:** syntax error + warnings for unfinished block.
- **Deps/integration:** Ensures robust parse termination.
- **Risks/study:** EOF handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash2.node`
- **Purpose:** Partial `cross-fade` with truncated child property.
- **Key symbols/config:** `from: color { co`.
- **Deps/integration:** Error-recovery test.
- **Risks/study:** Backtracking correctness around nested blocks.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash2.ref.node`
- **Purpose:** Recovered default cross-fade node.
- **Key symbols/config:** canonical `start`/`end` default colors.
- **Deps/integration:** Confirms fallback replacement.
- **Risks/study:** Ensures deterministic output despite truncation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash3.node`
- **Purpose:** Complex nested cross-fade case for prior crash/perf regressions.
- **Key symbols/config:** Deep container nesting, multiple colors, `progress`.
- **Deps/integration:** Exercises recursive descent + nested node lists.
- **Risks/study:** Stack/recursion robustness and property ordering.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash3.ref.node`
- **Purpose:** Canonical output of deep cross-fade graph.
- **Key symbols/config:** Normalized color values and property order.
- **Deps/integration:** Golden for nested serialization stability.
- **Risks/study:** Output ordering regressions likely here first.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash4.errors`
- **Purpose:** Missing semicolon warning regression.
- **Key symbols/config:** warning at end of `blur` block.
- **Deps/integration:** Parser should still build node.
- **Risks/study:** Error tolerance around optional separators.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash4.node`
- **Purpose:** `blur` with valid content but missing trailing semicolon before `}`.
- **Key symbols/config:** `blur: 40` no semicolon.
- **Deps/integration:** Syntax recovery without dropping fields.
- **Risks/study:** Statement terminator handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/crash4.ref.node`
- **Purpose:** Canonical recovered blur node.
- **Key symbols/config:** Includes default child color on missing color field.
- **Deps/integration:** Confirms non-fatal warning path.
- **Risks/study:** Serializer should emit normalized punctuation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/debug-fail.errors`
- **Purpose:** Duplicate-property warning checks for `debug` node.
- **Key symbols/config:** Warnings on repeated `message` and `child`.
- **Deps/integration:** Tests last-write-wins behavior.
- **Risks/study:** Duplicate handling policy consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/debug-fail.node`
- **Purpose:** Intentionally repeats `message` and `child`.
- **Key symbols/config:** Two message strings, two child containers.
- **Deps/integration:** Parser conflict resolution.
- **Risks/study:** Ensures deterministic overwrite order.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/debug-fail.ref.node`
- **Purpose:** Canonical output preserving only final duplicates.
- **Key symbols/config:** Last `message` and last `child`.
- **Deps/integration:** Golden for duplicate conflict semantics.
- **Risks/study:** Behavior change here impacts many property parsers.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/debug.node`
- **Purpose:** Positive minimal debug-node case.
- **Key symbols/config:** `message`, explicit `child`.
- **Deps/integration:** Baseline debug parser functionality.
- **Risks/study:** Straightforward control case for debug-fail.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-arithmetic.node`
- **Purpose:** Empty arithmetic node defaults test.
- **Key symbols/config:** no explicit fields.
- **Deps/integration:** Should auto-populate coefficients and two child nodes.
- **Risks/study:** Default-graph construction correctness.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-arithmetic.ref.node`
- **Purpose:** Canonical arithmetic defaults.
- **Key symbols/config:** `k: 0 0 0 0`, default `first` and `second` colors.
- **Deps/integration:** Verifies full fallback payload.
- **Risks/study:** Important for backward-compatible defaults.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-blend.node`
- **Purpose:** Empty blend defaults.
- **Key symbols/config:** none.
- **Deps/integration:** Expects default bottom/top injected.
- **Risks/study:** Required-child generation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-blend.ref.node`
- **Purpose:** Canonical default blend.
- **Key symbols/config:** default green/pink color nodes.
- **Deps/integration:** Golden for blend defaults.
- **Risks/study:** Shared default palette coupling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-blur.node`
- **Purpose:** Empty blur defaults.
- **Key symbols/config:** none.
- **Deps/integration:** Inject default child.
- **Risks/study:** Filter nodes often share this pattern.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-blur.ref.node`
- **Purpose:** Canonical blur with default child.
- **Key symbols/config:** child color only.
- **Deps/integration:** Baseline fallback.
- **Risks/study:** Ensures blur value default is implicit/absent.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-border.node`
- **Purpose:** Empty border defaults.
- **Key symbols/config:** none.
- **Deps/integration:** Should synthesize default outline.
- **Risks/study:** Geometric default consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-border.ref.node`
- **Purpose:** Canonical border fallback.
- **Key symbols/config:** `outline: 0 0 50 50`.
- **Deps/integration:** Golden default geometry.
- **Risks/study:** impacts many snapshot tests.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-cairo.node`
- **Purpose:** Empty cairo defaults.
- **Key symbols/config:** none.
- **Deps/integration:** parser emits bounds-only cairo node.
- **Risks/study:** minimal cairo initialization behavior.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-cairo.ref.node`
- **Purpose:** Canonical cairo fallback.
- **Key symbols/config:** default bounds.
- **Deps/integration:** baseline for cairo parser.
- **Risks/study:** default size coupling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-clip.node`
- **Purpose:** Empty clip defaults.
- **Key symbols/config:** none.
- **Deps/integration:** expects default clip rect + child.
- **Risks/study:** clipping defaults in absence of explicit geometry.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-clip.ref.node`
- **Purpose:** Canonical clip fallback.
- **Key symbols/config:** `clip: 0 0 50 50`, default child color.
- **Deps/integration:** verifies two-field defaulting.
- **Risks/study:** cross-node default child consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-color-matrix.node`
- **Purpose:** Empty color-matrix defaults.
- **Key symbols/config:** none.
- **Deps/integration:** expects default child + bounds.
- **Risks/study:** filter default identity matrix is implicit.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-color-matrix.ref.node`
- **Purpose:** Canonical default color-matrix node.
- **Key symbols/config:** child + bounds only.
- **Deps/integration:** no explicit matrix serialized.
- **Risks/study:** implicit identity handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-color.node`
- **Purpose:** Empty color node defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default bounds and default magenta-ish color.
- **Risks/study:** base “sentinel color” contract.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-color.ref.node`
- **Purpose:** Canonical default color.
- **Key symbols/config:** `bounds: 0 0 50 50`, `color: rgb(255,0,204)`.
- **Deps/integration:** reused as fallback child in many refs.
- **Risks/study:** any change ripples across suite.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-component-transfer.node`
- **Purpose:** Empty component-transfer defaults.
- **Key symbols/config:** none.
- **Deps/integration:** should inject child only.
- **Risks/study:** no channel funcs by default.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-component-transfer.ref.node`
- **Purpose:** Canonical transfer fallback.
- **Key symbols/config:** default child color.
- **Deps/integration:** baseline for effect defaults.
- **Risks/study:** downstream assumes identity transfer.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-container.node`
- **Purpose:** Empty container behavior.
- **Key symbols/config:** none.
- **Deps/integration:** container with no children serializes empty output.
- **Risks/study:** distinguishes “empty node” vs “no node emitted”.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-container.ref.node`
- **Purpose:** Expected no serialized node content.
- **Key symbols/config:** blank.
- **Deps/integration:** confirms pruning/empty serialization.
- **Risks/study:** impacts graph root handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-cross-fade.node`
- **Purpose:** Empty cross-fade defaults.
- **Key symbols/config:** none.
- **Deps/integration:** inject default start/end children.
- **Risks/study:** required dual inputs fallback.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-cross-fade.ref.node`
- **Purpose:** Canonical default cross-fade.
- **Key symbols/config:** default green/pink endpoints.
- **Deps/integration:** baseline for cross-fade defaults.
- **Risks/study:** endpoint ordering consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-debug.node`
- **Purpose:** Empty debug node defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default child injected.
- **Risks/study:** optional message omitted.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-debug.ref.node`
- **Purpose:** Canonical debug fallback.
- **Key symbols/config:** child only.
- **Deps/integration:** confirms debug node can exist without message.
- **Risks/study:** semantic usefulness of message-less debug.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-displacement.node`
- **Purpose:** Empty displacement-map defaults.
- **Key symbols/config:** none.
- **Deps/integration:** expects many defaults (child, map, max/scale/channels).
- **Risks/study:** complex default set is regression-prone.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-displacement.ref.node`
- **Purpose:** Canonical default displacement configuration.
- **Key symbols/config:** `max:5`, `scale:10`, `offset:0.5`, `channels:red green`, two default children.
- **Deps/integration:** validates multi-field fallback population.
- **Risks/study:** renderer behavior sensitive to these defaults.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-fill.node`
- **Purpose:** Fill-node roundtrip stability with explicit child/path/rule.
- **Key symbols/config:** path string with line continuations, `fill-rule: winding`.
- **Deps/integration:** effectively non-empty despite filename; checks exact preservation.
- **Risks/study:** path-string formatting and float precision.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-fill.ref.node`
- **Purpose:** Expected near-identical canonical output for fill.
- **Key symbols/config:** same path and child.
- **Deps/integration:** confirms parser/serializer idempotence.
- **Risks/study:** escaping/newline handling in path literals.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-inset-shadow.node`
- **Purpose:** Empty inset-shadow defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default outline expected.
- **Risks/study:** shadow geometry default consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-inset-shadow.ref.node`
- **Purpose:** Canonical inset-shadow fallback.
- **Key symbols/config:** `outline: 0 0 50 50`.
- **Deps/integration:** baseline for inset-shadow parser.
- **Risks/study:** spread/blur defaults implicit.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-linear-gradient.node`
- **Purpose:** Empty linear-gradient defaults.
- **Key symbols/config:** none.
- **Deps/integration:** parser synthesizes bounds, axis, and two stops.
- **Risks/study:** default stop colors reused broadly.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-linear-gradient.ref.node`
- **Purpose:** Canonical gradient defaults.
- **Key symbols/config:** vertical start/end and two canonical stops.
- **Deps/integration:** checks default repeat/interpolation omission.
- **Risks/study:** subtle default changes cause mass diff.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-mask.node`
- **Purpose:** Empty mask defaults.
- **Key symbols/config:** none.
- **Deps/integration:** should provide default `source` and `mask` children.
- **Risks/study:** source/mask role ordering.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-mask.ref.node`
- **Purpose:** Canonical default mask graph.
- **Key symbols/config:** source=pink, mask=green defaults.
- **Deps/integration:** verifies role-specific defaults.
- **Risks/study:** color swap would be semantically significant.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-opacity.node`
- **Purpose:** Empty opacity defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default child insertion.
- **Risks/study:** default opacity value implicit (likely 1).

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-opacity.ref.node`
- **Purpose:** Canonical opacity fallback.
- **Key symbols/config:** only child serialized.
- **Deps/integration:** confirms implicit opacity omission.
- **Risks/study:** serializer policy for default scalar fields.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-outset-shadow.node`
- **Purpose:** Empty outset-shadow defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default outline expected.
- **Risks/study:** shared with inset-shadow baseline.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-outset-shadow.ref.node`
- **Purpose:** Canonical outset-shadow fallback.
- **Key symbols/config:** `outline: 0 0 50 50`.
- **Deps/integration:** shadow default contract.
- **Risks/study:** consistency across shadow node types.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-repeat.node`
- **Purpose:** Empty repeat-node defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default child injection.
- **Risks/study:** repeat geometry defaults not serialized.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-repeat.ref.node`
- **Purpose:** Canonical repeat fallback.
- **Key symbols/config:** child only.
- **Deps/integration:** validates minimal repeat node state.
- **Risks/study:** silent defaults may mask missing inputs.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-rounded-clip.node`
- **Purpose:** Empty rounded-clip defaults.
- **Key symbols/config:** none.
- **Deps/integration:** should emit default clip + child.
- **Risks/study:** rounded-rect default radius behavior.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-rounded-clip.ref.node`
- **Purpose:** Canonical rounded-clip fallback.
- **Key symbols/config:** `clip: 0 0 50 50`, default child.
- **Deps/integration:** baseline for rounded clipping.
- **Risks/study:** radius omitted implies square corners.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-shadow.node`
- **Purpose:** Empty `shadow` effect defaults.
- **Key symbols/config:** none.
- **Deps/integration:** inject default shadow list and child.
- **Risks/study:** default offset/color semantics.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-shadow.ref.node`
- **Purpose:** Canonical default shadow node.
- **Key symbols/config:** `shadows: rgb(0,0,0) 1 1`.
- **Deps/integration:** checks list default generation.
- **Risks/study:** default blur omission policy.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-stroke.node`
- **Purpose:** Stroke roundtrip with explicit path and style.
- **Key symbols/config:** child, path, line-width/cap/join.
- **Deps/integration:** like fill empty-case anomaly; idempotence check.
- **Risks/study:** path serialization and float stability.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-stroke.ref.node`
- **Purpose:** Canonical stroke output (same as input).
- **Key symbols/config:** identical style/path fields.
- **Deps/integration:** validates no lossy transformation.
- **Risks/study:** line join/cap defaults should remain explicit.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-subsurface.node`
- **Purpose:** Empty subsurface defaults.
- **Key symbols/config:** none.
- **Deps/integration:** default child expected.
- **Risks/study:** subsurface region defaults implicit.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-subsurface.ref.node`
- **Purpose:** Canonical subsurface fallback.
- **Key symbols/config:** child only.
- **Deps/integration:** baseline for subsurface node parse.
- **Risks/study:** hidden defaults could differ by backend.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-text.node`
- **Purpose:** Empty text-node defaults.
- **Key symbols/config:** none.
- **Deps/integration:** parser emits default font and glyph string.
- **Risks/study:** depends on stable default font descriptor.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-text.ref.node`
- **Purpose:** Canonical text fallback.
- **Key symbols/config:** `font: "Cantarell 15px"`, `glyphs: "Hello"`.
- **Deps/integration:** ties tests to font availability assumptions.
- **Risks/study:** host font differences can destabilize text tests.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-texture-scale.node`
- **Purpose:** Empty texture-scale defaults.
- **Key symbols/config:** none.
- **Deps/integration:** injects bounds and embedded memory texture.
- **Risks/study:** baked binary payload used as deterministic texture fixture.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-texture-scale.ref.node`
- **Purpose:** Canonical texture-scale fallback with memory texture block.
- **Key symbols/config:** `BGRA8p`, size 10x10, gzip data URL.
- **Deps/integration:** shared fixture across texture tests.
- **Risks/study:** parser must support compressed data URL fixture exactly.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-texture.node`
- **Purpose:** Empty texture defaults.
- **Key symbols/config:** none.
- **Deps/integration:** same memory texture fallback as texture-scale.
- **Risks/study:** texture source default consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-texture.ref.node`
- **Purpose:** Canonical texture fallback.
- **Key symbols/config:** bounds + embedded memory texture.
- **Deps/integration:** baseline fixture for texture parser.
- **Risks/study:** binary fixture change impacts many refs.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-transform.node`
- **Purpose:** Empty transform defaults.
- **Key symbols/config:** none.
- **Deps/integration:** inject default child, implicit identity transform.
- **Risks/study:** transform omission semantics.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/empty-transform.ref.node`
- **Purpose:** Canonical transform fallback.
- **Key symbols/config:** child only.
- **Deps/integration:** verifies identity not serialized.
- **Risks/study:** serializer default elision policy.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/fill.node`
- **Purpose:** Positive fill path parse with compact SVG commands.
- **Key symbols/config:** path string `M/L/C/Z`, `fill-rule`.
- **Deps/integration:** depends on path parser normalization.
- **Risks/study:** command tokenization and comma/space normalization.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/fill.ref.node`
- **Purpose:** Canonical fill with normalized path formatting and default child.
- **Key symbols/config:** multiline escaped path with spaced commands.
- **Deps/integration:** golden for path canonicalizer.
- **Risks/study:** formatting diffs can be noisy but semantically equivalent.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/fill2.node`
- **Purpose:** Alternate path command coverage (`O` arc-like command in grammar).
- **Key symbols/config:** path includes `O 10 0 20 20 5`, `fill-rule: even-odd`.
- **Deps/integration:** validates non-basic command handling.
- **Risks/study:** parser support for uncommon path opcodes.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/fill2.ref.node`
- **Purpose:** Canonical output for alternate fill path.
- **Key symbols/config:** normalized punctuation in `O` command args.
- **Deps/integration:** confirms preservation of uncommon path semantics.
- **Risks/study:** grammar drift may invalidate this command.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/glshader.errors`
- **Purpose:** Expected error for invalid shader arg token (`true` for bool? or unsupported literal form).
- **Key symbols/config:** syntax error at args list segment.
- **Deps/integration:** parser still emits node with fallback arg values.
- **Risks/study:** strict typing in `args` list.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/glshader.node`
- **Purpose:** GL shader node parse with uniform declarations and typed args.
- **Key symbols/config:** `sourcecode` uniform list; args for vec3/vec4/vec2/int/uint/bool/float.
- **Deps/integration:** couples shader parser with argument marshalling.
- **Risks/study:** bool/float parse fallback behavior important for runtime safety.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/glshader.ref.node`
- **Purpose:** Canonical shader output with invalid trailing args replaced by defaults.
- **Key symbols/config:** last bool/float become `0, 0`.
- **Deps/integration:** demonstrates partial argument recovery.
- **Risks/study:** silent coercion can hide shader setup bugs.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/gradient-fail.errors`
- **Purpose:** Duplicate-property warning for gradient `stops`.
- **Key symbols/config:** warning at repeated `stops`.
- **Deps/integration:** last assignment should survive.
- **Risks/study:** duplicate handling for list-valued properties.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/gradient-fail.node`
- **Purpose:** Repeating linear gradient with duplicate `stops`.
- **Key symbols/config:** two identical `stops` entries.
- **Deps/integration:** should parse as repeating linear-gradient.
- **Risks/study:** overwrite semantics and warning emission.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/gradient-fail.ref.node`
- **Purpose:** Canonical gradient output retaining one `stops` and `repeat: repeat`.
- **Key symbols/config:** node serialized as `linear-gradient` + repeat mode.
- **Deps/integration:** confirms syntactic sugar lowering.
- **Risks/study:** alias mapping (`repeating-*`) must remain stable.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/gradients.node`
- **Purpose:** Broad gradient feature matrix (linear/radial/conic, repeats, interpolation spaces, hue modes, CICP usage).
- **Key symbols/config:** `@cicp`, `interpolation`, `hue-interpolation`, `repeat` modes, midpoint stops.
- **Deps/integration:** touches color-space registry + gradient geometry conversion.
- **Risks/study:** high-value regression corpus for gradient normalization logic.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/gradients.ref.node`
- **Purpose:** Canonicalized multi-gradient outputs.
- **Key symbols/config:** radial converted to `start/end/aspect-ratio`, omitted defaults, normalized colors.
- **Deps/integration:** golden for all gradient lowering paths.
- **Risks/study:** most sensitive to parser/serializer rule tweaks.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/huge-angle.node`
- **Purpose:** Stress test for extreme rotation angle input.
- **Key symbols/config:** `rotate(36869897880)`.
- **Deps/integration:** transform parser normalization/clamping path.
- **Risks/study:** overflow/NaN guardrails.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/huge-angle.ref.node`
- **Purpose:** Canonical output drops unusable transform and keeps default child.
- **Key symbols/config:** no transform field serialized.
- **Deps/integration:** confirms invalid/degenerate transform fallback.
- **Risks/study:** huge numeric handling differs by platform math libs.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/mask-modes.node`
- **Purpose:** Tests all supported mask blend modes.
- **Key symbols/config:** `alpha`, `inverted-alpha`, `luminance`, `inverted-luminance`.
- **Deps/integration:** validates enum parsing and default-mode elision.
- **Risks/study:** semantic mode mapping must stay consistent.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/mask-modes.ref.node`
- **Purpose:** Canonical mask outputs with default mode omitted for `alpha`.
- **Key symbols/config:** first node has no `mode`; others keep explicit modes.
- **Deps/integration:** confirms default-value elision.
- **Risks/study:** if default changes, first case breaks.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/no-unnecessary-names.node`
- **Purpose:** Node naming/reference behavior without redundant name emissions.
- **Key symbols/config:** named container `"node1"` and separate string reference.
- **Deps/integration:** interacts with symbol table for node references.
- **Risks/study:** reference resolution and name dedup semantics.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/node-names-everywhere.errors`
- **Purpose:** Negative tests for invalid standalone name placements and duplicate naming conflicts.
- **Key symbols/config:** unknown-value and failed-reference errors.
- **Deps/integration:** validates strict contexts where `"name";` is allowed.
- **Risks/study:** symbol lifecycle and scope rules.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/node-names-everywhere.node`
- **Purpose:** Stress file with many illegal `"foo";` references and repeated name use.
- **Key symbols/config:** named containers and standalone name statements at multiple levels.
- **Deps/integration:** parser should salvage valid subset.
- **Risks/study:** nested scope + duplicate identifier handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/node-names-everywhere.ref.node`
- **Purpose:** Canonical recovered graph after rejecting invalid name statements.
- **Key symbols/config:** auto-renamed `"node1"` retained and referenced.
- **Deps/integration:** demonstrates canonical naming normalization.
- **Risks/study:** automatic renaming can obscure original intent.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/node-names.node`
- **Purpose:** Positive named-node reference test.
- **Key symbols/config:** define `color "node1"` then `transform.child: "node1"`.
- **Deps/integration:** symbol resolution between node definitions and references.
- **Risks/study:** ordering/declaration visibility assumptions.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/radial-gradient-start-end.errors`
- **Purpose:** Diagnostics for invalid radial radius parameters (`hradius:0`, `vradius:0`).
- **Key symbols/config:** syntax errors on zero radii sections.
- **Deps/integration:** start/end fractional cases still accepted.
- **Risks/study:** geometric validity checks.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/radial-gradient-start-end.node`
- **Purpose:** Edge cases for radial `start`/`end` fractions and radius degeneracy.
- **Key symbols/config:** `start>end`, `start==end`, zero radii.
- **Deps/integration:** tests conversion from normalized fractions to absolute radii.
- **Risks/study:** handling of degenerate circles/ellipses.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/radial-gradient-start-end.ref.node`
- **Purpose:** Canonical radial outputs for edge cases.
- **Key symbols/config:** computed centers/radii; fallback to defaults on invalid radii.
- **Deps/integration:** golden for radial geometry math.
- **Risks/study:** floating-point conversion stability.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/radial-gradient.node`
- **Purpose:** Standard radial gradient parse.
- **Key symbols/config:** center, h/v radius, fractional start/end, hex stops.
- **Deps/integration:** tests ellipse-to-canonical conversion.
- **Risks/study:** aspect-ratio calculation correctness.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/radial-gradient.ref.node`
- **Purpose:** Canonical radial serialization.
- **Key symbols/config:** `start/end` triplets + `aspect-ratio`.
- **Deps/integration:** validates geometry lowering.
- **Risks/study:** derived radius precision.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/repeating-linear-gradient.node`
- **Purpose:** Repeating linear-gradient shorthand parse.
- **Key symbols/config:** start/end points and stop list.
- **Deps/integration:** lowered to `linear-gradient` with `repeat: repeat`.
- **Risks/study:** alias transformation correctness.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/repeating-linear-gradient.ref.node`
- **Purpose:** Canonical lowered repeating linear gradient.
- **Key symbols/config:** `repeat: repeat`.
- **Deps/integration:** confirms repeat flag serialization.
- **Risks/study:** color normalization consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/repeating-radial-gradient.node`
- **Purpose:** Repeating radial gradient parse.
- **Key symbols/config:** center/h/v radius, fractional start/end, two stops.
- **Deps/integration:** lowered radial form with repeat flag.
- **Risks/study:** combined geometry + repeating semantics.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/repeating-radial-gradient.ref.node`
- **Purpose:** Canonical repeating radial output.
- **Key symbols/config:** computed start/end radii, `aspect-ratio`, `repeat: repeat`.
- **Deps/integration:** golden for repeating radial lowering.
- **Risks/study:** geometry math regression detector.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/rounded-rect.node`
- **Purpose:** Exhaustive rounded-rectangle shorthand expansion test set.
- **Key symbols/config:** many `outline: rect / rx... / ry...` arity permutations.
- **Deps/integration:** exercises border-radius parser normalization.
- **Risks/study:** shorthand expansion logic is complex and error-prone.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/rounded-rect.ref.node`
- **Purpose:** Canonical normalized rounded-rect forms for each input case.
- **Key symbols/config:** expanded 4-corner radii and optional second-radius list.
- **Deps/integration:** key golden file for radius canonicalizer.
- **Risks/study:** formatting looks repetitive; easy to break one branch.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/shadow-fail.errors`
- **Purpose:** Rich negative coverage for malformed shadow lists and duplicates.
- **Key symbols/config:** syntax + unknown-value + warning diagnostics.
- **Deps/integration:** parser should recover to sane fallback shadows.
- **Risks/study:** token recovery in comma-separated lists.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/shadow-fail.node`
- **Purpose:** Invalid shadow declarations (`22`, malformed `hi:`).
- **Key symbols/config:** duplicate `shadows`, malformed second block.
- **Deps/integration:** checks fallback and duplicate overwrite behavior.
- **Risks/study:** permissive parsing may hide authoring errors.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/shadow-fail.ref.node`
- **Purpose:** Canonical recovered shadow nodes.
- **Key symbols/config:** first node uses interpreted `22 0` fallback; second uses default shadow.
- **Deps/integration:** documents practical recovery outcomes.
- **Risks/study:** fallback heuristics can be surprising.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/shadow.node`
- **Purpose:** Valid multi-shadow parsing with color spaces and offsets/blur.
- **Key symbols/config:** comma-separated shadow list with named and `srgb-linear` colors.
- **Deps/integration:** ensures list parsing + child retention.
- **Risks/study:** list order preservation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/shadow.ref.node`
- **Purpose:** Canonical shadow serialization.
- **Key symbols/config:** named colors normalized to `rgb`.
- **Deps/integration:** golden for positive shadow path.
- **Risks/study:** precision and sign handling in offsets.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/srgb-high-accuracy.node`
- **Purpose:** Precision-sensitive color parse case near `1.0`.
- **Key symbols/config:** `color(srgb 0.999 0 0)`.
- **Deps/integration:** tests high-accuracy conversion path.
- **Risks/study:** rounding should not clamp to 1 unexpectedly.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/string-error.errors`
- **Purpose:** Type-check error for non-string debug message.
- **Key symbols/config:** syntax error at `message: 5`.
- **Deps/integration:** parser should drop invalid message and keep fallback child.
- **Risks/study:** scalar type validation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/string-error.node`
- **Purpose:** Invalid debug message type input.
- **Key symbols/config:** numeric message.
- **Deps/integration:** negative case for property type enforcement.
- **Risks/study:** ensures strict string requirement.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/string-error.ref.node`
- **Purpose:** Canonical fallback debug node.
- **Key symbols/config:** child only, no message.
- **Deps/integration:** confirms invalid field is discarded.
- **Risks/study:** partial node recovery.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/stroke.node`
- **Purpose:** Basic stroke parsing with path normalization and round cap.
- **Key symbols/config:** `line-width`, `line-cap`.
- **Deps/integration:** path parser + stroke style defaults.
- **Risks/study:** default join insertion behavior.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/stroke.ref.node`
- **Purpose:** Canonical stroke output.
- **Key symbols/config:** normalized path formatting, added `line-join: miter`.
- **Deps/integration:** golden for default join and path canonicalization.
- **Risks/study:** style default changes will diff.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/stroke2.node`
- **Purpose:** Extended stroke style coverage.
- **Key symbols/config:** join/miter-limit, dash array, dash-offset.
- **Deps/integration:** tests full stroke-style parser.
- **Risks/study:** dash parsing and float precision.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/stroke2.ref.node`
- **Purpose:** Canonical extended stroke serialization.
- **Key symbols/config:** normalized path plus all explicit style fields.
- **Deps/integration:** baseline for non-default stroke options.
- **Risks/study:** ensures no style loss during roundtrip.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/testswitch.node`
- **Purpose:** Large real-world scene graph fixture (widget switch states).
- **Key symbols/config:** deep nesting of `container/transform/clip/border/shadow/text/gradient` with many literals.
- **Deps/integration:** integration stress test for full parser + serializer.
- **Risks/study:** high churn file; good for end-to-end regressions and performance.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/testswitch.ref.node`
- **Purpose:** Canonical serialization of the large switch scene graph.
- **Key symbols/config:** normalized property ordering and explicit transform placement.
- **Deps/integration:** golden for broad parser determinism.
- **Risks/study:** tiny serializer changes produce huge diffs; use targeted assertions when possible.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-color.node`
- **Purpose:** Text node color parsing with alpha and linear color spaces.
- **Key symbols/config:** `rgba(...,0.533333)`, `color(srgb-linear ... / 0.5)`, glyph run with `color` flag.
- **Deps/integration:** text parser + color parser + glyph token parser.
- **Risks/study:** preserve alpha precision and glyph token stream.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-color.ref.node`
- **Purpose:** Canonical text-color output (no normalization changes needed).
- **Key symbols/config:** identical values retained.
- **Deps/integration:** roundtrip stability for text color fields.
- **Risks/study:** confirms parser is non-lossy in valid path.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-fail.errors`
- **Purpose:** Diagnostics for duplicate text properties and invalid trailing tokens.
- **Key symbols/config:** warnings for duplicate `font/glyphs`, final unknown value error.
- **Deps/integration:** expected to fail whole text node and fallback.
- **Risks/study:** strictness around empty font strings and duplicate critical fields.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-fail.node`
- **Purpose:** Invalid text node (empty fonts, duplicates).
- **Key symbols/config:** repeated `font: ""`, repeated `glyphs`.
- **Deps/integration:** negative robustness case.
- **Risks/study:** text node may be dropped entirely on structural invalidity.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-fail.ref.node`
- **Purpose:** Fallback to default color node when text parse fails.
- **Key symbols/config:** standalone default color.
- **Deps/integration:** indicates catastrophic node fallback strategy.
- **Risks/study:** surprising fallback type conversion (text -> color).

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-blob.node`
- **Purpose:** Embedded font blob loading and reuse test.
- **Key symbols/config:** `font: "... 10px" url(data:font/ttf;base64,...)` then same family at `15px`.
- **Deps/integration:** font loader/cache path in parser/runtime.
- **Risks/study:** base64 blob integrity and font-family matching.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-blob.ref.node`
- **Purpose:** Canonical output matching font blob input.
- **Key symbols/config:** blob retained; second node resolves family by name.
- **Deps/integration:** roundtrip for inline-font declarations.
- **Risks/study:** potential platform differences if loader behavior changes.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-errors.errors`
- **Purpose:** Negative coverage for font resolution and malformed URL/font data.
- **Key symbols/config:** unknown-value, syntax, and IO-quark errors at multiple cases.
- **Deps/integration:** tests parser’s error reporting from URL + font backend.
- **Risks/study:** backend error text (`g-io-error-quark`) can vary by platform.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-errors.node`
- **Purpose:** Mixed valid/invalid font declarations (missing font, bad URL, bad data URI, file URL).
- **Key symbols/config:** many `font: "Demon Cat 15px" ...` variants.
- **Deps/integration:** integrates parser with font lookup and data loading.
- **Risks/study:** fallback behavior is central; avoid assuming custom fonts exist.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-errors.ref.node`
- **Purpose:** Canonical recovered text nodes with fallback to `"Cantarell 15px"` where needed.
- **Key symbols/config:** invalid custom font cases normalize to Cantarell.
- **Deps/integration:** documents font fallback strategy.
- **Risks/study:** default font dependency may differ in non-test environments.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-options-error.errors`
- **Purpose:** Invalid text rendering options diagnostics.
- **Key symbols/config:** unknown values for `hint-style` and `antialias`.
- **Deps/integration:** parser should ignore bad options, keep rest.
- **Risks/study:** enum strictness for rendering options.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-options-error.node`
- **Purpose:** Text options negative cases.
- **Key symbols/config:** `hint-style: garbage`, `antialias: trash/subpixel`.
- **Deps/integration:** verifies unsupported options are dropped.
- **Risks/study:** platform-dependent allowed option set.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-options-error.ref.node`
- **Purpose:** Canonical output with invalid options removed.
- **Key symbols/config:** only core text fields retained.
- **Deps/integration:** confirms graceful degradation.
- **Risks/study:** option retention behavior may change with feature support.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-options-errors.ref.node`
- **Purpose:** Sentinel file showing missing source test input path.
- **Key symbols/config:** contains an error message string, not node data.
- **Deps/integration:** likely accidental artifact or expected-missing test.
- **Risks/study:** can break tooling that assumes `.ref.node` is always parseable node syntax.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-options.node`
- **Purpose:** Positive text hinting/antialias options coverage.
- **Key symbols/config:** `hint-style: none/slight/full`, `antialias: none/gray`.
- **Deps/integration:** tests optional text rasterization config parsing.
- **Risks/study:** some options may be normalized away if defaults.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-font-options.ref.node`
- **Purpose:** Canonical text options output.
- **Key symbols/config:** first and third retain hint-style; second drops explicit options.
- **Deps/integration:** indicates `slight` + `gray` treated as defaults.
- **Risks/study:** default-option elision may be surprising.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-no-color.node`
- **Purpose:** Text glyph parsing without explicit glyph color token.
- **Key symbols/config:** glyph list numeric positions only.
- **Deps/integration:** parser should preserve glyph tuple form.
- **Risks/study:** optional glyph color flag handling.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text-no-color.ref.node`
- **Purpose:** Canonical unchanged output for no-color glyph list.
- **Key symbols/config:** identical glyph run.
- **Deps/integration:** validates no unnecessary normalization.
- **Risks/study:** parser should not infer extra glyph metadata.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text.node`
- **Purpose:** Core text parsing with mixed string + glyph-id entries.
- **Key symbols/config:** `glyphs: "N", 430, 406, ... same-cluster`.
- **Deps/integration:** glyph shaping/combining logic in serializer.
- **Risks/study:** conversion from glyph IDs to text chunks.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/text.ref.node`
- **Purpose:** Canonical text output with merged glyph string.
- **Key symbols/config:** `"Ntp"` replaces initial sequence.
- **Deps/integration:** confirms canonical glyph compression behavior.
- **Risks/study:** relies on font/glyph mapping assumptions.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-fail.errors`
- **Purpose:** Invalid texture property type diagnostic.
- **Key symbols/config:** syntax error at `texture: 22`.
- **Deps/integration:** parser falls back to default memory texture.
- **Risks/study:** strict node-type validation.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-fail.node`
- **Purpose:** Negative texture source test.
- **Key symbols/config:** numeric texture value.
- **Deps/integration:** checks fallback insertion.
- **Risks/study:** ensures invalid source doesn’t crash loader path.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-fail.ref.node`
- **Purpose:** Canonical texture fallback output.
- **Key symbols/config:** default memory texture fixture.
- **Deps/integration:** shared fallback with empty-texture tests.
- **Risks/study:** fixture integrity.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-names.node`
- **Purpose:** Empty/placeholder file likely for name-resolution edge case.
- **Key symbols/config:** no content.
- **Deps/integration:** may validate that empty input parses to empty output.
- **Risks/study:** ambiguous intent; verify corresponding expected file exists elsewhere.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-scale-filters.node`
- **Purpose:** Texture-scale filter enum coverage.
- **Key symbols/config:** filter modes none/default, `linear`, `nearest`, `trilinear`.
- **Deps/integration:** parser + filter capability normalization.
- **Risks/study:** unsupported mode fallback semantics.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-scale-filters.ref.node`
- **Purpose:** Canonical filter results.
- **Key symbols/config:** `linear` omitted (treated default), `nearest`/`trilinear` retained.
- **Deps/integration:** confirms default-value elision and enum mapping.
- **Risks/study:** if defaults change, first two cases diverge.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-scale-unknown-filter.errors`
- **Purpose:** Invalid texture-scale filter diagnostic.
- **Key symbols/config:** syntax error on unknown token.
- **Deps/integration:** should drop filter and use default texture-scale node.
- **Risks/study:** enum validation strictness.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-scale-unknown-filter.node`
- **Purpose:** Negative filter-value input.
- **Key symbols/config:** `filter: guess-i-dont-exist`.
- **Deps/integration:** fallback behavior test.
- **Risks/study:** typo tolerance should not silently map to wrong filter.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/texture-scale-unknown-filter.ref.node`
- **Purpose:** Canonical fallback texture-scale node.
- **Key symbols/config:** default memory texture, no filter field.
- **Deps/integration:** demonstrates invalid filter discard.
- **Risks/study:** ensures no stale invalid token persists.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/transform-fail.errors`
- **Purpose:** Invalid transform value diagnostics.
- **Key symbols/config:** syntax error at numeric literal.
- **Deps/integration:** parser keeps node with default child only.
- **Risks/study:** transform parser should reject non-function grammar.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/transform-fail.node`
- **Purpose:** Negative transform input.
- **Key symbols/config:** `transform: 22`.
- **Deps/integration:** tests property rejection path.
- **Risks/study:** no partial transform should leak.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/transform-fail.ref.node`
- **Purpose:** Canonical recovered transform node.
- **Key symbols/config:** child only, no transform.
- **Deps/integration:** fallback baseline.
- **Risks/study:** invalid transform handling consistency.

### `sources/desktop/gtk/testsuite/gsk/nodeparser/widgetfactory.node`
- **Purpose:** Very large real-world widget-factory scenegraph fixture covering broad node vocabulary.
- **Key symbols/config:** extensive use of `container`, `transform`, `rounded-clip`, `border`, `shadow`, `gradient`, `color-matrix`, `texture`, `text`, embedded data URLs.
- **Deps/integration:** end-to-end integration test for parser scalability, canonicalization determinism, and many feature interactions.
- **Risks/study:** huge golden footprint; hard to debug diffs, sensitive to any serializer ordering/default tweak.

---

If you want, next pass I can condense these into a **taxonomy summary** (defaults, error-recovery, gradients, text/font, large integration fixtures) so this set is easier to study.

