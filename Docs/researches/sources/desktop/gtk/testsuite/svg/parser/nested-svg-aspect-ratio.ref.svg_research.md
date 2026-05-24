# Research: sources/desktop/gtk/testsuite/svg/parser/nested-svg-aspect-ratio.ref.svg

Source group: `group-010792-056ff9780b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/parser/all-animations.ref.svg`
- Purpose/role: canonical serialized output for broad animation parsing. Key symbols: `set`, `animate`, `animateTransform`, `animateMotion` with normalized times/colors and inlined under `<path>`. Dependencies/integration: compared by `test-svg-parser.c` against parser output. Risks/study: normalization changes (timing units, keyTimes spacing) will break golden diff.

### `sources/desktop/gtk/testsuite/svg/parser/all-animations.svg`
- Purpose/role: source input covering animation syntax variants and `href` targeting. Key symbols: external animation elements pointing to `#path0`, named colors, shorthand durations, rotate/path/keyPoints combos. Dependencies/integration: exercises parser attachment/rewrite into canonical nested animation nodes. Risks/study: target resolution and value canonicalization are regression hotspots.

### `sources/desktop/gtk/testsuite/svg/parser/all-attributes.ref.svg`
- Purpose/role: expected normalization of many presentation attributes. Key symbols: full style/property surface (`display`, `visibility`, `paint-order`, `vector-effect`, dash attrs, markers). Dependencies/integration: validates parser attribute parsing and precedence. Risks/study: duplicate input attrs collapse to final value (`pathLength`, `d`).

### `sources/desktop/gtk/testsuite/svg/parser/all-attributes.svg`
- Purpose/role: fuzz-like attribute coverage input. Key symbols: duplicate `pathLength`/`d`, rgba color, all paint/stroke/marker fields. Dependencies/integration: feeds canonicalization rules shown in `.ref`. Risks/study: duplicate-attribute handling and color conversion can drift.

### `sources/desktop/gtk/testsuite/svg/parser/all-filters.errors`
- Purpose/role: expected diagnostics for filter test. Key symbols: `GTK_SVG_ERROR_INVALID_REFERENCE` at `0.0`. Dependencies/integration: diffed against emitted parser errors. Risks/study: error location/version sensitivity.

### `sources/desktop/gtk/testsuite/svg/parser/all-filters.ref.svg`
- Purpose/role: canonical parse result for many filter primitives. Key symbols: `feFlood`, `feGaussianBlur`, `feBlend`, multiple `feColorMatrix`, `feComposite`, `feComponentTransfer`, etc. Dependencies/integration: verifies primitive attribute parsing and tree preservation. Risks/study: unsupported attrs are preserved/normalized; reference resolution failures reported separately.

### `sources/desktop/gtk/testsuite/svg/parser/all-filters.svg`
- Purpose/role: comprehensive filter input with varied syntax and primitive options. Key symbols: mixed color names, matrix values, selectors/channels, merge/component transfer funcs. Dependencies/integration: transformed into normalized `.ref` plus expected error file. Risks/study: function argument grammar and primitive-specific attrs are fragile.

### `sources/desktop/gtk/testsuite/svg/parser/all-shapes.errors`
- Purpose/role: expected two invalid-reference diagnostics from shape coverage test. Key symbols: two `GTK_SVG_ERROR_INVALID_REFERENCE`. Dependencies/integration: ensures parser reports bad external refs while keeping parse tree. Risks/study: error count/order stability matters.

### `sources/desktop/gtk/testsuite/svg/parser/all-shapes.ref.svg`
- Purpose/role: canonical output for core shape/container/link/image elements. Key symbols: `path/circle/rect/line/polyline/polygon/image/switch/a/text`. Dependencies/integration: checks structural serialization and conditional child preservation. Risks/study: `switch`/`a` semantics and external `image` refs can produce diagnostics.

### `sources/desktop/gtk/testsuite/svg/parser/all-shapes.svg`
- Purpose/role: source shape matrix including `switch` and hyperlink content. Key symbols: mixed self-closing/open tags, `requiredExtensions`, `systemLanguage`. Dependencies/integration: parsed and normalized to `.ref` with errors captured. Risks/study: conditional attributes and external assets are common parser edge cases.

### `sources/desktop/gtk/testsuite/svg/parser/animate-advanced.ref.svg`
- Purpose/role: golden output for advanced animation timing/composition. Key symbols: discrete/spline modes, multiple concurrent `animate` on same attr, event-based `begin`. Dependencies/integration: validates temporal grammar normalization and attribute defaults. Risks/study: event timing references (`circ.mouseenter`) and additive/sum behavior parsing are high-risk.

### `sources/desktop/gtk/testsuite/svg/parser/animate-advanced.svg`
- Purpose/role: advanced animation input with comments and shorthand syntax. Key symbols: `values`, `keySplines`, relative begin offsets (`+4s`). Dependencies/integration: should serialize to explicit `ms`, keyTimes insertion, normalized colors. Risks/study: implicit defaults and event token parsing can differ by implementation.

### `sources/desktop/gtk/testsuite/svg/parser/animate-basic.ref.svg`
- Purpose/role: baseline golden for simple `animate` behaviors. Key symbols: repeat loop, `from/to`, `fill=freeze`, spline interpolation. Dependencies/integration: sanity check for basic animator parser path. Risks/study: missing keyTimes synthesis and duration conversion regressions.

### `sources/desktop/gtk/testsuite/svg/parser/animate-basic.svg`
- Purpose/role: compact baseline animation input. Key symbols: three classic animate patterns (values, from/to, spline). Dependencies/integration: mapped to normalized `.ref` forms. Risks/study: shorthand duration parsing and default `keyTimes` insertion.

### `sources/desktop/gtk/testsuite/svg/parser/animate-begin.ref.svg`
- Purpose/role: golden for `begin` time grammar variants. Key symbols: absolute offsets, negative offsets, syncbase references, `indefinite`. Dependencies/integration: ensures time expression canonicalization (`s`→`ms`, offset rewrite). Risks/study: syncbase tokenization and sign handling are error-prone.

### `sources/desktop/gtk/testsuite/svg/parser/animate-begin.svg`
- Purpose/role: input stressing begin-expression forms including malformed-like spacing. Key symbols: `begin3.begin +200ms`, `begin3.end -20`. Dependencies/integration: parser rewrites to explicit ms and normalized syntax in `.ref`. Risks/study: unit inference (`-20` to ms) and parser permissiveness.

### `sources/desktop/gtk/testsuite/svg/parser/animate-chained.ref.svg`
- Purpose/role: empty canonical SVG for trivial no-animation case. Key symbols: width/height zero only. Dependencies/integration: verifies parser round-trip on minimal document. Risks/study: none beyond serialization stability.

### `sources/desktop/gtk/testsuite/svg/parser/animate-chained.svg`
- Purpose/role: minimal empty input counterpart. Key symbols: `<svg width='0' height='0'>`. Dependencies/integration: baseline parser smoke test. Risks/study: negligible; catches accidental non-empty default insertion.

### `sources/desktop/gtk/testsuite/svg/parser/animate-colors.ref.svg`
- Purpose/role: golden for color/opacity/stroke animation normalization. Key symbols: named/HSL/RGB converted to canonical `rgb(...)`, multiple color tracks. Dependencies/integration: validates color parser and animation interpolant parsing. Risks/study: color-space conversions and equivalent color canonicalization.

### `sources/desktop/gtk/testsuite/svg/parser/animate-colors.svg`
- Purpose/role: source covering RGB/HSL/named color animation forms. Key symbols: fill/stroke/opacity animated across shapes. Dependencies/integration: expected to become explicit RGB in `.ref`. Risks/study: HSL handling and named color mapping differences.

### `sources/desktop/gtk/testsuite/svg/parser/animate-motion.ref.svg`
- Purpose/role: canonical output for `animateMotion` with `mpath` and inline path. Key symbols: motion paths `motionPath1/2`, keyPoints/keyTimes defaults normalized. Dependencies/integration: verifies reference linking and path data parsing inside motion anims. Risks/study: `mpath href` resolution and path command normalization.

### `sources/desktop/gtk/testsuite/svg/parser/animate-motion.svg`
- Purpose/role: source for motion animation cases. Key symbols: inline cubic path (`C`/`S`), two identical `mpath` references. Dependencies/integration: transformed to expanded canonical curves in `.ref`. Risks/study: shorthand curve expansion and keyPoints defaulting.

