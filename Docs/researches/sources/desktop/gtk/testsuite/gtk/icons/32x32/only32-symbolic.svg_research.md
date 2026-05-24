# Research: sources/desktop/gtk/testsuite/gtk/icons/32x32/only32-symbolic.svg

Source group: `group-010773-ac54fdfcb8fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gtk/icons/32x32/only32-symbolic.svg`

- **Purpose**
  - Minimal SVG test icon that exists only at `32x32`, likely used to verify GTK icon/theme lookup behavior when only one fixed-size symbolic asset is available.
- **Important symbols/configuration**
  - Root `<svg width="32" height="32" version="1.1">`
  - One `<text>` element centered at `(16,24)` with `text-anchor="middle"` and `font-size="24"`, literal content `"32"`.
  - Filename suffix `-symbolic` is significant in GTK icon naming conventions (symbolic variant handling).
- **Dependencies**
  - No code-level dependencies in-file; runtime interpretation depends on SVG renderer and GTK icon loading tests.
  - Implicit dependency on testsuite expectations around icon naming and size directories.
- **Integration role**
  - Acts as a fixture under `testsuite/gtk/icons/32x32/`, probably paired with other size/name variants to assert selection/fallback logic.
- **Risks**
  - Uses text glyph rendering (font-dependent), which can vary across environments; acceptable for lookup tests but weaker for pixel-exact rendering assertions.
  - Minimal metadata/styling may limit usefulness for testing color/symbolic recoloring semantics.
- **Study notes**
  - Verify which test case references `only32-symbolic` and whether assertion is about *presence/selection* vs *render output*.
  - Compare with neighboring fixtures to map fallback matrix (size mismatch, symbolic/non-symbolic precedence).

## `sources/desktop/gtk/testsuite/gtk/icons/32x32/twosize-fixed.svg`

- **Purpose**
  - Another fixed `32x32` SVG fixture, likely part of a multi-size icon test scenario (`twosize-*`) to validate deterministic size choice.
- **Important symbols/configuration**
  - Same structure/content as above: `32x32` SVG with centered `<text>` value `"32"`.
  - Filename `twosize-fixed` suggests it belongs to a set where multiple sizes exist and this file represents the 32px member.
- **Dependencies**
  - Relies on GTK testsuite icon loading paths and naming conventions; no internal script/style dependencies.
- **Integration role**
  - Serves as a known-size marker asset for tests that inspect whether GTK picks exact/fixed-size resources correctly.
- **Risks**
  - Identical visual/content to other fixtures can hide accidental cross-file substitution if tests only check rendered appearance loosely.
  - Font/render variance risk remains if tests compare pixels.
- **Study notes**
  - Locate companion files (e.g., other `twosize-*` sizes) to understand expected chooser behavior.
  - Confirm whether tests differentiate by filename resolution, reported icon size, or raster output.

