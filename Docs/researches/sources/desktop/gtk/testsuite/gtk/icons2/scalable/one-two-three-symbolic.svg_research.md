# Research: sources/desktop/gtk/testsuite/gtk/icons2/scalable/one-two-three-symbolic.svg

Source group: `group-010778-bdd79de4bc81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/gtk/icons2/scalable/one-two-symbolic-rtl.svg`

- **Purpose**: Test fixture SVG for GTK icon tests (`testsuite/gtk/icons2`), likely representing an RTL-specific variant by filename convention.
- **Important symbols/configuration**:
  - Root `<svg width="128" height="128" version="1.1">`
  - Two filled rectangles:
    - `<rect x="0" y="0" width="64" height="64" fill="black"/>`
    - `<rect x="64" y="64" width="64" height="64" fill="black"/>`
  - Produces two black blocks on opposite diagonal quadrants (top-left and bottom-right).
- **Dependencies**: SVG 1.1 parsing/rendering; GTK test harness that loads symbolic icons from this directory.
- **Integration role**: Acts as deterministic, minimal geometry input for icon loading/rendering/comparison tests, including RTL filename handling.
- **Risks**:
  - Content is identical to non-RTL counterpart, so it does not independently validate visual RTL mirroring behavior.
  - Extremely simple geometry may miss regressions affecting more complex paths/strokes/symbolic color semantics.
- **Study notes**: Filename semantics (`-rtl`) appear more significant than geometry in this sample; check matching test code to confirm whether logic branches on name, direction, or rendered pixels.

### FILE: `sources/desktop/gtk/testsuite/gtk/icons2/scalable/one-two-symbolic.svg`

- **Purpose**: Base symbolic icon fixture in the same test set.
- **Important symbols/configuration**:
  - 128×128 SVG canvas.
  - Same two 64×64 black rectangles at `(0,0)` and `(64,64)`.
- **Dependencies**: Same as above (SVG renderer + GTK icon test loader).
- **Integration role**: Baseline non-RTL variant used for comparison/lookup behavior in symbolic icon tests.
- **Risks**:
  - Identical pixels to `one-two-symbolic-rtl.svg` can hide direction-specific rendering issues if tests only inspect output image.
  - No metadata/classes typically used in real symbolic icons; limited realism.
- **Study notes**: Useful as a control asset for name-based icon resolution tests rather than visual complexity tests.

### FILE: `sources/desktop/gtk/testsuite/gtk/icons2/scalable/one-two-three-symbolic.svg`

- **Purpose**: Additional named symbolic fixture, likely used to test icon naming precedence/fallback (e.g., tokenized names like `one-two-three`).
- **Important symbols/configuration**:
  - Same 128×128 SVG root and same two black rectangles as the other files.
- **Dependencies**: Same GTK/SVG test infrastructure.
- **Integration role**: Provides another distinct filename mapping to identical image content, enabling tests to isolate name-resolution behavior from rendering differences.
- **Risks**:
  - Since geometry is unchanged, tests cannot detect whether the specific name should map to different visuals.
  - May give false confidence for symbolic icon coverage if interpreted as unique visual cases.
- **Study notes**: Strong signal that this fixture set is for **icon lookup logic** (naming/variant selection) more than graphics correctness; inspect nearby tests for lookup chain expectations.

