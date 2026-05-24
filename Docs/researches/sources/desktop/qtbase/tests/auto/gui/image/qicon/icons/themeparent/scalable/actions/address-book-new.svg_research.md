# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/scalable/actions/address-book-new.svg

Source group: `group-016136-7a7d4d0c0988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/scalable/actions/address-book-new.svg`

- **Purpose**
  - Test fixture SVG for an `"address-book-new"` action icon in the `qicon` theme-parent test tree; represents a scalable icon asset Qt should resolve/render from theme paths.

- **Important symbols/configuration**
  - Root canvas is `48x48`.
  - Heavy use of `<defs>` gradients (`linearGradient*`, `radialGradient*`) referenced via `fill:url(#...)` / `stroke:url(#...)`.
  - Main drawing in `g#layer1`: stacked colored tabs/cards plus a large address-book body and a “new” highlight badge (`path12511` radial glow).
  - Metadata indicates public-domain license and Tango-era authoring (`Inkscape 0.46`, creator Jakub Steiner).
  - Notable metadata typo: `dc:title` is `"Addess Book - New"`.

- **Dependencies**
  - Depends on SVG features supported by Qt’s SVG/image stack: paths, transforms, gradient refs, opacity, stroke styles, and `xlink:href` gradient linking.
  - No runtime code linkage inside file; purely data-driven.

- **Integration role**
  - Serves as a scalable icon input in `qtbase/tests/auto/gui/image/qicon/icons/themeparent/...`, likely used to verify icon theme lookup/inheritance and SVG rendering behavior for action names.

- **Risks**
  - Legacy/authoring-specific attributes (`sodipodi:*`, `inkscape:*`) may be ignored differently by renderers; tests should rely on visible output, not editor metadata.
  - Complex gradient stack can expose renderer differences (antialiasing/gradient precision) across platforms.
  - Duplicate-looking gradient definitions increase maintenance noise.

- **Study notes**
  - Focus review on referenced IDs actually used in `layer1` vs unused defs.
  - If tests are flaky, inspect how Qt handles `xlink:href` gradient chaining and transformed shadow group `g#5022`.

---

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/scalable/actions/appointment-new.svg`

- **Purpose**
  - Test fixture SVG for an `"appointment-new"` action icon, combining a calendar/clock-like circular emblem and a “new” highlight badge.

- **Important symbols/configuration**
  - Root canvas is `48x48`.
  - Many gradient defs (`radialGradient5212`, `radialGradient4311`, `linearGradient4313`, etc.) create layered metallic/gloss effects.
  - `g#layer1` contains:
    - Elliptical drop shadow (`path4318`).
    - Clock/appointment body via concentric arcs.
    - Clock hands (`path35559`, `path35561`) and center pin (`path34778`).
    - Four small marker dots (`path35563`..`path35569`).
    - “New” badge highlight (`path12511`) using the same yellow radial style pattern as the other icon.
  - Metadata: public-domain license, creator Jakub Steiner, Tango source.

- **Dependencies**
  - Depends on Qt SVG support for arcs (`sodipodi:type="arc"` path expansions), transforms, gradient references, and stroke rendering.
  - Uses `xlink:href`-based gradient inheritance, requiring correct ID resolution.

- **Integration role**
  - Provides a realistic, gradient-heavy scalable icon sample for qicon theme-parent tests, useful for validating both icon name resolution and SVG fidelity.

- **Risks**
  - Rendering can vary subtly due to many transforms and layered transparency.
  - Legacy Inkscape/Sodipodi metadata may be irrelevant but can distract during manual diff/debug.
  - Complex art increases chance of pixel-diff instability if tests compare rasterized output strictly.

- **Study notes**
  - Useful as a stress case for gradient+stroke composition.
  - Compare with sibling icons to see whether shared “new badge” semantics are intentionally consistent across action assets.