### `sources/desktop/gtk/testsuite/svg/parser/animate-paths.ref.svg`
- Purpose/role: golden for animating non-`d` attributes on paths. Key symbols: stroke/fill/stroke-width/opacity plus rotate transform animation. Dependencies/integration: validates path style animation support while preserving path geometry. Risks/study: parser must not attempt unsupported `d` animation semantics.

### `sources/desktop/gtk/testsuite/svg/parser/animate-paths.svg`
- Purpose/role: path-focused animation input set. Key symbols: mixed path commands and transform values. Dependencies/integration: checks canonical color conversion and keyTimes insertion in `.ref`. Risks/study: comments mention unsupported `d` animation; future support would alter expectations.

### `sources/desktop/gtk/testsuite/svg/parser/animate-timing.ref.svg`
- Purpose/role: golden for begin/end/repeat/fill timing combinations. Key symbols: delayed start, finite repeatCount, additive sum, implicit fill remove behavior. Dependencies/integration: validates timing attribute parser. Risks/study: end-time truncation and repeat interplay.

### `sources/desktop/gtk/testsuite/svg/parser/animate-timing.svg`
- Purpose/role: input for timing/repeat variants. Key symbols: `begin`, `end`, finite repeats, `fill=remove`, additive motion. Dependencies/integration: canonicalized to explicit keyTimes and colors in `.ref`. Risks/study: defaults around `fill` and repeat termination.

### `sources/desktop/gtk/testsuite/svg/parser/animate-transform.ref.svg`
- Purpose/role: golden for transform animation normalization across rotate/scale/translate. Key symbols: duplicate scale normalization, value-list expansion (`50`→`50 0`), rotate centers. Dependencies/integration: ensures transform parser harmonizes equivalent syntaxes. Risks/study: arity handling for transform operands is subtle.

### `sources/desktop/gtk/testsuite/svg/parser/animate-transform.svg`
- Purpose/role: source with alternate transform syntaxes and implied parameters. Key symbols: comma/space variants, single-value scale, short translate values. Dependencies/integration: expected rewrite to explicit canonical tuples. Risks/study: parser tolerance around missing operands can regress.

### `sources/desktop/gtk/testsuite/svg/parser/bad-attr.errors`
- Purpose/role: expected invalid-attribute diagnostic. Key symbols: `(g / x): GTK_SVG_ERROR_INVALID_ATTRIBUTE`. Dependencies/integration: paired with `bad-attr.svg` recovery to clean tree. Risks/study: element-specific attribute allowlist.

### `sources/desktop/gtk/testsuite/svg/parser/bad-attr.ref.svg`
- Purpose/role: recovered canonical tree after rejecting bad attr on `<g>`. Key symbols: empty `<g>`. Dependencies/integration: proves parser drops invalid attr but keeps element. Risks/study: over-eager rejection could drop node.

### `sources/desktop/gtk/testsuite/svg/parser/bad-attr.svg`
- Purpose/role: negative input (`x` on `<g>`). Key symbols: minimal trigger. Dependencies/integration: drives `bad-attr.errors` and sanitized `.ref`. Risks/study: schema enforcement behavior.

### `sources/desktop/gtk/testsuite/svg/parser/bad-time.errors`
- Purpose/role: expected invalid `begin` timing syntax error. Key symbols: `(animate / begin): GTK_SVG_ERROR_INVALID_ATTRIBUTE`. Dependencies/integration: parser should still serialize element with remaining valid attrs. Risks/study: custom `gpa:` expression rejection path.

### `sources/desktop/gtk/testsuite/svg/parser/bad-time.ref.svg`
- Purpose/role: canonical recovery output for bad time expression case. Key symbols: `animate` keeps `attributeName` and derived `from/to/keyTimes`; invalid `begin` dropped. Dependencies/integration: checks graceful degradation. Risks/study: default value synthesis must stay stable.

### `sources/desktop/gtk/testsuite/svg/parser/bad-time.svg`
- Purpose/role: malformed timing expression input (`gpa:states(1) ; 0ms`). Key symbols: invalid semicolon-separated begin list. Dependencies/integration: triggers parser error and fallback defaults. Risks/study: list parser robustness.

### `sources/desktop/gtk/testsuite/svg/parser/clip.ref.svg`
- Purpose/role: golden for `clip-path` URL/none/path() forms. Key symbols: `clipPath` defs and path() with fill-rule argument variants. Dependencies/integration: validates CSS-like functional notation parsing in presentation attrs. Risks/study: path-string quoting and rule token parsing.

### `sources/desktop/gtk/testsuite/svg/parser/clip.svg`
- Purpose/role: clip-path source using shorthand path commands and variants. Key symbols: `path("...")`, `path(nonzero, "...")`, `path(evenodd, "...")`. Dependencies/integration: normalized to explicit commands in `.ref`. Risks/study: shorthand command expansion and quoting.

### `sources/desktop/gtk/testsuite/svg/parser/conditional.ref.svg`
- Purpose/role: canonical retention of conditional-processing attributes. Key symbols: `requiredExtensions`, `systemLanguage`. Dependencies/integration: parser stores attrs even if runtime evaluation differs. Risks/study: no execution semantics tested, only parsing.

### `sources/desktop/gtk/testsuite/svg/parser/conditional.svg`
- Purpose/role: minimal conditional attributes input. Key symbols: one rect, one circle with conditional attrs. Dependencies/integration: round-trip parse check. Risks/study: attribute normalization only.

### `sources/desktop/gtk/testsuite/svg/parser/containers.ref.svg`
- Purpose/role: golden for nested container legality (`defs`, `clipPath`, `mask`, `g`). Key symbols: hierarchy preservation across nested groups. Dependencies/integration: checks parser accepts container combinations and serializes canonical indent/order. Risks/study: container-context validation.

### `sources/desktop/gtk/testsuite/svg/parser/containers.svg`
- Purpose/role: container nesting input. Key symbols: inner `clipPath`/`mask` both in `defs` and direct `g`. Dependencies/integration: tests containment permissiveness vs SVG spec subsets. Risks/study: future stricter validation may alter acceptance.

### `sources/desktop/gtk/testsuite/svg/parser/crash1.ref.svg`
- Purpose/role: crash-regression golden for masks + gradients + nested defs. Key symbols: `mask1/2/3`, `linearGradient Grad1`, multiple layered rects. Dependencies/integration: ensures parser survives complex mask trees and keeps structure. Risks/study: nested `defs` in `mask` historically crash-prone.

### `sources/desktop/gtk/testsuite/svg/parser/crash1.svg`
- Purpose/role: original crash reproducer input. Key symbols: empty top-level/inner defs plus multiple masks/rects. Dependencies/integration: must parse to stable `.ref` without crash. Risks/study: mixed defs scopes and ID resolution.

### `sources/desktop/gtk/testsuite/svg/parser/crash2.ref.svg`
- Purpose/role: regression golden for style-heavy Inkscape export. Key symbols: high-precision transforms, inline `style` longhand. Dependencies/integration: checks numeric normalization and style retention. Risks/study: float rounding/canonical precision drift.

### `sources/desktop/gtk/testsuite/svg/parser/crash2.svg`
- Purpose/role: crash reproducer from real-world XML prolog + defs + styled rect. Key symbols: precise decimals, style string. Dependencies/integration: parsed to rounded/normalized `.ref`. Risks/study: prolog handling and style parser resilience.

### `sources/desktop/gtk/testsuite/svg/parser/crash3.ref.svg`
- Purpose/role: regression golden where malformed attr in input should not crash; output keeps valid anims. Key symbols: `animateTransform` lacks `from` but valid `to`; all other anims preserved. Dependencies/integration: recovery path verification. Risks/study: bad attribute names must be ignored safely.

### `sources/desktop/gtk/testsuite/svg/parser/crash3.svg`
- Purpose/role: crash input with typo `frxm`. Key symbols: bad attr on `animateTransform` plus other valid anim nodes. Dependencies/integration: tests typo rejection and continued parse. Risks/study: parser robustness to unknown attrs.

