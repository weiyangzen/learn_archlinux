# Research: sources/desktop/gtk/testsuite/svg/renderer/text-dominant-baseline-01.errors

Source group: `group-010797-b70816a0512b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/svg/renderer/symbol.svg`
- **Purpose:** SVG renderer testcase for `<symbol>` + `<use>` behavior, including symbol viewBox scaling and embedded raster `<image>` data URI.
- **Important symbols/config:**
  - `symbol#imageRef1` with `viewBox='0 0 1000 1000'` and `preserveAspectRatio='none'`.
  - `symbol#drawRects` builds a 2x2 checker via `<rect>` fills.
  - `g#useNdraw` places two `<use>` instances: one image-backed, one vector-backed.
- **Dependencies/integration:** Consumed by `test-svg-renderer.c` through `.svg`/`.test` discovery and rendered to a GSK node for diffing.
- **Risks/study notes:** Good for catching regressions in symbol instancing, inherited dimensions, and mixed raster/vector symbol rendering.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color1.node`
- **Purpose:** Expected render-node output for symbolic color test 1.
- **Important symbols/config:** Single `color` node, bounds `0 0 100 100`, blue fill.
- **Integration:** Reference file used by `.test` diff (`symbolic-color1.test`).
- **Risk note:** Minimal golden output; failures likely indicate symbolic mapping fallback changed.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color1.svg`
- **Purpose:** Baseline symbolic rendering input with unstyled `<rect>`.
- **Important symbols/config:** 100x100 rect with no class/fill attrs.
- **Integration:** With `symbolic=true`, renderer should apply symbolic foreground color.
- **Risk note:** Tests default symbolic color injection when no class is set.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color1.test`
- **Purpose:** Test metadata for symbolic-color1.
- **Important config:**
  - `symbolic=true`
  - `colors=blue,red,green,white`
  - reference `symbolic-color1.node`
- **Integration:** Parsed by `read_test_data()` in test harness.
- **Risk note:** Color order matters because symbolic snapshot API receives an ordered RGBA array.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color2.node`
- **Purpose:** Expected node for class precedence test.
- **Important symbols/config:** Same blue full-bounds color node as test1.
- **Integration:** Golden output for `symbolic-color2.test`.
- **Risk note:** Indicates class mapping overrides literal fill attr.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color2.svg`
- **Purpose:** Checks `class='foreground-fill'` precedence over presentation attr.
- **Important symbols/config:** Rect has `fill='green'` plus `class='foreground-fill'`.
- **Integration:** Renderer in symbolic mode should ignore green and use symbolic foreground.
- **Risk note:** Regression guard for CSS-class symbolic semantics.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color2.test`
- **Purpose:** Test declaration for symbolic class-vs-presentation-attribute precedence.
- **Important config:** `symbolic=true`, same color list as test1.
- **Integration:** Drives symbolic snapshot path in harness.
- **Risk note:** Explicitly encodes precedence policy.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color3.node`
- **Purpose:** Expected node for class-vs-style precedence test.
- **Important symbols/config:** Blue full-bounds `color` node.
- **Integration:** Golden for `symbolic-color3.test`.
- **Risk note:** Confirms style attr (`style='fill:...'`) does not beat symbolic class.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color3.svg`
- **Purpose:** Input where class and inline style conflict.
- **Important symbols/config:** Rect with `style='fill: green'` and `class='foreground-fill'`.
- **Integration:** In symbolic mode, class should map to foreground symbolic color.
- **Risk note:** Covers style precedence branch distinct from presentation attributes.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color3.test`
- **Purpose:** Metadata for symbolic-color3.
- **Important config:** `symbolic=true`, color list, expected `.node`.
- **Integration:** Parsed and executed by main test harness.
- **Risk note:** Guards subtle precedence regressions in symbolic resolver.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color4.node`
- **Purpose:** Golden output for named symbolic colors mapped to explicit palette entries.
- **Important symbols/config:** Five `rounded-clip` + `color` nodes: black, red, yellow, green, blue at defined circle positions.
- **Integration:** Compared against `symbolic-color4.svg` rendering.
- **Risk note:** Verifies named symbolic tokens (`SymbolicForeground/Success/Warning/Error/Accent`) resolve correctly and preserve clip geometry.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color4.svg`
- **Purpose:** Input for symbolic named-color mapping.
- **Important symbols/config:**
  - Five circles filled by `currentColor`.
  - Per-element `color=` symbolic token names.
- **Integration:** Uses non-symbolic flag in `.test` but still passes explicit `colors=...`; tests token mapping path.
- **Risk note:** Catches mapping table breakage for named symbolic roles.

## `sources/desktop/gtk/testsuite/svg/renderer/symbolic-color4.test`
- **Purpose:** Test metadata for symbolic token mapping.
- **Important config:** `colors=black,green,yellow,red,blue`, reference node.
- **Integration:** Harness builds RGBA array and snapshots symbolically when applicable.
- **Risk note:** Palette ordering is critical for expected output.

## `sources/desktop/gtk/testsuite/svg/renderer/test-svg-renderer.c`
- **Purpose:** Core GTK SVG renderer regression harness.
- **Important symbols/config:**
  - `TestData` struct: input/reference/stylesheet/features/colors/weight/color_scheme/generate.
  - Feature defaults in `init_test_data()`: external resources, extensions, animations enabled.
  - `.test` parsing in `read_test_data()` via `GKeyFile`.
  - Rendering pipeline in `render_svg_file()`:
    - load bytes (optionally gunzip),
    - configure `GtkSvg`,
    - set stylesheet, symbolic colors, weight, color scheme,
    - snapshot to GSK node,
    - compare with reference using `diff_node_with_file()`,
    - compare emitted errors with `.errors`.
  - `--generate` mode rewrites reference node/errors.
- **Dependencies/integration:**
  - GTK internals: `gtk/svg/gtksvgprivate.h`, `gtksvgenumtypes.h`.
  - Test helpers: `testsuite/testutils.h` for node/string diffs.
  - GLib/GIO for file handling, gzip conversion, option parsing.
- **Risks/study notes:**
  - Error-location diffs are GLib-version-sensitive (explicit conditional ignore for newer GLib).
  - Symbolic rendering path is separate (`gtk_symbolic_paintable_snapshot_symbolic`).
  - Output compression handling (`.gz`) is built into both input and generated output logic.

## `sources/desktop/gtk/testsuite/svg/renderer/text-align-01-b.node`
- **Purpose:** Expected node for text-anchor alignment testcase.
- **Important symbols/config:** Multiple transformed groups with anchor guide lines/circles and text at `none/start/middle/end`; embedded font data.
- **Integration:** Golden for `text-align-01-b.svg`.
- **Risk note:** Sensitive to text layout metrics and anchor interpretation.

## `sources/desktop/gtk/testsuite/svg/renderer/text-align-01-b.svg`
- **Purpose:** Adapted SVG 1.1 text-anchor testcase.
- **Important symbols/config:**
  - Embedded font-face (`SvgFreeSansASCII` via data URI).
  - Four transformed test rows (`text-anchor` none/start/middle/end).
  - Visual guide line and circle per row.
- **Integration:** Rendered by harness and compared against `.node`.
- **Risk note:** Font metric or shaping changes can alter glyph positions and break node diff.

## `sources/desktop/gtk/testsuite/svg/renderer/text-dominant-baseline-01.errors`
- **Purpose:** Expected parser/validation error list for unsupported text attributes.
- **Important symbols/config:** Repeated `GTK_SVG_ERROR_INVALID_ATTRIBUTE` for `dominant-baseline` and `text-anchor` at precise source ranges.
- **Integration:** Diffed against runtime-collected error string in harness.
- **Risk note:** Line/column can drift with parser or GLib changes; harness has version-based tolerance messaging.

## `sources/desktop/gtk/testsuite/svg/renderer/text-dominant-baseline-01.node`
- **Purpose:** Expected render node when invalid text attributes are ignored/unsupported.
- **Important symbols/config:** Only white background + three blue horizontal lines; no text nodes.
- **Integration:** Golden for dominant-baseline testcase.
- **Risk note:** Confirms unsupported attributes lead to dropped text rendering in current engine behavior.

## `sources/desktop/gtk/testsuite/svg/renderer/text-dominant-baseline-01.svg`
- **Purpose:** Input exercising `dominant-baseline` variants across fonts/styles.
- **Important symbols/config:** Multiple `<text>` elements (`auto`, `alphabetical`, `hanging`, etc.) with `text-anchor="left"`.
- **Integration:** Expected to trigger invalid-attribute errors and yield simplified output.
- **Risk note:** Documents current limitation scope for text baseline support.

## `sources/desktop/gtk/testsuite/svg/renderer/text-fonts-02-t.errors`
- **Purpose:** Expected syntax error file for malformed/unsupported font-face-src section.
- **Important symbols/config:** `351.17: (font-face-src): GTK_SVG_ERROR_INVALID_SYNTAX`.
- **Integration:** Error diff target for `text-fonts-02-t.svg`.
- **Risk note:** Single-point syntax expectation; parser shifts may alter location.

## `sources/desktop/gtk/testsuite/svg/renderer/text-fonts-02-t.node`
- **Purpose:** Expected render output for invalid font testcase.
- **Important symbols/config:** Empty file (no render node expected).
- **Integration:** Golden node compared by harness.
- **Risk note:** Validates hard failure path emits no node content.

## `sources/desktop/gtk/testsuite/svg/renderer/text-fonts-02-t.svg`
- **Purpose:** Adapted SVG font testcase with embedded font data and weighted text examples.
- **Important symbols/config:** Contains malformed/incomplete `<font-face-src>` closure region causing syntax error.
- **Integration:** Used with `.errors` and empty `.node` to verify parser failure handling.
- **Risk note:** Acts as negative test for robust syntax diagnostics.

## `sources/desktop/gtk/testsuite/svg/renderer/text-stroke-gradient.node`
- **Purpose:** Expected node for text fill/stroke linear-gradient rendering.
- **Important symbols/config:**
  - Two masked gradient text renderings (fill and stroke cases),
  - transform scaling (`scale(1,1.5)`),
  - embedded font data for deterministic glyph geometry.
- **Integration:** Golden for `text-stroke-gradient.svg`.
- **Risk note:** Sensitive to gradient-space mapping, mask composition, and stroke path tessellation.

## `sources/desktop/gtk/testsuite/svg/renderer/text-stroke-gradient.svg`
- **Purpose:** Adapted SVG 1.1 gradient-on-text testcase.
- **Important symbols/config:**
  - `linearGradient` user-space coordinates,
  - one text with `fill='url(#Gradient)'`,
  - one text with `stroke='url(#Gradient)'` and `fill='none'`,
  - explanatory labels and frame.
- **Integration:** Renderer output is diffed against complex `.node`.
- **Risk note:** Good regression detector for paint server + text + transform interactions.

## `sources/desktop/gtk/testsuite/svg/renderer/text-text-03-b.node`
- **Purpose:** Expected node for multi-font text style showcase (regular/italic/bold variants + annotations).
- **Important symbols/config:** Multiple `text` nodes with embedded FreeSerif variants, underline color bars, frame stroke.
- **Integration:** Golden output for corresponding text testcase (input not included in this work item).
- **Risk note:** Highly sensitive to font loading, glyph indexing, and text layout behavior.



