# Research: sources/desktop/plasma-workspace/components/containmentlayoutmanager/qml/ConfigOverlayWithHandles.qml

Source group: `group-012495-36f428a89f2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [BasicAppletContainer.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/containmentlayoutmanager/qml/BasicAppletContainer.qml)

- **Purpose:** Main applet wrapper (`ContainmentLayoutManager.AppletContainer`) that computes layout sizing/padding, picks background treatment (standard/translucent/blur/shadow), hosts blur/mask effects, and exposes busy/configuration overlays.
- **Important symbols/configuration:**
  - `editModeCondition` switches by `Plasmoid.immutable` between manual edit and press-and-hold edit.
  - `Kirigami.Theme.colorSet` derives from `effectiveBackgroundHints` to choose `Complementary` vs `Window`.
  - `Layout.minimum*` chooses compact vs full representation minimums, then adds FrameSvg margins.
  - `layer.enabled` only for non-right-angle rotation and when config overlay is hidden (prevents handle clipping).
  - `background: KSvg.FrameSvgItem` with `imagePath` from background hints and optional `prefix: "blurred"`.
  - `bindBlurEnabled()` gates blur on non-software rendering, standard background hint, and `hasElementPrefix("blurred")`.
  - `maskComponent` (`Effects.MultiEffect`) computes transformed screen rect (`boundsForTransformedRect`, `clipRect`) and applies blur/contrast/saturation against wallpaper with a blurred-mask frame.
  - `busyIndicatorComponent` and `configurationRequiredComponent` provide runtime UI state affordances.
- **Dependencies:**
  - QtQuick/Layouts/Window, QtQuick.Effects + Qt5Compat GraphicalEffects.
  - KDE modules: `org.kde.plasma.private.containmentlayoutmanager`, `org.kde.plasma.plasmoid`, `PlasmaCore`, `KSvg`, `Kirigami`, `PlasmaComponents`.
  - Runtime coupling to `layout.containmentItem` and `layout.containmentItem.wallpaper`.
- **Integration role:** Core visual/interaction shell for each containment applet. Bridges applet metadata (`plasmoid` hints/state) into layout constraints and compositor-side effects while remaining compatible with edit/resize overlay behavior.
- **Risks:**
  - Heavy effect stack (`ShaderEffectSource` + nested `MultiEffect` + mask) can be expensive on large/animated containments.
  - Coordinate math for transformed/scene-relative rects is complex; regressions likely with scaling/rotation/multi-screen edge cases.
  - Blur behavior depends on theme prefix availability and repaint timing (`onRepaintNeeded`), so visual consistency may vary by theme/backend.
- **Study notes:** Trace `effectiveBackgroundHints` producers and `ContainmentLayoutManager.PlasmaBackground` value sources next; those drive most visual branching and perceived contrast behavior.

## [ConfigOverlayWithHandles.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/containmentlayoutmanager/qml/ConfigOverlayWithHandles.qml)

- **Purpose:** Edit overlay (`ContainmentLayoutManager.ConfigOverlay`) providing fade-in visibility, touch drag/pinch manipulation, and eight resize handles around an item.
- **Important symbols/configuration:**
  - `opacity: open` plus `Behavior on opacity` for animated overlay transitions.
  - `MultiPointTouchArea` with up to 2 touch points; tracks `previousMin/Max*` and `pinching`.
  - `onPressed` calls `layout.releaseSpace(itemContainer)` before movement.
  - `onUpdated` updates item position; when pinching, also adjusts width/height; continuously calls `showPlaceHolderForItem`.
  - `onReleased` finalizes via `positionItem` and `hidePlaceHolder`.
  - Eight `BasicResizeHandle` instances mapped to all `ContainmentLayoutManager.ResizeHandle` directions/corners.
- **Dependencies:**
  - QtQuick touch APIs and animation.
  - Kirigami timing constants.
  - Containment layout manager types: `ConfigOverlay`, `ResizeHandle`, layout methods on `itemContainer`.
- **Integration role:** Primary direct-manipulation UI in edit mode. It coordinates temporary placement feedback and final reflow with the layout manager while exposing classic corner/edge handles.
- **Risks:**
  - Gesture state transitions (`pinching === ...`) are subtle; mixed one-finger/two-finger transitions can cause jumpy geometry updates.
  - Direct arithmetic on `x/y/width/height` has little guardrail here; minimum/maximum constraints rely on downstream container/layout enforcement.
  - `onCanceled: released()` assumes release path is always safe for cancel scenarios.
- **Study notes:** Verify where size bounds are enforced (`ItemContainer`/layout engine) and whether touch manipulation is disabled or adapted on non-touch platforms.

## [PlaceHolder.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/containmentlayoutmanager/qml/PlaceHolder.qml)

- **Purpose:** Non-interactive placeholder container shown during layout operations (drag/resize target indication).
- **Important symbols/configuration:**
  - Root `ContainmentLayoutManager.ItemContainer` with `enabled: false`.
  - `KSvg.FrameSvgItem` fills parent using `imagePath: "widgets/viewitem"` and `prefix: "hover"` at `opacity: 0.5`.
  - Opacity animation via `Behavior on opacity` and `Kirigami.Units.longDuration`.
- **Dependencies:**
  - QtQuick.
  - KDE `KSvg`, `Kirigami`, and containment layout manager item container type.
- **Integration role:** Visual feedback element used by layout manager methods like `showPlaceHolderForItem`/`hidePlaceHolder` (as seen from overlay logic), helping users preview placement.
- **Risks:**
  - Purely visual cue; if theme asset `widgets/viewitem`/`hover` is missing or low-contrast, drag feedback quality degrades.
  - Disabled container means no event handling here by design; integration must ensure other layers own interaction.
- **Study notes:** Check placeholder lifecycle ownership in layout manager QML/C++ to confirm animation timing and z-order relative to applet and config overlay.

