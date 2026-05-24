# Research: sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-insensitive-dark@2.png

Source group: `group-010619-ba013d6d3e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/theme/Default/assets/bullet-symbolic.svg`
Purpose: symbolic bullet glyph; key config: `14x14` SVG with single circular `path d`; deps/integration: loaded by GTK theme CSS for list/radio-like indicators; risks/study: no metadata/comments, so semantic use depends on filename conventions.

### `sources/desktop/gtk/gtk/theme/Default/assets/check-symbolic.svg`
Purpose: symbolic checkmark glyph; key config: `14x14` SVG, one path for the tick shape; deps/integration: used by themed checked states; risks/study: hardcoded geometry only, color comes from symbolic rendering context.

### `sources/desktop/gtk/gtk/theme/Default/assets/dash-symbolic.svg`
Purpose: symbolic dash/minus glyph; key config: `14x14` SVG with rounded horizontal mark path; deps/integration: likely tri-state/indeterminate controls; risks/study: no explicit stroke/fill attributes in snippet.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-bullet-symbolic.svg`
Purpose: high-contrast bullet variant; key config: `14x14` SVG, smaller/tighter circle than default bullet; deps/integration: selected in HC theme mode; risks/study: visual contrast behavior depends on runtime symbolic recoloring.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-check-symbolic.svg`
Purpose: high-contrast checkmark variant; key config: `14x14` SVG path with larger-extents tick; deps/integration: HC checked-state indicator; risks/study: no fallback mapping shown here.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-dash-symbolic.svg`
Purpose: high-contrast dash variant; key config: `14x14` SVG, centered rounded minus bar; deps/integration: HC indeterminate-state indicator; risks/study: correctness tied to filename-to-style binding in GTK theme files.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-active-dark.png`
Purpose: HC horizontal slider asset (`marks above`, `active`, `dark`); key config: indexed PNG exported by Inkscape; deps/integration: referenced by GTK scale styling per state; risks/study: palette-based asset can band on scaling.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-active-dark@2.png`
Purpose: HiDPI (`@2`) counterpart of previous file; key config: indexed PNG, doubled resolution; deps/integration: retina/scale-factor resource selection; risks/study: base and `@2` must stay visually synchronized.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-active.png`
Purpose: HC horizontal slider (`marks above`, `active`, non-dark); key config: indexed PNG palette; deps/integration: active state when not in dark variant; risks/study: state mismatch possible if CSS mapping incomplete.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-active@2.png`
Purpose: HiDPI variant of active non-dark HC above-marks slider; key config: indexed `@2` PNG; deps/integration: GTK chooses by scale factor; risks/study: duplication increases maintenance surface.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-dark.png`
Purpose: HC horizontal slider (`marks above`, default/dark); key config: indexed PNG; deps/integration: base dark-state track/knob art; risks/study: semantic “dark” vs “active-dark” must be validated in CSS.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-dark@2.png`
Purpose: HiDPI dark base above-marks HC slider; key config: indexed `@2` PNG; deps/integration: scale-factor resource pair; risks/study: visual drift risk across DPI variants.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-hover-dark.png`
Purpose: HC horizontal slider (`marks above`, `hover`, `dark`); key config: indexed PNG; deps/integration: hover interaction state asset; risks/study: hover affordance quality depends on subtle palette differences.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-hover-dark@2.png`
Purpose: HiDPI hover-dark above-marks HC slider; key config: indexed `@2`; deps/integration: selected on high pixel density; risks/study: verify same perceived hover delta as 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-hover.png`
Purpose: HC horizontal slider (`marks above`, `hover`, non-dark); key config: indexed PNG; deps/integration: hover in light/regular HC branch; risks/study: naming-only state semantics.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-hover@2.png`
Purpose: HiDPI version of above-hover HC slider; key config: indexed `@2`; deps/integration: paired high-scale asset; risks/study: pair consistency checks needed.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-insensitive-dark.png`
Purpose: HC horizontal slider (`marks above`, insensitive/disabled, dark); key config: indexed PNG muted palette; deps/integration: disabled control appearance; risks/study: accessibility contrast in disabled state.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-insensitive-dark@2.png`
Purpose: HiDPI disabled-dark above-marks HC slider; key config: indexed `@2`; deps/integration: disabled + high scale; risks/study: ensure disabled cues remain legible at 2x.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-insensitive.png`
Purpose: HC horizontal slider (`marks above`, insensitive non-dark); key config: indexed PNG; deps/integration: disabled state in non-dark branch; risks/study: easy to misbind with dark variant.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above-insensitive@2.png`
Purpose: HiDPI counterpart for insensitive non-dark above-marks HC slider; key config: indexed `@2`; deps/integration: retina disabled asset; risks/study: requires parallel updates with 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above.png`
Purpose: HC horizontal slider (`marks above`, base/non-state-suffixed); key config: indexed PNG; deps/integration: default above-marks art; risks/study: “base” semantic inferred from filename only.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-above@2.png`
Purpose: HiDPI base above-marks HC slider; key config: indexed `@2` PNG; deps/integration: high-density default art; risks/study: pair maintenance.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-active-dark.png`
Purpose: HC horizontal slider (`marks below`, active dark); key config: indexed PNG; deps/integration: when tick marks are below track; risks/study: above/below mixups are common.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-active-dark@2.png`
Purpose: HiDPI variant of below-active-dark HC slider; key config: indexed `@2`; deps/integration: scale-factor selector; risks/study: doubled resource count increases QA matrix.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-active.png`
Purpose: HC horizontal slider (`below`, active); key config: indexed PNG; deps/integration: active light/non-dark branch; risks/study: branch behavior depends on GTK style classes.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-active@2.png`
Purpose: HiDPI below-active HC slider; key config: indexed `@2`; deps/integration: high-density active asset; risks/study: check anti-alias consistency vs 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-dark.png`
Purpose: HC horizontal slider (`below`, dark base); key config: indexed PNG; deps/integration: dark default with marks below; risks/study: similar naming to active-dark may confuse.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-dark@2.png`
Purpose: HiDPI below-dark HC slider; key config: indexed `@2`; deps/integration: 2x dark default; risks/study: keep palette intent aligned with 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-hover-dark.png`
Purpose: HC horizontal slider (`below`, hover dark); key config: indexed PNG; deps/integration: dark hover state with marks below; risks/study: subtle hover changes may be hard to verify.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-hover-dark@2.png`
Purpose: HiDPI below-hover-dark HC slider; key config: indexed `@2`; deps/integration: retina hover-dark; risks/study: hover delta parity across DPI.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-hover.png`
Purpose: HC horizontal slider (`below`, hover); key config: indexed PNG; deps/integration: non-dark hover below-mark state; risks/study: ensure correct fallback if dark mode toggles.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-hover@2.png`
Purpose: HiDPI below-hover HC slider; key config: indexed `@2`; deps/integration: 2x hover asset; risks/study: regression risk from manual export updates.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-insensitive-dark.png`
Purpose: HC horizontal slider (`below`, insensitive dark); key config: indexed PNG; deps/integration: disabled dark + below marks; risks/study: disabled contrast/accessibility checks needed.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-insensitive-dark@2.png`
Purpose: HiDPI below-insensitive-dark HC slider; key config: indexed `@2`; deps/integration: 2x disabled dark asset; risks/study: state explosion impacts maintainability.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-insensitive.png`
Purpose: HC horizontal slider (`below`, insensitive); key config: indexed PNG; deps/integration: disabled non-dark state; risks/study: verify mapping with GTK `:insensitive`.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below-insensitive@2.png`
Purpose: HiDPI below-insensitive HC slider; key config: indexed `@2`; deps/integration: high-density disabled state; risks/study: audit if both 1x/2x are used in CI screenshots.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below.png`
Purpose: HC horizontal slider (`below`, base); key config: indexed PNG; deps/integration: default below-mark art; risks/study: base-state precedence in CSS should be checked.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-horz-scale-has-marks-below@2.png`
Purpose: HiDPI base below-mark HC slider; key config: indexed `@2`; deps/integration: retina default below asset; risks/study: maintain pair consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-active-dark.png`
Purpose: HC vertical slider (`marks above`, active dark); key config: indexed PNG; deps/integration: vertical scale widget styling; risks/study: “above” on vertical axes may be semantic/coordinate-sensitive.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-active-dark@2.png`
Purpose: HiDPI vertical above-active-dark HC slider; key config: indexed `@2`; deps/integration: 2x vertical active dark; risks/study: orientation-specific aliasing differences.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-active.png`
Purpose: HC vertical slider (`above`, active); key config: indexed PNG; deps/integration: non-dark active vertical state; risks/study: ensure orientation-specific assets are not substituted by horizontal ones.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-active@2.png`
Purpose: HiDPI vertical above-active HC slider; key config: indexed `@2`; deps/integration: retina active vertical; risks/study: 1x/2x alignment.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-dark.png`
Purpose: HC vertical slider (`above`, dark base); key config: indexed PNG; deps/integration: dark default vertical; risks/study: state naming ambiguity similar to horizontal set.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-dark@2.png`
Purpose: HiDPI vertical above-dark HC slider; key config: indexed `@2`; deps/integration: high-density dark vertical; risks/study: keep with corresponding light/non-dark variant.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-hover-dark.png`
Purpose: HC vertical slider (`above`, hover dark); key config: indexed PNG; deps/integration: dark hover vertical interaction; risks/study: hover visibility in HC should be validated by UI tests.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-hover-dark@2.png`
Purpose: HiDPI vertical above-hover-dark HC slider; key config: indexed `@2`; deps/integration: 2x hover-dark vertical; risks/study: verify no color quantization artifacts.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-hover.png`
Purpose: HC vertical slider (`above`, hover); key config: indexed PNG; deps/integration: hover non-dark vertical; risks/study: stylesheet resolution order.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-hover@2.png`
Purpose: HiDPI vertical above-hover HC slider; key config: indexed `@2`; deps/integration: high-density hover vertical; risks/study: 1x/2x tone differences.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-insensitive-dark.png`
Purpose: HC vertical slider (`above`, insensitive dark); key config: indexed PNG; deps/integration: disabled dark vertical; risks/study: HC disabled contrast.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-insensitive-dark@2.png`
Purpose: HiDPI version of above-insensitive-dark vertical HC slider; key config: indexed `@2`; deps/integration: scale-aware disabled dark state; risks/study: duplication overhead.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-insensitive.png`
Purpose: HC vertical slider (`above`, insensitive); key config: indexed PNG; deps/integration: disabled non-dark vertical; risks/study: mapping accuracy with GTK insensitive pseudo-class.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above-insensitive@2.png`
Purpose: HiDPI vertical above-insensitive HC slider; key config: indexed `@2`; deps/integration: retina disabled vertical; risks/study: maintain exact paired variants.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above.png`
Purpose: HC vertical slider (`above`, base); key config: indexed PNG; deps/integration: default vertical above-mark art; risks/study: no explicit semantic tags inside file.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-above@2.png`
Purpose: HiDPI base vertical above-mark HC slider; key config: indexed `@2`; deps/integration: high-density default; risks/study: possible stale asset if only 1x edited.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-active-dark.png`
Purpose: HC vertical slider (`below`, active dark); key config: indexed PNG; deps/integration: active dark vertical with below marks; risks/study: above/below orientation semantics require runtime validation.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-active-dark@2.png`
Purpose: HiDPI vertical below-active-dark HC slider; key config: indexed `@2`; deps/integration: 2x active dark vertical; risks/study: maintainability due many near-duplicates.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-active.png`
Purpose: HC vertical slider (`below`, active); key config: indexed PNG; deps/integration: non-dark active below state; risks/study: visual mismatch with above family.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-active@2.png`
Purpose: HiDPI vertical below-active HC slider; key config: indexed `@2`; deps/integration: high-density active below; risks/study: pair parity checks.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-dark.png`
Purpose: HC vertical slider (`below`, dark base); key config: indexed PNG; deps/integration: default dark below vertical state; risks/study: hard to infer exact visual delta without raster preview.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-dark@2.png`
Purpose: HiDPI vertical below-dark HC slider; key config: indexed `@2`; deps/integration: retina dark below vertical; risks/study: color quantization consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-hover-dark.png`
Purpose: HC vertical slider (`below`, hover dark); key config: indexed PNG; deps/integration: hover-dark below vertical interaction; risks/study: hover cues may be subtle in HC palettes.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-hover-dark@2.png`
Purpose: HiDPI vertical below-hover-dark HC slider; key config: indexed `@2`; deps/integration: high-density hover-dark below; risks/study: drift between resolutions.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-hover.png`
Purpose: HC vertical slider (`below`, hover); key config: indexed PNG; deps/integration: non-dark hover below vertical; risks/study: stylesheet precedence ambiguity.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-hover@2.png`
Purpose: HiDPI vertical below-hover HC slider; key config: indexed `@2`; deps/integration: 2x hover below vertical; risks/study: QA burden.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-insensitive-dark.png`
Purpose: HC vertical slider (`below`, insensitive dark); key config: indexed PNG; deps/integration: disabled dark below vertical; risks/study: disabled HC contrast.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-insensitive-dark@2.png`
Purpose: HiDPI vertical below-insensitive-dark HC slider; key config: indexed `@2`; deps/integration: high-density disabled dark vertical; risks/study: duplicated-state maintenance.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-insensitive.png`
Purpose: HC vertical slider (`below`, insensitive); key config: indexed PNG; deps/integration: disabled non-dark below vertical; risks/study: mapping with insensitive pseudo-state.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below-insensitive@2.png`
Purpose: HiDPI vertical below-insensitive HC slider; key config: indexed `@2`; deps/integration: 2x disabled below vertical; risks/study: stale variant risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below.png`
Purpose: HC vertical slider (`below`, base); key config: indexed PNG; deps/integration: default below vertical art; risks/study: no explicit version metadata beyond Inkscape tag.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-slider-vert-scale-has-marks-below@2.png`
Purpose: HiDPI base below vertical HC slider; key config: indexed `@2`; deps/integration: retina default below vertical; risks/study: large combinatorial asset set.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-active-dark.png`
Purpose: HC text-selection end handle (`active`, dark); key config: RGBA PNG (`IHDR` color type 6); deps/integration: selection handle rendering in text widgets; risks/study: alpha-edged assets can halo on non-matching backgrounds.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-active-dark@2.png`
Purpose: HiDPI active-dark end handle; key config: indexed/optimized PNG with doubled dimensions; deps/integration: retina selection handles; risks/study: 1x/2x handle alignment critical for pointer accuracy.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-active.png`
Purpose: HC text-selection end handle active (non-dark); key config: indexed PNG; deps/integration: active handle in non-dark branch; risks/study: tone contrast vs selected text background.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-active@2.png`
Purpose: HiDPI active end handle; key config: indexed `@2`; deps/integration: high-scale active handle; risks/study: hit-area perceptual mismatch if only visual size changes.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-dark.png`
Purpose: HC text-selection end handle dark base; key config: indexed PNG; deps/integration: non-active dark handle state; risks/study: ambiguous state transitions without CSS review.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-dark@2.png`
Purpose: HiDPI dark base end handle; key config: indexed `@2`; deps/integration: retina dark handle default; risks/study: stale pair risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-hover-dark.png`
Purpose: HC text-selection end handle hover dark; key config: indexed PNG; deps/integration: pointer-hover feedback for handle; risks/study: tiny handle makes hover differentiation delicate.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-hover-dark@2.png`
Purpose: HiDPI hover-dark end handle; key config: indexed `@2`; deps/integration: 2x hover handle; risks/study: verify hover state timing/selection in GTK.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-hover.png`
Purpose: HC text-selection end handle hover; key config: indexed PNG; deps/integration: non-dark hover handle; risks/study: color-only hover differences may fail accessibility.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end-hover@2.png`
Purpose: HiDPI hover end handle; key config: indexed `@2`; deps/integration: retina hover asset; risks/study: edge crispness consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end.png`
Purpose: HC text-selection end handle base; key config: RGBA PNG; deps/integration: default end-handle icon; risks/study: verify fallback path when active/hover variants absent.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-end@2.png`
Purpose: HiDPI base end handle; key config: indexed/optimized `@2` PNG; deps/integration: high-density default handle; risks/study: consistent anchor point with 1x needed.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-active-dark.png`
Purpose: HC text-selection start handle active dark; key config: RGBA PNG; deps/integration: start-handle active state; risks/study: start/end asymmetry must be intentional.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-active-dark@2.png`
Purpose: HiDPI start-handle active-dark; key config: RGBA/complex PNG `@2`; deps/integration: retina active start handle; risks/study: large binary suggests richer gradients, harder to diff-review.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-active.png`
Purpose: HC text-selection start handle active; key config: indexed PNG; deps/integration: non-dark active start handle; risks/study: state consistency with end handle family.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-active@2.png`
Purpose: HiDPI active start handle; key config: indexed `@2`; deps/integration: scale-aware start handle; risks/study: precision of tip/anchor on touch selection.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-dark.png`
Purpose: HC text-selection start handle dark base; key config: RGBA PNG; deps/integration: default dark start handle; risks/study: anti-aliased borders may differ by compositor.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-dark@2.png`
Purpose: HiDPI dark start handle; key config: indexed `@2`; deps/integration: retina default start handle dark; risks/study: maintain pair parity.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-hover-dark.png`
Purpose: HC text-selection start handle hover dark; key config: RGBA PNG; deps/integration: hover affordance for start handle; risks/study: tiny-state visuals are hard to test visually at code-review level.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-hover-dark@2.png`
Purpose: HiDPI hover-dark start handle; key config: indexed `@2`; deps/integration: 2x hover-dark start handle; risks/study: verify with real DPI scaling.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-hover.png`
Purpose: HC text-selection start handle hover; key config: RGBA PNG; deps/integration: non-dark hover start handle; risks/study: hover/active/base mapping needs CSS confirmation.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start-hover@2.png`
Purpose: HiDPI hover start handle; key config: indexed `@2`; deps/integration: retina hover start asset; risks/study: regressions likely if only one branch updated.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start.png`
Purpose: HC text-selection start handle base; key config: RGBA PNG; deps/integration: default start handle; risks/study: ensure start/end orientation matches locale/directionality expectations.

