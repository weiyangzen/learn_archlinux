# Research: sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/IndicatorDoodad.qml

Source group: `group-011878-faa900ffc2c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/IndicatorDoodad.qml`
- **Purpose:** Specializes `ShapeDoodad` rendering for indicator lights/toggles.
- **Important symbols/configuration:** `lineWidth: 0` disables stroke to avoid tiny-indicator stroke/fill overlap; `fillStyle` switches between `onColor`/`offColor` with palette fallbacks.
- **Dependencies:** `QtQuick`; inherited behavior from `ShapeDoodad`; expects `doodad.on`, `doodad.onColor`, `doodad.offColor`; uses global `activePalette`/`disabledPalette`.
- **Integration role:** Plugged into doodad factory path in `main.qml` for `XKB.IndicatorDoodad`.
- **Risks:** Implicit reliance on palette ids existing in scope; no stroke may reduce edge contrast on some themes.
- **Study notes:** Good example of visual override-by-subclass with minimal geometry logic.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/Key.qml`
- **Purpose:** Draws one keyboard key shape plus labels, and performs row-relative placement.
- **Important symbols/configuration:** `key` object contract (`pressed`, `color`, `textColor`, `shape`, `gap`, `cap`); dynamic `keyColor`/`labelColor`; `shape` bound into `ShapeCanvas`; `KeyCap` with `complexShape` heuristic (`>4` points); `Component.onCompleted` computes `x/y` from sibling extents and `row.orientation`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, local `ShapeCanvas`, `KeyCap`, palette ids.
- **Integration role:** Instantiated by `keyComponent` in `main.qml` for every row key; reused inside tooltip preview.
- **Risks:** Layout is one-shot at completion (not reactive to later sibling/shape changes); assumes parent has `row` and `children`; `shape` null-safety is partial.
- **Study notes:** Placement logic is intentionally local/implicit rather than using QML layout containers.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/KeyCap.qml`
- **Purpose:** Places up to four legends on a key (top-left/top-right/bottom-left/bottom-right).
- **Important symbols/configuration:** `higherLevelOpacity` dims 3rd/4th-level symbols; width/height adapt if opposite labels are empty; `complexShape` centers left-side labels for irregular key shapes.
- **Dependencies:** `QtQuick`, local `KeyCapLabel`; expects `key.cap.*` fields.
- **Integration role:** Embedded by `Key.qml` to render key legends over shape canvas.
- **Risks:** Empty-string checks are strict (`""`), so `null/undefined` text semantics depend on upstream coercion; geometry assumptions may clip in extreme aspect ratios.
- **Study notes:** Balances typographic readability with symbolic keyboard-level conventions.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/KeyCapLabel.qml`
- **Purpose:** Shared text style for key legends.
- **Important symbols/configuration:** `color: labelColor` (inherited from parent scope), `Text.Fit`, `minimumPixelSize: 6`, single-char larger base size (`80` vs `40`), 2-line wrap/elide safety.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, parent-provided `labelColor`.
- **Integration role:** Used by `KeyCap.qml` and logo doodad composition.
- **Risks:** Scope-captured `labelColor` is implicit and fragile if reused outside expected parent; `QtRendering` may trade performance for consistency.
- **Study notes:** Encapsulates typography policy so key/text variants stay visually consistent.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/ShapeCanvas.qml`
- **Purpose:** Core geometric renderer for key/doodad outlines on a `Canvas`.
- **Important symbols/configuration:** `shape`, `strokeStyle`, `fillStyle`, `maxOutline` (default 1), `lineWidth`, `translation`, `scale`; `onPaint` handles transform stack and draws 1-point/2-point/Polygon outlines with rounded corners (`roundedRect`/`arcTo`); helper vector functions `substract`, `multiply`, `direction`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`; expects `shape.bounds`, `shape.outlines[*].points`, `corner_radius`.
- **Integration role:** Base drawing primitive for `Key.qml` and `ShapeDoodad.qml`.
- **Risks:** Division by zero possible in `direction` if two points coincide; `for (var i in shape.outlines)` uses index-as-string iteration; no guard if `shape` missing at paint time.
- **Study notes:** Most critical rendering logic in this module; corner rounding for polygons is the nontrivial part.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/ShapeDoodad.qml`
- **Purpose:** Renders generic shape-based doodads with positioning/rotation.
- **Important symbols/configuration:** `shape: doodad.shape`; position uses `doodad.left/top + shape.bounds.x/y`; `z` by `priority`; unrestricted `rotation: doodad.angle`; outline-vs-fill switch via `doodad.outlineOnly`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, local `ShapeCanvas`; expects doodad geometry/color fields.
- **Integration role:** Used directly for shape doodads and as a base for indicator/logo variants.
- **Risks:** Depends on `shape.bounds` being valid; rotation may move visuals outside expected extents without clipping management.
- **Study notes:** Clean adapter from XKB doodad model into canvas-space rendering.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/TextDoodad.qml`
- **Purpose:** Renders text doodads placed by XKB geometry coordinates.
- **Important symbols/configuration:** direct bindings for `x/y/z/width/height/rotation/text/color`; `font.pixelSize: height`; `Text.Fit` with minimum size.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`; expects doodad text metrics and style fields.
- **Integration role:** Instantiated by `createDoodad()` for `XKB.TextDoodad`.
- **Risks:** Font size tied to container height may produce odd wrapping for narrow widths; relies on upstream forced line breaks noted in comment.
- **Study notes:** Minimal transform layer; preserves source geometry intent rather than reflowing content.

### FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml/main.qml`
- **Purpose:** Entry composition for keyboard geometry viewer: builds sections/rows/keys/doodads, handles scaling and error mode.
- **Important symbols/configuration:** palette setup (`activePalette`, `disabledPalette`); `createDoodad()` runtime type dispatch via `XKB.*`; `kbd.scale` from `childrenRect`; tooltip key magnification (`kbd.scale * 3`); section rotation normalized with `% 90`; initial window aspect ratio derived from `geometry.widthMM/heightMM`; error path via `errorDetails`.
- **Dependencies:** `QtQuick`, `QtQuick.Window`, `QtQuick.Controls`, `QtQuick.Layouts`, `org.kde.tastenbrett.private as XKB`; local components (`Key`, doodad components).
- **Integration role:** Top-level orchestrator wiring XKB model objects into visual QML components.
- **Risks:** Heavy use of `Component.onCompleted` and imperative object creation can be brittle for dynamic updates; many global-context ids assumed by child components; typo in comment (`scall`) only cosmetic.
- **Study notes:** Central contract surface is the `geometry`/`error*` context properties and XKB class hierarchy used for dispatch.