### `sources/desktop/gtk/testsuite/svg/parser/crash4.ref.svg`
- Purpose/role: regression golden for severely malformed animation markup; parser recovers to valid subset. Key symbols: only valid `set`, `animate`, `animateTransform` retained. Dependencies/integration: ensures malformed trailing tokens/elements don’t crash tree builder. Risks/study: tokenizer synchronization after broken tags.

### `sources/desktop/gtk/testsuite/svg/parser/crash4.svg`
- Purpose/role: intentionally broken XML-like SVG around `animateMotion`. Key symbols: stray text/attributes (`om=`, dangling `path=`), malformed closing. Dependencies/integration: exercises hard-error recovery path. Risks/study: parser must isolate damage and continue.

### `sources/desktop/gtk/testsuite/svg/parser/crash5.ref.svg`
- Purpose/role: regression golden for compacted/whitespace-chaotic filter document. Key symbols: same primitive suite as `all-filters` canonicalized. Dependencies/integration: validates lexer tolerance to irregular whitespace/newlines. Risks/study: token boundary parsing under compressed formatting.

### `sources/desktop/gtk/testsuite/svg/parser/crash5.svg`
- Purpose/role: crashy minified/irregular filter input with typo (`ftype`). Key symbols: tight formatting, line breaks mid-attr, malformed field names. Dependencies/integration: should parse safely, drop bad attrs, serialize canonical output. Risks/study: resilience to ugly real-world formatting.

### `sources/desktop/gtk/testsuite/svg/parser/dashes.ref.svg`
- Purpose/role: golden for dash-array separator normalization. Key symbols: comma/space lists unified; mixed unit values preserved. Dependencies/integration: validates list tokenizer for `stroke-dasharray`. Risks/study: unit parsing order and comma handling.

### `sources/desktop/gtk/testsuite/svg/parser/dashes.svg`
- Purpose/role: input with different dash list delimiters/units. Key symbols: `"1 2 3"`, `"1,2,3"`, mixed comma-space units. Dependencies/integration: expected identical canonical forms for equivalent lists. Risks/study: parser should not treat commas as invalid.

### `sources/desktop/gtk/testsuite/svg/parser/dep-cycle.errors`
- Purpose/role: expected `GTK_SVG_ERROR_FAILED_UPDATE` for dependency cycle. Key symbols: cycle via `animateMotion->mpath->rect` and `<use href='#circle'>`. Dependencies/integration: checks graph update cycle detection. Risks/study: cycle detection correctness/termination.

### `sources/desktop/gtk/testsuite/svg/parser/dep-cycle.ref.svg`
- Purpose/role: recovered tree for cyclic dependency case. Key symbols: `circle` with nested `animateMotion`, group containing `rect` and `use`. Dependencies/integration: parser serializes despite update failure. Risks/study: deterministic error reporting with preserved DOM.

### `sources/desktop/gtk/testsuite/svg/parser/dep-cycle.svg`
- Purpose/role: explicit cyclic dependency construction. Key symbols: external `animateMotion href='#circle'` referencing path in element that uses circle. Dependencies/integration: drives update-graph failure path. Risks/study: ref resolution + incremental update ordering.

### `sources/desktop/gtk/testsuite/svg/parser/ellipse.ref.svg`
- Purpose/role: canonical output for ellipse primitives. Key symbols: two ellipses, color name→RGB mapping. Dependencies/integration: baseline shape parser check. Risks/study: minimal; catches color normalization regressions.

### `sources/desktop/gtk/testsuite/svg/parser/ellipse.svg`
- Purpose/role: simple ellipse input sample. Key symbols: dual `rx/ry` variants with named colors. Dependencies/integration: converts to RGB in `.ref`. Risks/study: trivial sanity test.

### `sources/desktop/gtk/testsuite/svg/parser/events.ref.svg`
- Purpose/role: canonical for focus/pointer-event attributes on interactive elements. Key symbols: `tabindex`, `pointer-events`, nested `<a>` child attrs. Dependencies/integration: parser stores interaction-related attrs without runtime behavior checks. Risks/study: enum value allowlist (`bounding-box`, `visibleFill`).

### `sources/desktop/gtk/testsuite/svg/parser/filters.errors`
- Purpose/role: expected invalid filter syntax diagnostic from final ellipse. Key symbols: `(circle / filter)` invalid attribute at specific location. Dependencies/integration: paired with otherwise-valid functional filter list parsing. Risks/study: error position drift across parser changes.

### `sources/desktop/gtk/testsuite/svg/parser/filters.ref.svg`
- Purpose/role: golden for CSS filter-function parsing on paintable elements. Key symbols: `blur/brightness/contrast/.../drop-shadow`, compound filter chains. Dependencies/integration: validates CSS-like filter grammar and normalization (drop-shadow arg canonical order). Risks/study: optional-arg parsing and invalid empty args.

### `sources/desktop/gtk/testsuite/svg/parser/filters.svg`
- Purpose/role: filter-function input including edge invalid case `grayscale()`. Key symbols: chained functions and drop-shadow shorthand. Dependencies/integration: parser canonicalizes valid filters and emits one error for invalid function usage. Risks/study: strictness around missing parameters.

### `sources/desktop/gtk/testsuite/svg/parser/focus.ref.svg`
- Purpose/role: golden for focus attributes (`tabindex`, `autofocus`) normalization. Key symbols: negative tabindex dropped for one rect; empty autofocus normalized to `autofocus`. Dependencies/integration: interactive attribute parsing test. Risks/study: duplicate IDs and tabindex semantics.

### `sources/desktop/gtk/testsuite/svg/parser/focus.svg`
- Purpose/role: source for focus-related parsing behaviors. Key symbols: `tabindex='-1'`, empty `autofocus=''`. Dependencies/integration: checks normalization and acceptance/rejection rules. Risks/study: attribute coercion rules may evolve.

### `sources/desktop/gtk/testsuite/svg/parser/fonts.ref.svg`
- Purpose/role: canonical font-size/font-weight inheritance test. Key symbols: absolute/relative sizes (`xx-large`, `larger`, `%`) and numeric weight `666`. Dependencies/integration: parser should preserve lexical font values and hierarchy. Risks/study: inherited relative keyword handling primarily renderer-side, not parser-side.

### `sources/desktop/gtk/testsuite/svg/parser/fonts.svg`
- Purpose/role: input for nested font property inheritance forms. Key symbols: `normal/bolder/bold` plus percent sizing. Dependencies/integration: round-trip parser preservation. Risks/study: parser not expected to resolve computed font values.

### `sources/desktop/gtk/testsuite/svg/parser/gpa-attributes.ref.svg`
- Purpose/role: golden for GTK Grappa (`gpa:`) extension attrs normalization. Key symbols: root `gpa:version/state/state-names`; path `gpa:stroke-minwidth/maxwidth/stroke/fill`; states mapping. Dependencies/integration: extension parser path beyond standard SVG. Risks/study: whitespace trimming and symbolic color mapping.

### `sources/desktop/gtk/testsuite/svg/parser/gpa-attributes.svg`
- Purpose/role: input for `gpa:` shorthand/whitespace-heavy variants. Key symbols: `gpa:stroke-width='1 2 3'`, trimmed symbolic fields, `gpa:states=' all '`. Dependencies/integration: parser rewrites to explicit min/max+stroke and canonical colors in `.ref`. Risks/study: custom grammar/validation strictness.

### `sources/desktop/gtk/testsuite/svg/parser/gpa-condition.errors`
- Purpose/role: expected errors for invalid `begin` expressions in GPA condition test. Key symbols: two `GTK_SVG_ERROR_INVALID_ATTRIBUTE` on `animate/begin`. Dependencies/integration: ensures unsupported `gpa:states(...).begin` forms are flagged while others parse. Risks/study: extension grammar transitions.

### `sources/desktop/gtk/testsuite/svg/parser/gpa-condition.ref.svg`
- Purpose/role: canonical for accepted `StateChange(...)` begin/end expressions. Key symbols: large explicit state sets, `all`, multi-source/target combinations. Dependencies/integration: extension timing grammar validation. Risks/study: state-list ordering canonicalization and large-token performance.

### `sources/desktop/gtk/testsuite/svg/parser/gpa-condition.svg`
- Purpose/role: mixed valid/invalid GPA condition syntax source. Key symbols: invalid `gpa:states(...).begin` and valid `StateChange(...)`. Dependencies/integration: drives both `.errors` and normalized `.ref`. Risks/study: dual grammar coexistence.