### `sources/desktop/gtk/gtk/theme/Default/assets/hc-text-select-start@2.png`
Purpose: HiDPI base start handle; key config: RGBA/complex `@2`; deps/integration: high-density default; risks/study: heavy binary assets are hard to maintain without source vectors.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-active-dark.png`
Purpose: non-HC horizontal slider above-marks active-dark; key config: indexed PNG; deps/integration: default theme dark active state; risks/study: HC and non-HC trees can diverge unintentionally.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-active-dark@2.png`
Purpose: HiDPI non-HC above active-dark; key config: indexed `@2`; deps/integration: retina active-dark; risks/study: synchronize with 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-active.png`
Purpose: non-HC above active slider; key config: indexed PNG; deps/integration: active non-dark horizontal above marks; risks/study: naming-driven state mapping.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-active@2.png`
Purpose: HiDPI non-HC above active; key config: indexed `@2`; deps/integration: high-density active state; risks/study: asset drift.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-dark.png`
Purpose: non-HC above dark base slider; key config: indexed PNG; deps/integration: dark default horizontal above marks; risks/study: dark vs active-dark differentiation should be validated.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-dark@2.png`
Purpose: HiDPI non-HC above dark base; key config: indexed `@2`; deps/integration: retina dark base; risks/study: tone consistency across DPI.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-hover-dark.png`
Purpose: non-HC above hover-dark slider; key config: indexed PNG; deps/integration: pointer hover in dark mode; risks/study: hover signal may be too subtle.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-hover-dark@2.png`
Purpose: HiDPI above hover-dark; key config: indexed `@2`; deps/integration: 2x hover-dark; risks/study: test with real scale-factor selection.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-hover.png`
Purpose: non-HC above hover slider; key config: indexed PNG; deps/integration: hover in non-dark branch; risks/study: easy to miswire with active asset.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-hover@2.png`
Purpose: HiDPI above hover non-HC; key config: indexed `@2`; deps/integration: retina hover; risks/study: pair maintenance.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-insensitive-dark.png`
Purpose: non-HC above insensitive-dark slider; key config: indexed PNG; deps/integration: disabled dark control visuals; risks/study: disabled contrast.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-insensitive-dark@2.png`
Purpose: HiDPI above insensitive-dark; key config: indexed `@2`; deps/integration: 2x disabled dark; risks/study: stale variant risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-insensitive.png`
Purpose: non-HC above insensitive slider; key config: indexed PNG; deps/integration: disabled non-dark; risks/study: pseudo-class mapping dependency.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above-insensitive@2.png`
Purpose: HiDPI above insensitive; key config: indexed `@2`; deps/integration: 2x disabled non-dark; risks/study: duplicated QA paths.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above.png`
Purpose: non-HC above base slider; key config: indexed PNG; deps/integration: default horizontal above marks; risks/study: base-state assumptions from filename only.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-above@2.png`
Purpose: HiDPI above base slider; key config: indexed `@2`; deps/integration: high-density default; risks/study: pair parity.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-active-dark.png`
Purpose: non-HC below active-dark slider; key config: indexed PNG; deps/integration: horizontal below marks active dark; risks/study: above/below branch mix risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-active-dark@2.png`
Purpose: HiDPI below active-dark; key config: indexed `@2`; deps/integration: retina active-dark; risks/study: synchronization overhead.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-active.png`
Purpose: non-HC below active slider; key config: indexed PNG; deps/integration: active non-dark below; risks/study: verify state matrix completeness.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-active@2.png`
Purpose: HiDPI below active; key config: indexed `@2`; deps/integration: high-density active below; risks/study: aliasing differences.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-dark.png`
Purpose: non-HC below dark base slider; key config: indexed PNG; deps/integration: dark default below; risks/study: confusion with hover/active-dark assets.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-dark@2.png`
Purpose: HiDPI below dark base; key config: indexed `@2`; deps/integration: 2x dark default; risks/study: maintenance duplication.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-hover-dark.png`
Purpose: non-HC below hover-dark slider; key config: indexed PNG; deps/integration: dark hover below; risks/study: hover visual separation.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-hover-dark@2.png`
Purpose: HiDPI below hover-dark; key config: indexed `@2`; deps/integration: high-density hover-dark; risks/study: state drift between scales.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-hover.png`
Purpose: non-HC below hover slider; key config: indexed PNG; deps/integration: hover non-dark below; risks/study: subtle palette deltas.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-hover@2.png`
Purpose: HiDPI below hover; key config: indexed `@2`; deps/integration: retina hover below; risks/study: duplicated artifact risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-insensitive-dark.png`
Purpose: non-HC below insensitive-dark slider; key config: indexed PNG; deps/integration: disabled dark below; risks/study: accessibility contrast in disabled dark state.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-insensitive-dark@2.png`
Purpose: HiDPI below insensitive-dark; key config: indexed `@2`; deps/integration: 2x disabled dark below; risks/study: pair mismatch risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-insensitive.png`
Purpose: non-HC below insensitive slider; key config: indexed PNG; deps/integration: disabled non-dark below; risks/study: ensure consistent disabled language across widgets.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below-insensitive@2.png`
Purpose: HiDPI below insensitive; key config: indexed `@2`; deps/integration: retina disabled below; risks/study: QA complexity.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below.png`
Purpose: non-HC below base slider; key config: indexed PNG; deps/integration: default below-mark horizontal art; risks/study: no embedded semantic metadata.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-horz-scale-has-marks-below@2.png`
Purpose: HiDPI below base slider; key config: indexed `@2`; deps/integration: high-density default below; risks/study: consistency with base.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-active-dark.png`
Purpose: non-HC vertical above active-dark slider; key config: indexed PNG; deps/integration: vertical active dark above marks; risks/study: orientation-specific mapping errors.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-active-dark@2.png`
Purpose: HiDPI vertical above active-dark; key config: indexed `@2`; deps/integration: 2x active-dark vertical; risks/study: DPI parity.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-active.png`
Purpose: non-HC vertical above active slider; key config: indexed PNG; deps/integration: active non-dark vertical above; risks/study: easy confusion with horizontal assets.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-active@2.png`
Purpose: HiDPI vertical above active; key config: indexed `@2`; deps/integration: retina active vertical; risks/study: synchronized updates needed.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-dark.png`
Purpose: non-HC vertical above dark base; key config: indexed PNG; deps/integration: dark default vertical above marks; risks/study: dark/base state overlap.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-dark@2.png`
Purpose: HiDPI vertical above dark base; key config: indexed `@2`; deps/integration: 2x dark base vertical; risks/study: palette drift.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-hover-dark.png`
Purpose: non-HC vertical above hover-dark; key config: indexed PNG; deps/integration: dark hover vertical above; risks/study: hover detectability.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-hover-dark@2.png`
Purpose: HiDPI vertical above hover-dark; key config: indexed `@2`; deps/integration: retina hover-dark vertical; risks/study: 1x/2x hover consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-hover.png`
Purpose: non-HC vertical above hover; key config: indexed PNG; deps/integration: non-dark hover vertical above; risks/study: state routing via CSS.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-hover@2.png`
Purpose: HiDPI vertical above hover; key config: indexed `@2`; deps/integration: high-density hover vertical; risks/study: manual export sync.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-insensitive-dark.png`
Purpose: non-HC vertical above insensitive-dark; key config: indexed PNG; deps/integration: disabled dark vertical above; risks/study: disabled contrast.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-insensitive-dark@2.png`
Purpose: HiDPI vertical above insensitive-dark; key config: indexed `@2`; deps/integration: retina disabled dark vertical; risks/study: variant explosion.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-insensitive.png`
Purpose: non-HC vertical above insensitive; key config: indexed PNG; deps/integration: disabled non-dark vertical above; risks/study: semantic consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above-insensitive@2.png`
Purpose: HiDPI vertical above insensitive; key config: indexed `@2`; deps/integration: 2x disabled non-dark; risks/study: stale resource risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above.png`
Purpose: non-HC vertical above base; key config: indexed PNG; deps/integration: default vertical above marks art; risks/study: no explicit version/source linkage.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-above@2.png`
Purpose: HiDPI vertical above base; key config: indexed `@2`; deps/integration: high-density default vertical; risks/study: pair consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-active-dark.png`
Purpose: non-HC vertical below active-dark; key config: indexed PNG; deps/integration: active dark vertical below marks; risks/study: branch confusion with above set.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-active-dark@2.png`
Purpose: HiDPI vertical below active-dark; key config: indexed `@2`; deps/integration: retina active-dark below vertical; risks/study: maintenance duplication.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-active.png`
Purpose: non-HC vertical below active; key config: indexed PNG; deps/integration: active non-dark vertical below; risks/study: naming-only semantics.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-active@2.png`
Purpose: HiDPI vertical below active; key config: indexed `@2`; deps/integration: high-density active below vertical; risks/study: rendering parity.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-dark.png`
Purpose: non-HC vertical below dark base; key config: indexed PNG; deps/integration: dark default below vertical; risks/study: state disambiguation with active-dark.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-dark@2.png`
Purpose: HiDPI vertical below dark base; key config: indexed `@2`; deps/integration: 2x dark below vertical; risks/study: palette consistency.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-hover-dark.png`
Purpose: non-HC vertical below hover-dark; key config: indexed PNG; deps/integration: dark hover vertical below; risks/study: hover clarity.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-hover-dark@2.png`
Purpose: HiDPI vertical below hover-dark; key config: indexed `@2`; deps/integration: retina hover-dark below vertical; risks/study: sync burden.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-hover.png`
Purpose: non-HC vertical below hover; key config: indexed PNG; deps/integration: hover non-dark vertical below; risks/study: subtle visual delta.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-hover@2.png`
Purpose: HiDPI vertical below hover; key config: indexed `@2`; deps/integration: high-density hover below vertical; risks/study: QA coverage.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-insensitive-dark.png`
Purpose: non-HC vertical below insensitive-dark; key config: indexed PNG; deps/integration: disabled dark vertical below; risks/study: accessibility/contrast validation.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-insensitive-dark@2.png`
Purpose: HiDPI vertical below insensitive-dark; key config: indexed `@2`; deps/integration: retina disabled dark below; risks/study: pair drift.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-insensitive.png`
Purpose: non-HC vertical below insensitive; key config: indexed PNG; deps/integration: disabled non-dark below; risks/study: disabled-state uniformity across widgets.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below-insensitive@2.png`
Purpose: HiDPI vertical below insensitive; key config: indexed `@2`; deps/integration: 2x disabled below; risks/study: stale variant risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below.png`
Purpose: non-HC vertical below base; key config: indexed PNG; deps/integration: default vertical below marks; risks/study: inferred semantics only.

### `sources/desktop/gtk/gtk/theme/Default/assets/slider-vert-scale-has-marks-below@2.png`
Purpose: HiDPI vertical below base; key config: indexed `@2`; deps/integration: high-density default below vertical; risks/study: maintenance scale.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-active-dark.png`
Purpose: default (non-HC) text-selection end handle active dark; key config: RGBA PNG; deps/integration: text selection handle UI; risks/study: alpha compositing artifacts possible.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-active-dark@2.png`
Purpose: HiDPI end handle active dark; key config: indexed/optimized `@2`; deps/integration: retina text-handle; risks/study: anchor-point consistency with 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-active.png`
Purpose: non-HC end handle active; key config: indexed PNG; deps/integration: active handle in regular palette; risks/study: relation to dark variant depends on theme mode switch.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-active@2.png`
Purpose: HiDPI non-HC active end handle; key config: indexed `@2`; deps/integration: high-scale active handle; risks/study: per-DPI mismatch risk.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-dark.png`
Purpose: non-HC end handle dark base; key config: indexed PNG; deps/integration: default dark handle; risks/study: ambiguous if used in inactive or normal state without CSS context.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-dark@2.png`
Purpose: HiDPI dark base end handle; key config: indexed `@2`; deps/integration: retina dark base; risks/study: variant parity.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-hover-dark.png`
Purpose: non-HC end handle hover dark; key config: indexed PNG; deps/integration: hover feedback in dark branch; risks/study: minute handle changes hard to inspect from binary diff.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-hover-dark@2.png`
Purpose: HiDPI hover-dark end handle; key config: indexed `@2`; deps/integration: 2x hover handle; risks/study: must remain visually aligned with cursor hotspot.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-hover.png`
Purpose: non-HC end handle hover; key config: RGBA PNG; deps/integration: hover in regular palette; risks/study: hover and active distinction should be verified in runtime.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end-hover@2.png`
Purpose: HiDPI end handle hover; key config: indexed `@2`; deps/integration: high-density hover; risks/study: color quantization differences vs 1x.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end.png`
Purpose: non-HC end handle base; key config: RGBA PNG; deps/integration: default selection end grip; risks/study: fallback precedence with state-specific files.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-end@2.png`
Purpose: HiDPI base end handle; key config: indexed `@2`; deps/integration: retina default end-handle; risks/study: source-of-truth unclear (likely external design source).

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-active-dark.png`
Purpose: non-HC start handle active dark; key config: RGBA PNG; deps/integration: active selection start grip dark mode; risks/study: start/end directional correctness.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-active-dark@2.png`
Purpose: HiDPI start handle active dark; key config: RGBA `@2`; deps/integration: high-density active start handle; risks/study: larger binary hints complex shading, difficult hand edits.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-active.png`
Purpose: non-HC start handle active; key config: RGBA PNG; deps/integration: active start handle regular mode; risks/study: keep parity with end handle set.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-active@2.png`
Purpose: HiDPI start handle active; key config: indexed `@2`; deps/integration: retina active start; risks/study: pair drift.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-dark.png`
Purpose: non-HC start handle dark base; key config: RGBA PNG; deps/integration: default dark start handle; risks/study: antialiasing vs background.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-dark@2.png`
Purpose: HiDPI start handle dark base; key config: indexed `@2`; deps/integration: 2x dark start handle; risks/study: ensure shape scaling remains pixel-crisp.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-hover-dark.png`
Purpose: non-HC start handle hover dark; key config: RGBA PNG; deps/integration: hover feedback for start handle dark; risks/study: state transitions should be tested.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-hover-dark@2.png`
Purpose: HiDPI start handle hover dark; key config: indexed `@2`; deps/integration: high-density hover dark start; risks/study: mapping accuracy among many similarly named files.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-hover.png`
Purpose: non-HC start handle hover; key config: RGBA PNG; deps/integration: hover start handle regular mode; risks/study: subtle hover contrast.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start-hover@2.png`
Purpose: HiDPI start handle hover; key config: indexed `@2`; deps/integration: retina hover start; risks/study: 1x/2x synchronization.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start.png`
Purpose: non-HC start handle base; key config: RGBA PNG; deps/integration: default selection start grip; risks/study: base/active/hover precedence depends on GTK style rules.

### `sources/desktop/gtk/gtk/theme/Default/assets/text-select-start@2.png`
Purpose: HiDPI start handle base; key config: RGBA `@2`; deps/integration: high-density default start handle; risks/study: maintainability and diffability of raster-only assets.

**Cross-file study notes (applies to this whole group):**
- Primary dependency is GTK theme CSS/resource name resolution; filenames encode state (`active`, `hover`, `insensitive`), contrast branch (`hc`), orientation (`horz`/`vert`), mark position (`above`/`below`), and DPI (`@2`).
- Most slider assets are indexed-color PNGs with Inkscape metadata, suggesting export pipeline from source artwork; text-handle assets include RGBA files for alpha edges.
- Biggest risk is combinatorial drift: many near-duplicate assets across state/mode/DPI can get out of sync. A manifest-driven visual regression check is recommended.

