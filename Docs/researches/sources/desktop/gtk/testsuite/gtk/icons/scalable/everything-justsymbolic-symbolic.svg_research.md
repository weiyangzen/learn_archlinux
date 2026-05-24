# Research: sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-justsymbolic-symbolic.svg

Source group: `group-010776-396036529593`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-justregular.svg`
- **Purpose:** Test asset for the `everything` icon name family, likely the explicit “regular” variant (`-justregular`) in GTK icon lookup tests.
- **Important symbols/config:** Root `<svg>` is `128x128`; contains 8 black `32x32` `<rect>` blocks in a checker/offset pattern.
- **Dependencies:** Standard SVG 1.1 support only (`<svg>`, `<rect>`, `fill`).
- **Integration role:** Provides a visually distinct fingerprint so tests can verify variant-selection precedence versus `-rtl`/`-symbolic` alternatives.
- **Risks:** Any coordinate/size change can make expected pixel-pattern assertions fail.
- **Study notes:** Pattern differs from the 2-rectangle files, which is useful for disambiguating which filename GTK resolved.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-justrtl-rtl.svg`
- **Purpose:** RTL-specific test asset for `everything` with explicit `justrtl` + `-rtl` naming.
- **Important symbols/config:** `128x128`; 8 black `32x32` rectangles, horizontally shifted relative to `justregular` layout.
- **Dependencies:** Basic SVG primitives.
- **Integration role:** Likely validates RTL-aware icon substitution and naming priority in icon theme resolution.
- **Risks:** If made visually similar to non-RTL counterpart, tests may lose discriminative power.
- **Study notes:** The x-offset flips/shift pattern is the core signal that this is the RTL form.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-justsymbolic-symbolic.svg`
- **Purpose:** Symbolic-only variant test asset (`-justsymbolic-symbolic`).
- **Important symbols/config:** `128x128`; same 8-block `32x32` pattern as `justregular`.
- **Dependencies:** Standard SVG.
- **Integration role:** Naming (not geometry) is likely what is under test: symbolic suffix handling and selection precedence.
- **Risks:** Because geometry matches `justregular`, visual-only checks cannot distinguish these; tests must rely on filename/lookup path or separate expectations.
- **Study notes:** Good example of “same art, different semantic filename” for resolver tests.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-rtl.svg`
- **Purpose:** RTL variant for base `everything`.
- **Important symbols/config:** `128x128`; two black `64x64` rectangles at top-right and bottom-left.
- **Dependencies:** Basic SVG.
- **Integration role:** Paired with `everything.svg` to confirm RTL mirroring/substitution behavior.
- **Risks:** Mistuned positions would blur distinction from non-RTL diagonal.
- **Study notes:** This is the mirrored diagonal of `everything.svg`.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-symbolic-rtl.svg`
- **Purpose:** Combined symbolic + RTL variant for `everything`.
- **Important symbols/config:** Same geometry as `everything-rtl.svg` (two `64x64` black blocks).
- **Dependencies:** Basic SVG.
- **Integration role:** Likely tests variant-precedence when both symbolic and RTL context apply.
- **Risks:** Same geometry as non-symbolic RTL means semantic distinction is entirely in filename.
- **Study notes:** Useful for resolver matrix tests (`base`, `-symbolic`, `-rtl`, `-symbolic-rtl`).

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything-symbolic.svg`
- **Purpose:** Symbolic variant for `everything`.
- **Important symbols/config:** `128x128`; two `64x64` black rectangles at top-left and bottom-right.
- **Dependencies:** Basic SVG.
- **Integration role:** Symbolic lookup target corresponding to `everything.svg`.
- **Risks:** Visually identical to base file; if tests assume pixel differences, they may be brittle/invalid.
- **Study notes:** Indicates tests are likely focused on naming resolution, not rendered shape differences.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/everything.svg`
- **Purpose:** Base `everything` icon fixture.
- **Important symbols/config:** `128x128`; two `64x64` black rectangles on main diagonal (TL + BR).
- **Dependencies:** Basic SVG.
- **Integration role:** Baseline fallback in icon lookup tests, compared against symbolic/RTL siblings.
- **Risks:** Any edits affect multiple resolver-path test expectations.
- **Study notes:** Canonical reference pattern for the `everything*` fixture family.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/nonsquare-symbolic.svg`
- **Purpose:** Non-square symbolic icon fixture to test handling of asymmetric dimensions/viewBox.
- **Important symbols/config:** `width="12px"` `height="18px"`, `viewBox="-0.5 0.5 12 18"`, two `<path>` shapes; includes XML declaration, SVG 1.1 DOCTYPE, Illustrator metadata.
- **Dependencies:** SVG path rendering, viewBox interpretation, possible tolerance for legacy SVG attributes (`enable-background`, `xml:space`).
- **Integration role:** Validates symbolic icon loading/scaling when source is not square and uses path geometry instead of simple rects.
- **Risks:** Older/strict parsers may differ on deprecated metadata; non-integer viewBox origin can expose rounding issues.
- **Study notes:** This is the most realistic/complex fixture in this set and likely targets edge cases in symbolic icon rendering.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/one-two-rtl.svg`
- **Purpose:** RTL-named fixture for `one-two` icon.
- **Important symbols/config:** `128x128`; two `64x64` black rectangles (TL + BR).
- **Dependencies:** Basic SVG.
- **Integration role:** Tests name-based RTL variant selection for another icon family (`one-two`), independent of geometry differences.
- **Risks:** Same art as non-RTL sibling may hide incorrect mirroring if tests are only visual.
- **Study notes:** Suggests some tests verify filename selection rather than transformed drawing.

### `sources/desktop/gtk/testsuite/gtk/icons/scalable/one-two.svg`
- **Purpose:** Base fixture for `one-two` icon name.
- **Important symbols/config:** `128x128`; two `64x64` black blocks at TL + BR.
- **Dependencies:** Basic SVG.
- **Integration role:** Baseline counterpart to `one-two-rtl.svg` in icon lookup/fallback tests.
- **Risks:** Duplicate geometry across variants increases reliance on resolver assertions, not rendering assertions.
- **Study notes:** Serves as a minimal control asset for the `one-two*` namespace.