### `sources/desktop/gtk/testsuite/svg/parser/gradient-animation.ref.svg`
- Purpose/role: golden for animating gradient stops. Key symbols: `linearGradient#gradient`, animated middle stop `stop-color`. Dependencies/integration: validates animation allowed under `<stop>` and paint server linkage. Risks/study: gradient child animation support boundaries.

### `sources/desktop/gtk/testsuite/svg/parser/gradient-animation.svg`
- Purpose/role: source for stop-color animation in gradient defs. Key symbols: named colors and shorthand duration. Dependencies/integration: canonicalized to RGB/ms in `.ref`. Risks/study: stop animation parsing + inheritance.

### `sources/desktop/gtk/testsuite/svg/parser/gradient-style.ref.svg`
- Purpose/role: golden for radial gradient focus behavior variants (`fx/fy/fr` inside/outside radius). Key symbols: five gradients + reference circles to visualize geometry. Dependencies/integration: parser preserves gradient geometry attrs/styles. Risks/study: numeric precision and style attr retention.

### `sources/desktop/gtk/testsuite/svg/parser/gradient-style.svg`
- Purpose/role: verbose source (with comments) for SVG1.1/SVG2 radial gradient edge cases. Key symbols: progressive gradient parameter sets. Dependencies/integration: reduced to comment-free normalized `.ref`. Risks/study: `fr`/outside-focus semantics are renderer-critical.

### `sources/desktop/gtk/testsuite/svg/parser/image.errors`
- Purpose/role: expected invalid-reference diagnostic for external image handling. Key symbols: one `GTK_SVG_ERROR_INVALID_REFERENCE`. Dependencies/integration: tests external file URI resolution failure while data URI succeeds. Risks/study: environment-dependent file availability.

### `sources/desktop/gtk/testsuite/svg/parser/image.ref.svg`
- Purpose/role: canonical output with one file `image` and one long data URI image. Key symbols: retained `href`, geometry attrs. Dependencies/integration: parser serializes both; error emitted for unresolved external resource. Risks/study: very long data URI stresses buffer/path lengths.

