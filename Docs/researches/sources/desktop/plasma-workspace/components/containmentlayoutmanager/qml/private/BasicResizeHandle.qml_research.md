# Research: sources/desktop/plasma-workspace/components/containmentlayoutmanager/qml/private/BasicResizeHandle.qml

Source group: `group-012496-0b6f1612baf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/components/containmentlayoutmanager/qml/private/BasicResizeHandle.qml`

**Purpose**
- Defines the visual and interaction-facing QML component for a resize handle in Plasma’s containment layout manager.
- Wraps `ContainmentLayoutManager.ResizeHandle` with KDE Kirigami styling and open/close scale animation.

**Important symbols / configuration**
- Root type: `ContainmentLayoutManager.ResizeHandle` (`id: handle`).
- Size logic: `width`/`height` depend on `overlay.touchInteraction` (`2 * gridUnit` for touch, `1 * gridUnit` otherwise).
- Visual state:
  - Main body via `Kirigami.ShadowedRectangle`.
  - `color` switches to `Kirigami.Theme.negativeTextColor` when `handle.resizeBlocked`; otherwise `backgroundColor`.
  - Border tint blends theme text color with current fill color.
- Press feedback: top `Rectangle` gradient darkens when `handle.pressed`.
- Visibility/transition:
  - `scale: overlay.open ? 1 : 0`
  - `Behavior on scale` uses `NumberAnimation` with `Kirigami.Units.longDuration` and `Easing.InOutQuad`.
- Layering: `z: 999` to keep handle above surrounding UI.

**Dependencies**
- `QtQuick` primitives (`Rectangle`, `Gradient`, animation/easing).
- `org.kde.plasma.private.containmentlayoutmanager` for `ResizeHandle`.
- `org.kde.kirigami` for units, theme colors, and `ShadowedRectangle`.
- Implicit external context: `overlay` object/properties (`open`, `touchInteraction`) and root-provided properties (`pressed`, `resizeBlocked`).

**Integration role**
- Private reusable UI element likely instantiated by containment edit/arrangement overlays.
- Bridges backend resize state (`pressed`, `resizeBlocked`) to explicit visual affordances and touch-friendly sizing.
- Keeps appearance consistent with Plasma theme through Kirigami tokens.

**Risks / caveats**
- Strong reliance on implicit `overlay`; missing/renamed context properties would break bindings.
- High `z` value may create stacking conflicts in complex scenes.
- `scale`-to-zero hides visually but object may still exist for hit-testing depending on parent/input handling.
- Use of private module (`plasma.private.containmentlayoutmanager`) can be less API-stable.

**Study notes**
- Follow usage sites of `BasicResizeHandle` and definition of `overlay` in parent QML to confirm lifecycle/input behavior.
- Check `ResizeHandle` C++/QML API for semantics of `resizeBlocked` and drag handling.
- Verify accessibility/usability impact of color-only blocked state under different themes and contrast settings.

