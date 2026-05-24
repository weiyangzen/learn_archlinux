# Research: sources/desktop/qtbase/examples/sql/books/images/star-filled.svg

Source group: `group-013571-fd7f00c28f16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/sql/books/images/star-filled.svg`
- **Purpose**: Filled-star icon asset, likely representing an “active/selected rating” state in the Qt SQL `books` example UI.
- **Important symbols/configuration**:
  - Root `<svg>`: `width="24" height="24"`, `fill="#0d0d0d"`.
  - Two `<path>` elements:
    - Path 1: star outline/shape scaffold.
    - Path 2: inner star fill geometry (`M12 5...`), creating the visibly “filled” look.
- **Dependencies**:
  - No code dependencies inside file; runtime dependency is any SVG-capable renderer (Qt’s SVG/icon loading path in the example app).
- **Integration role**:
  - Pairs with `star.svg` as a state variant (filled vs unfilled), typically for rating display/toggle.
- **Risks**:
  - Hardcoded color (`#0d0d0d`) limits theming/dark-mode adaptation.
  - Fixed pixel size with no `viewBox` reduces scaling flexibility.
  - No accessibility metadata (`<title>`, `<desc>`), so semantic meaning must come from surrounding UI.
- **Study notes**:
  - If theme support is needed, switch to `currentColor` or preprocess via stylesheet/resource pipeline.
  - Add `viewBox="0 0 24 24"` for safer responsive scaling.

### `sources/desktop/qtbase/examples/sql/books/images/star.svg`
- **Purpose**: Unfilled/regular star icon asset, likely representing “inactive/unselected rating” state.
- **Important symbols/configuration**:
  - Root `<svg>`: `width="24" height="24"`, `fill="none"`.
  - Single `<path>` with `fill="#0d0d0d"` defining the star silhouette.
- **Dependencies**:
  - Same as above: consumed by Qt image/icon loading; no intrinsic script/CSS dependencies.
- **Integration role**:
  - Baseline state counterpart to `star-filled.svg`; used for side-by-side visual state switching in rating UI.
- **Risks**:
  - Same hardcoded color/theming limitation.
  - Missing `viewBox` can complicate non-24px rendering.
  - No inline accessibility descriptors.
- **Study notes**:
  - Keep geometry alignment with `star-filled.svg` to avoid jitter when swapping states.
  - Consider consolidating with a single icon + style/state fill if runtime tinting is available.