### `sources/desktop/gtk/testsuite/svg/parser/image.svg`
- Purpose/role: input for image href modes (filesystem + data URI). Key symbols: extremely long base64 payload. Dependencies/integration: regression for tokenizer/serializer handling large attribute literals. Risks/study: memory/performance and newline/quote stability.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient1.ref.svg`
- Purpose/role: golden for user-space linear gradient fill with hard color stop at 0.5. Key symbols: `spreadMethod=pad`, duplicate offsets. Dependencies/integration: basic linear-gradient parsing baseline. Risks/study: duplicate-stop ordering must be preserved.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient1.svg`
- Purpose/role: source counterpart with named colors and XML prolog. Key symbols: simple defs/rect example. Dependencies/integration: converted to RGB canonical form. Risks/study: minimal.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient2.ref.svg`
- Purpose/role: golden for user-space repeating linear gradient. Key symbols: `spreadMethod=repeat`, short vector (`0,0`→`20,10`). Dependencies/integration: tests repeat spread parsing. Risks/study: spread semantics renderer-side but syntax parser-side.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient2.svg`
- Purpose/role: source for repeated userSpaceOnUse linear gradient. Key symbols: same stop pattern as test 1, changed spread/vector. Dependencies/integration: canonicalization check. Risks/study: none beyond unit parsing.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient3.ref.svg`
- Purpose/role: golden for objectBoundingBox repeat gradient with fractional endpoints. Key symbols: `x2=0.5 y2=0.5`. Dependencies/integration: parser unit-space selection check. Risks/study: bbox coordinate interpretation not computed here but must preserve attrs.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient3.svg`
- Purpose/role: source variant for objectBoundingBox fractional coords. Key symbols: named colors and duplicate mid offsets. Dependencies/integration: canonical round-trip. Risks/study: fraction formatting precision.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient4.ref.svg`
- Purpose/role: golden for percentage coordinates/stops in objectBoundingBox gradient. Key symbols: mixed numeric and `%` tokens. Dependencies/integration: parser keeps percent lexical forms. Risks/study: `%` normalization consistency.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient4.svg`
- Purpose/role: source for percent-based linear gradient values. Key symbols: black/white hard transition at 50%. Dependencies/integration: canonical output should preserve percent semantics. Risks/study: percent parsing edge cases.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient5.ref.svg`
- Purpose/role: golden for objectBoundingBox gradient with `gradientTransform`. Key symbols: normalized `rotate(45, 0, 0)`. Dependencies/integration: transform parser canonicalization on gradient nodes. Risks/study: default rotation center expansion.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient5.svg`
- Purpose/role: source using shorthand `rotate(45)` on gradient. Key symbols: transform default args. Dependencies/integration: should expand in `.ref`. Risks/study: transform-function default parameter rules.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient6.ref.svg`
- Purpose/role: golden for user-space gradient transformed around explicit center. Key symbols: `rotate(45, 150, 100)`. Dependencies/integration: checks transform retention and coordinate parsing. Risks/study: numeric precision.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient6.svg`
- Purpose/role: source for explicit-center gradient rotation. Key symbols: userSpaceOnUse with same geometry as test1. Dependencies/integration: canonicalization baseline for transformed gradient. Risks/study: none major.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient7.ref.svg`
- Purpose/role: golden for using linear gradient as `stroke` paint server. Key symbols: `fill='none'`, `stroke='url(#MyGradient)'`. Dependencies/integration: tests paint server usage beyond fill. Risks/study: stroke paint fallback interactions.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient7.svg`
- Purpose/role: source counterpart for stroke-gradient usage. Key symbols: same gradient as test1. Dependencies/integration: parser should retain stroke paint server reference. Risks/study: attribute ordering non-semantic.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient8.ref.svg`
- Purpose/role: golden for repeating user-space gradient applied to stroke. Key symbols: repeat spread + stroke usage. Dependencies/integration: combines tests 2 and 7 semantics. Risks/study: none beyond paint server refs.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient8.svg`
- Purpose/role: source for repeated stroke gradient variant. Key symbols: identical rect geometry to test7. Dependencies/integration: canonicalization parity check. Risks/study: trivial.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient9.ref.svg`
- Purpose/role: golden for `color-interpolation='linearRGB'` on gradient used as stroke. Key symbols: interpolation hint + repeat spread. Dependencies/integration: parser must preserve interpolation attr. Risks/study: renderer differences; parser should not drop attr.

### `sources/desktop/gtk/testsuite/svg/parser/linear-gradient9.svg`
- Purpose/role: source for interpolation attribute parsing. Key symbols: `color-interpolation` on `<linearGradient>`. Dependencies/integration: tests attribute propagation to canonical output. Risks/study: enum acceptance and casing.

### `sources/desktop/gtk/testsuite/svg/parser/long-values.ref.svg`
- Purpose/role: golden for long semicolon lists and autogenerated `keyTimes`. Key symbols: 25-value `animate` list, long `animateMotion` key lists. Dependencies/integration: stress-tests list tokenization and float normalization. Risks/study: precision rounding and performance.

### `sources/desktop/gtk/testsuite/svg/parser/long-values.svg`
- Purpose/role: source with very long value lists and omitted keyTimes in one animation. Key symbols: dense semicolon-separated numeric sequences. Dependencies/integration: parser should synthesize evenly spaced keyTimes for first `animate`. Risks/study: off-by-one in generated times.

### `sources/desktop/gtk/testsuite/svg/parser/many-errors.errors`
- Purpose/role: comprehensive expected diagnostics corpus. Key symbols: invalid attrs/elements/syntax, ignored elements, invalid paths/filters/pointer-events. Dependencies/integration: validates parser multi-error reporting without aborting. Risks/study: line-span and ordering are brittle.

### `sources/desktop/gtk/testsuite/svg/parser/many-errors.ref.svg`
- Purpose/role: recovered canonical tree after many parse failures. Key symbols: surviving valid subset (`g`, `circle`, `path`, `rect`, `defs/filter`, `polyline`, `line`). Dependencies/integration: proves fault-tolerant parsing and partial output generation. Risks/study: recovery policy changes can reshape tree.

### `sources/desktop/gtk/testsuite/svg/parser/many-errors.svg`
- Purpose/role: intentionally malformed torture input. Key symbols: bad viewBox, illegal nested elements, bad path grammar, invalid paints/filters, bogus style/function calls. Dependencies/integration: drives error collector breadth in harness. Risks/study: parser robustness and denial-of-service safety.

### `sources/desktop/gtk/testsuite/svg/parser/marker1.ref.svg`
- Purpose/role: golden for marker references on all marker positions with context paint. Key symbols: `marker-start/mid/end`, `context-stroke`, `markerUnits=userSpaceOnUse`. Dependencies/integration: paint-order + marker parsing check. Risks/study: context paint and marker inheritance.

### `sources/desktop/gtk/testsuite/svg/parser/marker1.svg`
- Purpose/role: source for explicit marker attrs on a rect. Key symbols: marker id + blue stroke. Dependencies/integration: parser should preserve marker links and normalize colors. Risks/study: marker placement semantics renderer-side.

### `sources/desktop/gtk/testsuite/svg/parser/marker2.ref.svg`
- Purpose/role: golden for shorthand `style='marker:url(...)'` with `strokeWidth` units. Key symbols: three rects with different stroke widths using same marker. Dependencies/integration: verifies style-property expansion and markerUnits handling. Risks/study: style parsing into marker-start/mid/end equivalent behavior.

### `sources/desktop/gtk/testsuite/svg/parser/marker2.svg`
- Purpose/role: source for marker style shorthand scaling test. Key symbols: stacked rects, `markerUnits='strokeWidth'`. Dependencies/integration: checks parser keeps style marker property. Risks/study: style attr parser + unit scaling interplay.

### `sources/desktop/gtk/testsuite/svg/parser/marker3.ref.svg`
- Purpose/role: golden for marker geometry with polyline child. Key symbols: marker shape as stroked polyline. Dependencies/integration: tests marker child parsing beyond simple circle. Risks/study: marker viewport/orient handling.

### `sources/desktop/gtk/testsuite/svg/parser/marker3.svg`
- Purpose/role: source counterpart for polyline-based marker. Key symbols: `points='0 -5 0 5'` marker glyph. Dependencies/integration: canonical color conversion and structure retention. Risks/study: point-list parsing inside markers.

### `sources/desktop/gtk/testsuite/svg/parser/marker4.ref.svg`
- Purpose/role: golden for `orient='auto-start-reverse'` markers on line endpoints. Key symbols: marker with `refX/refY`, polygon arrowhead. Dependencies/integration: validates orient enum and marker assignment to line start/end. Risks/study: orient keyword support completeness.

### `sources/desktop/gtk/testsuite/svg/parser/marker4.svg`
- Purpose/role: source for auto-start-reverse marker orientation. Key symbols: simple arrow line case. Dependencies/integration: parser should preserve orient and geometry. Risks/study: compatibility with older orientation handling.

### `sources/desktop/gtk/testsuite/svg/parser/media.ref.svg`
- Purpose/role: golden for embedded `<style>` with media queries. Key symbols: `prefers-color-scheme` conditions and rect selector. Dependencies/integration: parser preserves CSS text content and rect node. Risks/study: CSS is not fully validated here; parsing is mostly passthrough.

### `sources/desktop/gtk/testsuite/svg/parser/media.svg`
- Purpose/role: source for media query style block. Key symbols: style without explicit `type`. Dependencies/integration: normalized to `type='text/css'` in `.ref`. Risks/study: style-type inference behavior.

### `sources/desktop/gtk/testsuite/svg/parser/meson.build`
- Purpose/role: test target and manifest driving parser test suite registration. Key symbols/config: `test-svg-parser` executable, huge `test_data` list, TAP protocol, `G_TEST_SRCDIR/BUILDDIR`. Dependencies/integration: integrates all `.svg/.test` cases into Meson CI run. Risks/study: missing files in `test_data` or ordering changes can silently drop coverage.

### `sources/desktop/gtk/testsuite/svg/parser/metadata.ref.svg`
- Purpose/role: golden for rich RDF/CC/DC metadata preservation. Key symbols: namespace declarations, nested `rdf:RDF`, `cc:Work`, `dc:*`. Dependencies/integration: verifies parser keeps unknown-ns metadata content. Risks/study: namespace stripping would break metadata fidelity.

### `sources/desktop/gtk/testsuite/svg/parser/metadata.svg`
- Purpose/role: metadata source with prefixed elements but no explicit namespace declarations in snippet root. Key symbols: RDF/CC/DC subtree. Dependencies/integration: parser emits canonical root with needed xmlns prefixes in `.ref`. Risks/study: namespace inference/retention.

### `sources/desktop/gtk/testsuite/svg/parser/metadata2.ref.svg`
- Purpose/role: golden for title/desc language selection behavior. Key symbols: root title kept; for rect/circle only selected localized entries survive (`A rect`, `A rect, for real`, `nah`). Dependencies/integration: tests metadata selection policy, not just syntax. Risks/study: locale-selection rules can change expected winners.

### `sources/desktop/gtk/testsuite/svg/parser/metadata2.svg`
- Purpose/role: source with multiple `title/desc` per lang including empty-lang variants. Key symbols: `lang='de-de'`, `lang='en-us'`, blank lang. Dependencies/integration: parser chooses canonical metadata subset in `.ref`. Risks/study: internationalization fallback policy stability.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-aspect-ratio.ref.svg`
- Purpose/role: golden for nested `<svg>` `preserveAspectRatio` canonicalization. Key symbols: `xMinYMin`, `xMidYMid`, `xMaxYMax`, `none`, `xMidYMid slice`. Dependencies/integration: validates meet/slice keyword normalization. Risks/study: dropping default `meet` from serialized value.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-aspect-ratio.svg`
- Purpose/role: source with explicit `meet`/`slice` variants. Key symbols: multiple nested SVG boxes with colored primitives. Dependencies/integration: parser normalizes `... meet` to short form in `.ref`. Risks/study: aspect-ratio token ordering.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-overflow.errors`
- Purpose/role: expected invalid overflow value diagnostic. Key symbols: `(svg / overflow): GTK_SVG_ERROR_INVALID_ATTRIBUTE` likely for `scroll`. Dependencies/integration: ensures unsupported overflow enum is rejected. Risks/study: accepted-value set can broaden over time.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-overflow.ref.svg`
- Purpose/role: golden for accepted overflow handling in nested svg. Key symbols: keeps `visible`, `hidden`, and `auto`; omits invalid `scroll` attr from third nested svg. Dependencies/integration: checks attribute validation + recovery. Risks/study: ambiguity around `auto` semantics.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-overflow.svg`
- Purpose/role: source covering `visible/hidden/scroll/auto/default` overflow cases. Key symbols: five nested SVG containers with oversized circles. Dependencies/integration: mapped to `.ref` plus one error. Risks/study: parser enum policy vs comment expectations.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-positioning.ref.svg`
- Purpose/role: golden for nested svg positioning/sizing unit parsing. Key symbols: percentage and absolute `x/y/width/height`, negative positions, multiple siblings. Dependencies/integration: validates coordinate parsing and serialization. Risks/study: percentage basis interpretation is renderer-side.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-positioning.svg`
- Purpose/role: source with positioning permutations for nested svg viewports. Key symbols: mixed units and edge values. Dependencies/integration: canonical round-trip check. Risks/study: none beyond unit parser correctness.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-viewbox.ref.svg`
- Purpose/role: golden for nested `viewBox` parsing including negative origins and missing width/height case. Key symbols: four nested SVGs with different viewBox values. Dependencies/integration: tests viewBox attr retention/canonical spacing. Risks/study: implicit size defaults for nested svg without explicit dimensions.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg-viewbox.svg`
- Purpose/role: source for nested viewBox scenarios. Key symbols: standard/offset/negative and no width/height nested svg. Dependencies/integration: parser preserves semantics in `.ref`. Risks/study: default sizing behavior implementation-defined.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg.ref.svg`
- Purpose/role: golden for general nested SVG tree composition and overflow propagation. Key symbols: multiple nested levels, mix of viewBox/preserveAspectRatio/overflow. Dependencies/integration: broad nested-container regression case. Risks/study: deep nesting and transform/viewport stacking bugs.

### `sources/desktop/gtk/testsuite/svg/parser/nested-svg.svg`
- Purpose/role: source with deep nested SVG and varied viewport attributes. Key symbols: comments indicate intended behaviors for overflow and nested viewports. Dependencies/integration: canonicalized into `.ref`. Risks/study: recursion depth and parent/child viewport inheritance.

### `sources/desktop/gtk/testsuite/svg/parser/non-svg-toplevel.errors`
- Purpose/role: expected syntax failure when root element is not `<svg>`. Key symbols: `(x): GTK_SVG_ERROR_INVALID_SYNTAX`. Dependencies/integration: parser root validation check. Risks/study: malformed-root recovery behavior.

### `sources/desktop/gtk/testsuite/svg/parser/non-svg-toplevel.ref.svg`
- Purpose/role: fallback canonical output for invalid top-level input. Key symbols: empty `<svg>` shell. Dependencies/integration: proves parser emits minimal document despite fatal syntax issue. Risks/study: recovery strategy consistency.

### `sources/desktop/gtk/testsuite/svg/parser/non-svg-toplevel.svg`
- Purpose/role: invalid input with `<x>` root and broken closure. Key symbols: malformed XML/SVG structure. Dependencies/integration: drives syntax error path. Risks/study: parser must avoid crash on malformed root.

### `sources/desktop/gtk/testsuite/svg/parser/paint-order.ref.svg`
- Purpose/role: golden for `paint-order` permutations with markers. Key symbols: four rects demonstrating explicit resolved paint-order token sequences. Dependencies/integration: parser expands shortened forms (`markers stroke` => full order). Risks/study: token dedup/order resolution.

### `sources/desktop/gtk/testsuite/svg/parser/paint-order.svg`
- Purpose/role: source with abbreviated paint-order values. Key symbols: `markers stroke`, `stroke fill` shorthand. Dependencies/integration: canonicalization to explicit full orders in `.ref`. Risks/study: parser interpretation of omitted components.

### `sources/desktop/gtk/testsuite/svg/parser/paint-server-fallback.errors`
- Purpose/role: expected invalid-reference errors for unresolved paint servers. Key symbols: three `GTK_SVG_ERROR_INVALID_REFERENCE`. Dependencies/integration: validates fallback color handling while still signaling bad URLs. Risks/study: count may change if parser suppresses duplicate diagnostics.

### `sources/desktop/gtk/testsuite/svg/parser/paint-server-fallback.ref.svg`
- Purpose/role: golden for `url(...) <fallback-color>` paint syntax. Key symbols: fallback color canonicalized to RGB/RGBA, unresolved URL-only case retained. Dependencies/integration: checks parser preserves fallback even when URL invalid. Risks/study: `none` fallback normalization (`rgba(0,0,0,0)`).

### `sources/desktop/gtk/testsuite/svg/parser/paint-server-fallback.svg`
- Purpose/role: source for paint fallback combinations (`magenta`, `none`, url-only). Key symbols: includes `url(#gpa:foreground)` special token and missing IDs. Dependencies/integration: expected warnings + canonical fallbacks. Risks/study: grammar around whitespace-separated paint fallback.

### `sources/desktop/gtk/testsuite/svg/parser/paint.ref.svg`
- Purpose/role: golden for paint parsing incl GPA symbolic URLs and fallback colors. Key symbols: normal RGB/RGBA, symbolic URL paint servers (`#gpa:*`), `none`. Dependencies/integration: validates paint grammar and symbolic expansion defaults. Risks/study: quoting variations should canonicalize consistently.

### `sources/desktop/gtk/testsuite/svg/parser/paint.svg`
- Purpose/role: source with different URL quoting styles and color formats. Key symbols: `url("#...")`, `url('#...')`, named colors. Dependencies/integration: parser normalizes all to consistent `url(#...)` + fallback as needed. Risks/study: URL token parsing with quotes.

### `sources/desktop/gtk/testsuite/svg/parser/path.ref.svg`
- Purpose/role: golden for path command parsing across `M/L/Q/C/A`. Key symbols: canonical insertion of commas/spaces in curve/arc commands. Dependencies/integration: core path lexer/parser regression baseline. Risks/study: arc parameter ordering and implicit separators.

### `sources/desktop/gtk/testsuite/svg/parser/path.svg`
- Purpose/role: source path with mixed command syntaxes and omitted commas. Key symbols: compact path data string. Dependencies/integration: normalized in `.ref`. Risks/study: path tokenizer robustness.

### `sources/desktop/gtk/testsuite/svg/parser/pattern.ref.svg`
- Purpose/role: golden for pattern paint server parsing. Key symbols: `patternUnits='userSpaceOnUse'`, own `viewBox`, triangle path. Dependencies/integration: validates pattern definitions and URL reference application. Risks/study: pattern coordinate spaces can be misinterpreted renderer-side.

### `sources/desktop/gtk/testsuite/svg/parser/pattern.svg`
- Purpose/role: source for basic pattern fill on ellipse. Key symbols: mixed case/closing path `z`, named color `plum`. Dependencies/integration: canonical color/path normalization in `.ref`. Risks/study: pattern viewBox handling.

### `sources/desktop/gtk/testsuite/svg/parser/percentage.ref.svg`
- Purpose/role: golden for percentage-valued geometry and opacity. Key symbols: circle/rect `%` coords/dimensions, group `stroke-opacity='75%'`. Dependencies/integration: parser preserves percentage lexical values. Risks/study: percentage-to-number conversion should not happen at parse phase.

### `sources/desktop/gtk/testsuite/svg/parser/percentage.svg`
- Purpose/role: input for percent unit handling. Key symbols: percent geometry and opacity mixed with named colors. Dependencies/integration: canonical color conversion in `.ref`. Risks/study: parser must keep `%` suffix intact.

### `sources/desktop/gtk/testsuite/svg/parser/polygon.ref.svg`
- Purpose/role: golden for polygon point-list unit parsing. Key symbols: mixed units (`pt/ex/%/cm/px/em/in/mm`) serialized in point list. Dependencies/integration: verifies generic length parsing inside `points`. Risks/study: unusual unit combinations in coordinate pairs.

### `sources/desktop/gtk/testsuite/svg/parser/polygon.svg`
- Purpose/role: source polygon with commas/spaces and mixed units. Key symbols: irregular separators. Dependencies/integration: canonical separator normalization in `.ref`. Risks/study: point tokenizer with heterogeneous units.

### `sources/desktop/gtk/testsuite/svg/parser/pservers-grad-08-b.errors`
- Purpose/role: expected diagnostics for imported W3C test with unsupported description subtree and malformed style block. Key symbols: ignored large `<d:SVGTestCase>` span; invalid syntax near unclosed `@font-face`. Dependencies/integration: confirms graceful ignoring of non-SVG namespace test metadata. Risks/study: line-range depends on exact source formatting.

### `sources/desktop/gtk/testsuite/svg/parser/pservers-grad-08-b.ref.svg`
- Purpose/role: sanitized golden output from W3C linear-gradient-on-text test. Key symbols: retained visible test body, gradients, text; malformed style kept truncated. Dependencies/integration: checks parser strips ignored metadata but preserves render-relevant content. Risks/study: partial CSS parsing around malformed blocks.

### `sources/desktop/gtk/testsuite/svg/parser/pservers-grad-08-b.svg`
- Purpose/role: original W3C conformance file including descriptive XML namespaces and defs. Key symbols: `<d:SVGTestCase>` docs, embedded font-face, text gradients. Dependencies/integration: parser should ignore foreign descriptive content, keep SVG graphics. Risks/study: unsupported namespaces and malformed CSS.

### `sources/desktop/gtk/testsuite/svg/parser/pservers-grad-11-b.errors`
- Purpose/role: expected ignored-element diagnostics for W3C radial-gradient test metadata subtree. Key symbols: large `(svg): GTK_SVG_ERROR_IGNORED_ELEMENT` range. Dependencies/integration: same foreign-namespace filtering path as grad-08. Risks/study: line range fragile.

### `sources/desktop/gtk/testsuite/svg/parser/pservers-grad-11-b.ref.svg`
- Purpose/role: sanitized golden retaining radial-gradient visual test content. Key symbols: `Grad1..Grad4`, gradient fill/stroke on rect/text, frame/revision text. Dependencies/integration: validates surviving graphics after dropping descriptive metadata. Risks/study: color shorthand expansion and font fallback.

### `sources/desktop/gtk/testsuite/svg/parser/pservers-grad-11-b.svg`
- Purpose/role: original W3C radial-gradient conformance input. Key symbols: extensive `<d:SVGTestCase>` prose and multiple gradients. Dependencies/integration: parser ignores test-description XML and keeps render tree. Risks/study: namespace handling and large-file robustness.

### `sources/desktop/gtk/testsuite/svg/parser/radial-gradient1.ref.svg`
- Purpose/role: golden for objectBoundingBox radial gradient with `fr` and duplicate offsets. Key symbols: `cx/cy/r/fx/fy/fr`, repeated stop offsets `0` and `0.5`. Dependencies/integration: parser radial-gradient attribute coverage baseline. Risks/study: stop ordering and zero-offset duplicates.

### `sources/desktop/gtk/testsuite/svg/parser/radial-gradient1.svg`
- Purpose/role: source radial gradient test (bbox units). Key symbols: no explicit `fx/fy` provided, expects defaults to center. Dependencies/integration: `.ref` shows explicit defaults inserted. Risks/study: default focal-point behavior.

### `sources/desktop/gtk/testsuite/svg/parser/radial-gradient2.ref.svg`
- Purpose/role: golden for user-space radial gradient with inner radius `fr`. Key symbols: `cx=150 cy=100 r=50 fr=20`. Dependencies/integration: tests unit-space switch from bbox to user space. Risks/study: focal defaults and numeric precision.

### `sources/desktop/gtk/testsuite/svg/parser/radial-gradient2.svg`
- Purpose/role: source counterpart using userSpaceOnUse. Key symbols: same stop pattern as test1. Dependencies/integration: canonicalized similar to `.ref` with explicit `fx/fy`. Risks/study: default focal copying from center.

### `sources/desktop/gtk/testsuite/svg/parser/radial-gradient3.ref.svg`
- Purpose/role: golden for bbox radial gradient with off-center focus (`fx/fy`). Key symbols: `fx=0.6 fy=0.6 fr=0.2`. Dependencies/integration: ensures parser preserves provided focal coords. Risks/study: value range validation.

### `sources/desktop/gtk/testsuite/svg/parser/radial-gradient3.svg`
- Purpose/role: source for explicit off-center focus case. Key symbols: all focal attrs set. Dependencies/integration: round-trip normalization test. Risks/study: minor precision/canonical formatting.

### `sources/desktop/gtk/testsuite/svg/parser/simple.ref.svg`
- Purpose/role: minimal golden for parser smoke test. Key symbols: one path with normalized command capitalization/spacing. Dependencies/integration: baseline health check. Risks/study: none.

### `sources/desktop/gtk/testsuite/svg/parser/simple.svg`
- Purpose/role: smallest valid SVG input. Key symbols: lower-case path commands. Dependencies/integration: used to verify basic load/serialize path. Risks/study: catches regressions in core parse loop.

### `sources/desktop/gtk/testsuite/svg/parser/state-names.errors`
- Purpose/role: expected validation errors for invalid GPA state naming and usage. Key symbols: invalid root `gpa:state-names`, multiple bad `gpa:states`. Dependencies/integration: extension validator diagnostics. Risks/study: state-name grammar constraints may change.

### `sources/desktop/gtk/testsuite/svg/parser/state-names.ref.svg`
- Purpose/role: recovered canonical tree for state-name test. Key symbols: only valid/accepted state usage retained (`none`, `0`), some circles default visible. Dependencies/integration: parser strips invalid state selectors while keeping elements. Risks/study: fallback visibility semantics.

### `sources/desktop/gtk/testsuite/svg/parser/state-names.svg`
- Purpose/role: source exercising state-name edge cases (`all`, duplicates, unknown names, out-of-range numbers). Key symbols: mixed valid/invalid `gpa:states`. Dependencies/integration: drives both error list and normalized retention. Risks/study: extension syntax strictness.

### `sources/desktop/gtk/testsuite/svg/parser/stroke.ref.svg`
- Purpose/role: golden for stroke property parsing extremes. Key symbols: RGBA stroke, opacity, large width, linecap/join, miterlimit, dasharray/dashoffset incl negatives. Dependencies/integration: verifies stroke attr parser and canonical color conversion. Risks/study: zero/negative edge handling.

### `sources/desktop/gtk/testsuite/svg/parser/stroke.svg`
- Purpose/role: source for stroke attribute coverage. Key symbols: path + circle with contrasting stroke configs. Dependencies/integration: canonicalized directly in `.ref`. Risks/study: numeric parsing for dash/miter/opacity.

### `sources/desktop/gtk/testsuite/svg/parser/style.errors`
- Purpose/role: expected syntax errors from malformed inline `style` strings. Key symbols: three invalid syntax reports on circle style attrs. Dependencies/integration: parser should keep elements and valid attrs despite style parse failures. Risks/study: CSS declaration parser tolerance.

### `sources/desktop/gtk/testsuite/svg/parser/style.ref.svg`
- Purpose/role: golden showing style retention and recovery. Key symbols: first circle keeps valid style + explicit fill/stroke attrs; malformed styles preserved as raw strings on others. Dependencies/integration: tests parser behavior on partially invalid style content. Risks/study: whether malformed style should be dropped vs retained text.

### `sources/desktop/gtk/testsuite/svg/parser/style.svg`
- Purpose/role: source for inline style parsing cases (`valid`, `nonsense`, `fill`, invalid value tokens). Key symbols: four circles with differing style quality. Dependencies/integration: matches `.errors` and `.ref` recovery semantics. Risks/study: CSS tokenizer and property/value validation boundary.

### `sources/desktop/gtk/testsuite/svg/parser/style2.errors`
- Purpose/role: expected syntax errors from unsupported style blocks/content. Key symbols: two invalid syntax diagnostics in `<style>` content. Dependencies/integration: parser should preserve style text but log parse issues. Risks/study: line numbers shift with whitespace changes.

### `sources/desktop/gtk/testsuite/svg/parser/style2.ref.svg`
- Purpose/role: golden for mixed style elements and path-style functional value. Key symbols: retained CSS with invalid declarations, path style containing `d:path(...)`. Dependencies/integration: verifies parser does not drop unknown CSS properties outright. Risks/study: distinction between CSS parsing and SVG attr parsing.

### `sources/desktop/gtk/testsuite/svg/parser/style2.svg`
- Purpose/role: source including default `<style>`, invalid `type="not css"` block, and path style function syntax. Key symbols: malformed style content text. Dependencies/integration: expected syntax errors and canonical retention in `.ref`. Risks/study: style type handling policy.

### `sources/desktop/gtk/testsuite/svg/parser/symbol.ref.svg`
- Purpose/role: golden for `<symbol>` defs and `<use>` instantiation with sizing/viewBox. Key symbols: `imageRef1`, `largeRect`, `drawRects`, `useNdraw` group with two `use` nodes. Dependencies/integration: checks symbol storage and reference parsing. Risks/study: symbol viewport inheritance handled renderer-side.

### `sources/desktop/gtk/testsuite/svg/parser/symbol.svg`
- Purpose/role: source symbol/use composition test. Key symbols: symbol with preserveAspectRatio, multi-rect symbol, positioned uses. Dependencies/integration: near-identical round-trip expected. Risks/study: minimal parser-side risk.

### `sources/desktop/gtk/testsuite/svg/parser/symbolic-color.errors`
- Purpose/role: expected invalid symbolic color errors on unsupported token (`Fantasy`). Key symbols: `(path / color)` and `(path / fill)` invalid attribute. Dependencies/integration: validates symbolic color whitelist. Risks/study: accepted symbolic set updates would change expectation.

### `sources/desktop/gtk/testsuite/svg/parser/symbolic-color.ref.svg`
- Purpose/role: golden for symbolic color mapping to GPA paint fallbacks. Key symbols: `SymbolicForeground/Error/Warning/Success/Accent` mapped to `url(#gpa:...) rgb(...)`; invalid final path stripped to plain path. Dependencies/integration: extension color mapping check. Risks/study: palette mapping changes ripple into refs.

### `sources/desktop/gtk/testsuite/svg/parser/symbolic-color.svg`
- Purpose/role: source with symbolic color tokens as both `color` and `fill`. Key symbols: five valid symbolic names + one invalid `Fantasy`. Dependencies/integration: parser maps valid tokens, errors on invalid. Risks/study: case-sensitivity and alias expansion.

### `sources/desktop/gtk/testsuite/svg/parser/test-svg-parser.c`
- Purpose/role: core harness that loads SVG bytes, captures parser errors, serializes output, diffs against `.ref/.errors`, and supports generate/regenerate modes. Key symbols/config: `TestFlags`, `parse_svg_file`, `error_cb`, sibling-file resolution helpers, compressed test support, GLib-version conditional error mismatch behavior (`glib_minor_version < 88`). Dependencies/integration: links GTK private SVG APIs, `testutils` diff helpers, driven by Meson test entries. Risks/study: line/column error diffs are version-sensitive; compressed file paths and extension replacement are key maintenance points.

### `sources/desktop/gtk/testsuite/svg/parser/text-align-01-b.errors`
- Purpose/role: expected ignored-element diagnostics for foreign W3C descriptive subtree. Key symbols: ignored span `16.1 - 37.1`. Dependencies/integration: same namespace filtering path as other W3C files. Risks/study: location spans drift with file edits.

### `sources/desktop/gtk/testsuite/svg/parser/text-align-01-b.ref.svg`
- Purpose/role: sanitized golden retaining text-anchor visual test content. Key symbols: `text-anchor` values `start/middle/end` and baseline “none” sample, guide lines/circles. Dependencies/integration: verifies text-related attr parsing after dropping metadata blocks. Risks/study: text layout rendering differs by fonts; parser side should still preserve attrs.

### `sources/desktop/gtk/testsuite/svg/parser/text-align-01-b.svg`
- Purpose/role: original W3C text-anchor test input with descriptive metadata namespace. Key symbols: `<d:SVGTestCase>` plus visual body. Dependencies/integration: parser ignores metadata and keeps body for `.ref`. Risks/study: foreign namespace handling.

### `sources/desktop/gtk/testsuite/svg/parser/text-cjk.ref.svg`
- Purpose/role: golden for CJK vertical text parsing with language tags. Key symbols: `writing-mode='vertical-rl'`, `lang='zh'/'ja'`, font family `Noto Serif CJK`. Dependencies/integration: tests text attr preservation for international scripts. Risks/study: rendering/font availability not parser-validated.

### `sources/desktop/gtk/testsuite/svg/parser/text-cjk.svg`
- Purpose/role: source CJK text sample including misspelled labels (content only). Key symbols: vertical writing modes and language tags. Dependencies/integration: canonical whitespace/attr order in `.ref`. Risks/study: parser should be Unicode-safe.

### `sources/desktop/gtk/testsuite/svg/parser/text-fonts-02-t.errors`
- Purpose/role: expected ignored-element diagnostics for W3C descriptive section. Key symbols: ignored range `16.1 - 53.1`. Dependencies/integration: foreign namespace skip verification. Risks/study: line ranges are brittle.

### `sources/desktop/gtk/testsuite/svg/parser/text-fonts-02-t.ref.svg`
- Purpose/role: sanitized golden for font-weight numeric/keyword test content. Key symbols: weights `100..900`, `bold/normal/bolder/lighter`, colored cues. Dependencies/integration: parser preserves font attrs and hierarchy. Risks/study: font resolution differences are runtime, not parse.

### `sources/desktop/gtk/testsuite/svg/parser/text-fonts-02-t.svg`
- Purpose/role: original W3C font-weight test with metadata boilerplate. Key symbols: descriptive namespace subtree and test body. Dependencies/integration: metadata ignored, body retained to `.ref`. Risks/study: large XML comments/metadata resilience.

### `sources/desktop/gtk/testsuite/svg/parser/text-text-03-b.errors`
- Purpose/role: expected ignored-element diagnostics for W3C description block. Key symbols: ignored range `16.1 - 40.1`. Dependencies/integration: same parser behavior on foreign namespace elements. Risks/study: location drift.

### `sources/desktop/gtk/testsuite/svg/parser/text-text-03-b.ref.svg`
- Purpose/role: golden for text style/decorations parsing (plain/italic/bold/underline/line-through). Key symbols: various font styles and nested text lines in framed box. Dependencies/integration: validates text attr parsing and serialization with defs removed to relevant subset. Risks/study: layout differences due to font fallback not covered by parse diff.

### `sources/desktop/gtk/testsuite/svg/parser/text-text-03-b.svg`
- Purpose/role: original W3C text-decoration test with metadata and embedded font-face defs. Key symbols: multiple `<font-face>` definitions and decorated text samples. Dependencies/integration: parser ignores descriptive foreign blocks, keeps SVG content. Risks/study: large defs handling.

### `sources/desktop/gtk/testsuite/svg/parser/text-text-10-t.errors`
- Purpose/role: expected ignored-element diagnostics for W3C metadata block. Key symbols: ignored range `14.1 - 30.1`. Dependencies/integration: consistent foreign namespace filtering. Risks/study: line numbers may vary.

### `sources/desktop/gtk/testsuite/svg/parser/text-text-10-t.ref.svg`
- Purpose/role: golden for text transforms and many rotation angles. Key symbols: `rotate(...) translate(...)` combinations across positive/negative angles. Dependencies/integration: checks transform parser on text elements. Risks/study: transform matrix semantics renderer-side; parser must preserve token order.

### `sources/desktop/gtk/testsuite/svg/parser/text-text-10-t.svg`
- Purpose/role: original W3C rotated-text test input. Key symbols: many transformed text nodes and metadata section. Dependencies/integration: canonicalized into `.ref` with explicit commas/spaces in transforms. Risks/study: transform grammar tolerance.

### `sources/desktop/gtk/testsuite/svg/parser/text-vertical.ref.svg`
- Purpose/role: golden for vertical text plus gradients and tspans. Key symbols: `writing-mode` (`vertical-rl`/`vertical-lr`), gradient fill, mixed Japanese text in `<tspan>`. Dependencies/integration: tests vertical text attr preservation and nested text styling. Risks/study: Unicode + writing-mode rendering availability.

### `sources/desktop/gtk/testsuite/svg/parser/text-vertical.svg`
- Purpose/role: source vertical text sample with gradient defs and mixed scripts. Key symbols: compact color/opacity notation (`.5`, `#000000`). Dependencies/integration: canonicalized to explicit numeric formats in `.ref`. Risks/study: text shaping not parser-validated.

### `sources/desktop/gtk/testsuite/svg/parser/times.errors`
- Purpose/role: expected invalid begin/end diagnostics for unsupported `gpa:states(...).begin/.end` syntax. Key symbols: four errors on `a4` and `a5`. Dependencies/integration: timing grammar validator coverage. Risks/study: if grammar support expands, this file must change.

### `sources/desktop/gtk/testsuite/svg/parser/times.ref.svg`
- Purpose/role: golden for legal/illegal timing expressions in one file. Key symbols: valid syncbase refs (`a1.begin/end`, offsets), valid `StateChange(...)`, invalid forms dropped from last anims. Dependencies/integration: ensures parser keeps valid anims while sanitizing invalid begin/end. Risks/study: expression canonicalization complexity.

### `sources/desktop/gtk/testsuite/svg/parser/times.svg`
- Purpose/role: timing-expression source combining standard SMIL and GPA-like syntax. Key symbols: `a1..a5` animations with mixed begin/end forms. Dependencies/integration: drives both normalized output and expected errors. Risks/study: parser ambiguity between extension syntax families.

### `sources/desktop/gtk/testsuite/svg/parser/too-many-elements.errors`
- Purpose/role: expected limits-exceeded diagnostic for oversized input. Key symbols: `GTK_SVG_ERROR_LIMITS_EXCEEDED` with huge line span. Dependencies/integration: protects parser against pathological element counts. Risks/study: configured element limit changes require updating expectations.

### `sources/desktop/gtk/testsuite/svg/parser/too-many-elements.ref.svg.gz`
- Purpose/role: compressed golden output companion for limits test. Key symbols: `.ref.svg.gz` indicates compressed reference mode handled by harness flags (`.test` config elsewhere). Dependencies/integration: `test-svg-parser.c` supports gzip read/write via converter APIs. Risks/study: compression/decompression paths and binary diff tooling must remain stable.

