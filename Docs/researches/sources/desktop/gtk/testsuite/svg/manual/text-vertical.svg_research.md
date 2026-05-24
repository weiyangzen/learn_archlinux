# Research: sources/desktop/gtk/testsuite/svg/manual/text-vertical.svg

Source group: `group-010791-93ceabe2a814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/svg/manual/text-cjk.svg`

**Purpose**
- Manual SVG conformance test for language-sensitive CJK glyph rendering.
- Verifies that the same ideograph (`骨`) is rendered with different regional variants when `lang="zh"` vs `lang="ja"` is set.

**Important symbols / configuration**
- Root SVG: `128x128`, `viewBox="0 0 128 128"`, `version="2.0"`.
- Embedded test metadata via `d:SVGTestCase` (W3C testsuite description namespace), including pass criteria.
- Two key text nodes:
  - `lang="zh"` + `writing-mode="vertical-rl"` at `(32,10)`.
  - `lang="ja"` + `writing-mode="vertical-rl"` at `(96,10)`.
- Font choices:
  - CJK glyphs: `font-family="Noto Sans CJK"`.
  - Labels: `font-family="SVGFreeSansASCII,sans-serif"`.

**Dependencies**
- Rendering engine support for:
  - `lang`-based glyph selection (font shaping/localization behavior).
  - Vertical writing mode (`writing-mode="vertical-rl"`).
- Runtime font availability (`Noto Sans CJK`, optionally `SVGFreeSansASCII` fallback path).

**Integration role**
- Part of GTK SVG **manual** testsuite: expected to be visually inspected, not auto-asserted.
- Exercises text stack behavior where language tagging affects glyph form selection.

**Risks / fragility**
- Heavily environment-dependent on installed fonts and fontconfig fallback.
- Pass/fail wording is visual and subjective (manual interpretation).
- Label typos (“Chineese”, “Japaneese”) could confuse search/report tooling but do not affect render semantics.

**Study notes**
- Good minimal case for reproducing locale-sensitive ideograph differences.
- Useful for debugging regressions in shaping pipeline: language tagging, script itemization, and vertical layout.

---

### FILE: `sources/desktop/gtk/testsuite/svg/manual/text-vertical.svg`

**Purpose**
- Manual test for vertical text rendering, mixed-script spans, gradient fills, and opacity.
- Checks both `vertical-rl` and `vertical-lr` behavior plus span-level style overrides.

**Important symbols / configuration**
- `linearGradient id="gr"` from red to blue, reused as `fill="url(#gr)"`.
- Left text block:
  - `writing-mode="vertical-rl"`, CJK base font, includes ASCII `tspan` (`Alpha`) and black override `tspan` (`私は車`).
- Center text:
  - `"Hello"` with `fill-opacity=".5"` and `text-anchor="middle"` (expected semi-transparent).
- Right text block:
  - `writing-mode="vertical-lr"` mirroring left, with `tspan` label `Beta`.
- Same compact canvas (`128x128`) and `d:SVGTestCase` metadata pattern.

**Dependencies**
- SVG engine support for:
  - Vertical writing modes (`vertical-rl`, `vertical-lr`).
  - `<tspan>` inheritance/overrides (font and fill changes).
  - Paint servers (`linearGradient` URL references).
  - Fill opacity compositing.
- Font availability for CJK and ASCII families.

**Integration role**
- Manual visual regression target for GTK SVG text layout/painting behavior.
- Complements language-variant test by focusing on layout direction and style layering.

**Risks / fragility**
- Visual results depend on font metrics and glyph availability; substitutions may shift appearance/readability.
- Manual criteria include qualitative terms (“readable”, “same gradient”), which can vary by reviewer.
- Tight 128x128 canvas increases clipping/overlap sensitivity across renderers.

**Study notes**
- Useful to isolate whether failures come from layout direction, paint application, or tspan-level overrides.
- The mixed black `tspan` inside gradient-filled parent is a clear check of attribute override precedence.

