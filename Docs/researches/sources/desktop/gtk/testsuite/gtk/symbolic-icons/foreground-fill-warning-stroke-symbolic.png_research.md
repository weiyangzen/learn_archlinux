# Research: sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-fill-warning-stroke-symbolic.png

Source group: `group-010779-42019ccc744a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/circle-symbolic.png`
- **Purpose:** Golden raster output for `circle-symbolic.svg` in symbolic icon tests.
- **Important config/symbols:** 16x16 PNG reference; expected to reflect foreground stroke + transparent fill rendering.
- **Dependencies/integration:** Loaded by `testsuite/gtk/symbolic.c:test_symbolic()` via same-basename `.png` lookup.
- **Risks/study notes:** Any renderer/antialiasing/stroke change will trip pixel diff; tightly coupled to `circle-symbolic.svg`.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/circle-symbolic.svg`
- **Purpose:** Exercises `<circle>` primitive support in symbolic parser.
- **Important config/symbols:** `class="foreground-stroke transparent-fill"`, `stroke-width="1"`, `cx/cy/r` geometry.
- **Dependencies/integration:** Parsed by `gtk_icon_paintable_new_for_file`; recolored through symbolic snapshot path in `symbolic.c`.
- **Risks/study notes:** Validates class-based stroke/fill mapping and circle geometry; useful regression target for non-`path` primitives.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/default-fill-opacity-symbolic.png`
- **Purpose:** Golden for default-fill + explicit `fill-opacity` behavior.
- **Important config/symbols:** 16x16 expected raster with partial alpha fill.
- **Dependencies/integration:** Compared against output of `default-fill-opacity-symbolic.svg`.
- **Risks/study notes:** Sensitive to alpha compositing/precision changes.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/default-fill-opacity-symbolic.svg`
- **Purpose:** Tests default fill color fallback with opacity override.
- **Important config/symbols:** No symbolic class; `fill-opacity="0.6"` on `<path>`.
- **Dependencies/integration:** Relies on documented fallback: no fill class => foreground fill.
- **Risks/study notes:** Confirms legacy default-fill rule plus opacity multiplication.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/default-fill-symbolic.png`
- **Purpose:** Golden for plain default fill behavior.
- **Important config/symbols:** Baseline filled square output.
- **Dependencies/integration:** Matched to `default-fill-symbolic.svg`.
- **Risks/study notes:** Baseline comparator for classless fill semantics.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/default-fill-symbolic.svg`
- **Purpose:** Minimal test of implicit foreground fill without class.
- **Important config/symbols:** Simple square `<path>` with no class/opacity/stroke attributes.
- **Dependencies/integration:** Exercises parser fallback rule in symbolic renderer.
- **Risks/study notes:** Good canary for regressions in default fill mapping.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/default-fill-warning-stroke-symbolic.png`
- **Purpose:** Golden for mixed default fill + warning stroke styling.
- **Important config/symbols:** Expected two-paint result (fill + stroke).
- **Dependencies/integration:** Compared with render of paired SVG.
- **Risks/study notes:** Catches paint-order and class-interpretation regressions.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/default-fill-warning-stroke-symbolic.svg`
- **Purpose:** Tests stroke class without explicit fill class.
- **Important config/symbols:** `class="warning-stroke"` only.
- **Dependencies/integration:** Depends on default fill fallback + warning stroke mapping.
- **Risks/study notes:** Verifies coexistence of implicit fill and explicit stroke class.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error-fill-symbolic.png`
- **Purpose:** Golden for legacy `error` fill class behavior.
- **Important config/symbols:** Reference raster should match error palette fill.
- **Dependencies/integration:** Paired with `error-fill-symbolic.svg`.
- **Risks/study notes:** Should stay equivalent to `error2-fill-symbolic.png` (alias coverage).

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error-fill-symbolic.svg`
- **Purpose:** Tests legacy fill class name.
- **Important config/symbols:** `class="error"` on filled square path.
- **Dependencies/integration:** Uses compatibility mapping (`error` => error fill).
- **Risks/study notes:** Guards backward compatibility for pre-`-fill` class names.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error-stroke-opacity-symbolic.png`
- **Purpose:** Golden for stroked error path with stroke alpha.
- **Important config/symbols:** Expected partially transparent stroke over transparent fill.
- **Dependencies/integration:** Reference for `error-stroke-opacity-symbolic.svg`.
- **Risks/study notes:** Detects stroke opacity handling changes.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error-stroke-opacity-symbolic.svg`
- **Purpose:** Tests stroke-only symbolic rendering with explicit stroke opacity.
- **Important config/symbols:** `class="transparent-fill error-stroke"`, `stroke-opacity="0.6"`, `stroke-linejoin="miter"`.
- **Dependencies/integration:** Exercises stroke class mapping + opacity application in symbolic snapshot path.
- **Risks/study notes:** Validates transparent fill suppression and stroke alpha math.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error-stroke-symbolic.png`
- **Purpose:** Golden for opaque error stroke with no fill.
- **Important config/symbols:** Stroke-only expected output.
- **Dependencies/integration:** Compared against `error-stroke-symbolic.svg`.
- **Risks/study notes:** Baseline for stroke recoloring.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error-stroke-symbolic.svg`
- **Purpose:** Tests error stroke class path.
- **Important config/symbols:** `class="transparent-fill error-stroke"`.
- **Dependencies/integration:** Uses transparent fill + stroke class compatibility path.
- **Risks/study notes:** Ensures no accidental default fill leaks into stroke-only icons.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error2-fill-symbolic.png`
- **Purpose:** Golden for explicit `error-fill` class.
- **Important config/symbols:** Expected to match legacy `error-fill-symbolic.png`.
- **Dependencies/integration:** Paired with `error2-fill-symbolic.svg`.
- **Risks/study notes:** Alias-equivalence reference (`error` vs `error-fill`).

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/error2-fill-symbolic.svg`
- **Purpose:** Tests modern `-fill` class naming.
- **Important config/symbols:** `class="error-fill"`.
- **Dependencies/integration:** Coverage of newer consistent class naming documented by GTK.
- **Risks/study notes:** Helps detect regressions where legacy names work but `-fill` names break.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-fill-symbolic.png`
- **Purpose:** Golden for explicit foreground fill class.
- **Important config/symbols:** Filled square baseline in foreground color.
- **Dependencies/integration:** Paired with `foreground-fill-symbolic.svg`.
- **Risks/study notes:** Should align with default-fill rendering.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-fill-symbolic.svg`
- **Purpose:** Tests explicit foreground fill class behavior.
- **Important config/symbols:** `class="foreground-fill"`.
- **Dependencies/integration:** Ensures class-based foreground mapping path works, not just default fallback.
- **Risks/study notes:** Useful differential against classless default fill.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-fill-warning-stroke-symbolic.png`
- **Purpose:** Golden for explicit foreground fill + warning stroke combination.
- **Important config/symbols:** Dual-paint expected result.
- **Dependencies/integration:** Reference for matching SVG.
- **Risks/study notes:** Catches combined class parsing/paint ordering issues.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-fill-warning-stroke-symbolic.svg`
- **Purpose:** Mixed explicit fill and stroke class coverage.
- **Important config/symbols:** `class="foreground-fill warning-stroke"`.
- **Dependencies/integration:** Exercises multi-class parsing on one element.
- **Risks/study notes:** Verifies fill/stroke class composition semantics.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-stroke-symbolic.png`
- **Purpose:** Golden for stroke-only foreground class output.
- **Important config/symbols:** Transparent interior, visible stroke outline.
- **Dependencies/integration:** Compared with `foreground-stroke-symbolic.svg`.
- **Risks/study notes:** Baseline for stroke-only foreground mapping.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/foreground-stroke-symbolic.svg`
- **Purpose:** Tests foreground stroke class path.
- **Important config/symbols:** `class="transparent-fill foreground-stroke"`.
- **Dependencies/integration:** Validates transparent fill + stroke-only rendering.
- **Risks/study notes:** Important for icons designed as outlines only.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/rect-symbolic.png`
- **Purpose:** Golden for `<rect>` primitive stroke rendering.
- **Important config/symbols:** Expected small stroked rectangle at offset coordinates.
- **Dependencies/integration:** Reference for `rect-symbolic.svg`.
- **Risks/study notes:** Sensitive to rect geometry and stroke join behavior.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/rect-symbolic.svg`
- **Purpose:** Exercises `<rect>` primitive handling in symbolic pipeline.
- **Important config/symbols:** `<rect x="8" y="8" width="5" height="5" ... class="foreground-stroke transparent-fill" stroke-linejoin="miter" stroke-width="1"/>`.
- **Dependencies/integration:** Confirms non-`path`/non-`circle` primitive support.
- **Risks/study notes:** Regression detector for rect coordinate rounding and join rendering.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/rounded-rect-symbolic.png`
- **Purpose:** Appears to be a standalone golden artifact.
- **Important config/symbols:** 16x16 PNG exists without same-name `.svg` in this directory.
- **Dependencies/integration:** Not covered by `symbolic.c` test loop, which only enumerates `.svg`.
- **Risks/study notes:** Orphan fixture risk; may be stale/unused unless referenced by another test path.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/stroke-params-symbolic.png`
- **Purpose:** Golden for explicit stroke parameter behavior.
- **Important config/symbols:** Expected thicker/rounded stroke compared to default stroke fixture.
- **Dependencies/integration:** Paired with `stroke-params-symbolic.svg`.
- **Risks/study notes:** Good for guarding style-parameter parsing.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/stroke-params-symbolic.svg`
- **Purpose:** Tests non-default stroke parameters on symbolic path.
- **Important config/symbols:** `stroke-width="2"`, `stroke-linejoin="round"`, classes `transparent-fill foreground-stroke`.
- **Dependencies/integration:** Validates stroke style attributes are honored by symbolic renderer.
- **Risks/study notes:** Detects regressions where symbolic parser ignores stroke params.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/success-fill-symbolic.png`
- **Purpose:** Golden for legacy `success` fill class.
- **Important config/symbols:** Expected success palette fill raster.
- **Dependencies/integration:** Paired with `success-fill-symbolic.svg`.
- **Risks/study notes:** Should match `success2-fill-symbolic.png` as alias coverage.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/success-fill-symbolic.svg`
- **Purpose:** Tests legacy success fill class compatibility.
- **Important config/symbols:** `class="success"`.
- **Dependencies/integration:** Uses backward-compatible class mapping.
- **Risks/study notes:** Guards old-theme compatibility.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/success-stroke-symbolic.png`
- **Purpose:** Golden for success-colored stroke-only icon.
- **Important config/symbols:** Transparent fill with success stroke.
- **Dependencies/integration:** Reference for paired SVG.
- **Risks/study notes:** Checks stroke palette mapping beyond foreground/error/warning.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/success-stroke-symbolic.svg`
- **Purpose:** Tests success stroke class behavior.
- **Important config/symbols:** `class="transparent-fill success-stroke"`.
- **Dependencies/integration:** Exercises stroke class family coverage.
- **Risks/study notes:** Important for full symbolic palette parity.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/success2-fill-symbolic.png`
- **Purpose:** Golden for modern `success-fill` naming.
- **Important config/symbols:** Expected alias-equivalent image to legacy success fill.
- **Dependencies/integration:** Paired with `success2-fill-symbolic.svg`.
- **Risks/study notes:** Verifies naming consistency migration support.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/success2-fill-symbolic.svg`
- **Purpose:** Tests `success-fill` class (newer naming convention).
- **Important config/symbols:** `class="success-fill"`.
- **Dependencies/integration:** Complements legacy `success` class test.
- **Risks/study notes:** Catches bugs where only legacy names are recognized.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/transparent-fill-symbolic.png`
- **Purpose:** Golden for fully transparent fill result.
- **Important config/symbols:** Likely blank/near-blank 16x16 reference.
- **Dependencies/integration:** Compared with `transparent-fill-symbolic.svg`.
- **Risks/study notes:** Useful for detecting accidental fallback fills.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/transparent-fill-symbolic.svg`
- **Purpose:** Tests `transparent-fill` class in isolation.
- **Important config/symbols:** `class="transparent-fill"` and no stroke class.
- **Dependencies/integration:** Ensures fill suppression path works without side effects.
- **Risks/study notes:** Should remain transparent; any visible output indicates regression.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/warning-fill-symbolic.png`
- **Purpose:** Golden for legacy warning fill class.
- **Important config/symbols:** Expected warning palette fill.
- **Dependencies/integration:** Paired with `warning-fill-symbolic.svg`.
- **Risks/study notes:** Should match `warning2-fill-symbolic.png` for alias coverage.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/warning-fill-symbolic.svg`
- **Purpose:** Tests legacy warning class mapping.
- **Important config/symbols:** `class="warning"`.
- **Dependencies/integration:** Back-compat class path validation.
- **Risks/study notes:** Ensures old symbolic assets recolor correctly.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/warning-stroke-symbolic.png`
- **Purpose:** Golden for warning-colored stroke-only icon.
- **Important config/symbols:** Transparent interior with warning outline.
- **Dependencies/integration:** Reference for paired SVG.
- **Risks/study notes:** Exercises warning stroke recolor path.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/warning-stroke-symbolic.svg`
- **Purpose:** Tests warning stroke class.
- **Important config/symbols:** `class="transparent-fill warning-stroke"`.
- **Dependencies/integration:** Coverage for stroke class family behavior.
- **Risks/study notes:** Detects class parser regressions for warning stroke tokens.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/warning2-fill-symbolic.png`
- **Purpose:** Golden for modern `warning-fill` class.
- **Important config/symbols:** Expected alias-equivalent warning fill image.
- **Dependencies/integration:** Paired with `warning2-fill-symbolic.svg`.
- **Risks/study notes:** Confirms new naming remains compatible with legacy semantics.

### FILE: `sources/desktop/gtk/testsuite/gtk/symbolic-icons/warning2-fill-symbolic.svg`
- **Purpose:** Tests explicit `warning-fill` class.
- **Important config/symbols:** `class="warning-fill"`.
- **Dependencies/integration:** Companion to legacy `warning` test for naming parity.
- **Risks/study notes:** Guards against partial class-set support regressions.

**Cross-file integration note (applies to all pairs):** `testsuite/gtk/symbolic.c` enumerates `*.svg`, renders each icon at `16x16` through `GtkIconPaintable` + `gtk_symbolic_paintable_snapshot_symbolic()` with a fixed 4-color palette, then pixel-compares against same-name `.png`. This directory is therefore a golden-fixture matrix for class-based recoloring, primitive support (`path/circle/rect`), stroke params, and opacity behavior.

