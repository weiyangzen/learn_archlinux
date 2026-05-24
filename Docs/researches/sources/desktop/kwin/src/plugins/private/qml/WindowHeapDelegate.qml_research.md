# Research: sources/desktop/kwin/src/plugins/private/qml/WindowHeapDelegate.qml

Source group: `group-011370-122278eb498e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/private/qml/WindowHeap.qml`

**Purpose**
- Defines the top-level window “heap” container for KWin effects (overview/expo-like UI): instantiates window delegates, handles selection/navigation, activation, and cross-screen drag/drop coordination.

**Important symbols / configuration**
- `FocusScope heap`: keyboard focus owner and input router.
- `Direction` enum + `findNextItem()` / `selectNextItem()` / `selectLastItem()`: directional keyboard navigation logic based on delegate geometry overlap.
- `model`, `delegate`, `count` aliases to `Instantiator` for external control.
- `activeEmpty`: true when no visible, non-`activeHidden` `WindowHeapDelegate` remains.
- `organized` (required) + `effectiveOrganized` (`expoLayout.ready && organized`): gates layout/animation behavior.
- DnD state cache: `dndManagerStore` with `saveDND/containsDND/restoreDND/deleteDND` to preserve geometry across delegate recreation.
- `otherScreenThumbnail`: proxy thumbnail shown when dragging over another screen.
- `Keys.onPressed`: arrow/home/end/enter/space handling for selection and activation.

**Dependencies**
- QtQuick + QtQuick.Window.
- KDE modules: `org.kde.kirigami`, `org.kde.kwin` (`Workspace`), `org.kde.kwin.private.effects`.
- Internal components/types assumed in scope: `ExpoLayout`, `WindowHeapDelegate`, `effect`, `targetScreen`.

**Integration role**
- Acts as orchestration layer between:
  - layout engine (`ExpoLayout`),
  - per-window UI (`WindowHeapDelegate`),
  - compositor/workspace actions (`Workspace.activeWindow`, `sendClientToScreen`),
  - effect-level drag callbacks (`checkItemDraggedOutOfScreen`/drop handling via `Connections`).

**Risks / edge cases**
- Navigation heuristic is axis-overlap based; non-grid or tightly overlapping windows may yield unintuitive next selection.
- `onObjectAdded` forces layout for DnD restore and dynamic window arrival; frequent window churn could cause jank.
- Cross-screen drop path depends on external `targetScreen` and `effect` correctness; misbinding could hide/misplace proxy behavior.
- `Keys` handling sets `event.accepted` only when movement/activation succeeds; upstream handlers may consume remaining keys.

**Study notes**
- Read alongside `ExpoLayout` and `effect` QML/C++ bridge to understand readiness, geometry transforms, and drag callbacks.
- Verify where `targetScreen` is injected; behavior here assumes multi-screen context object availability.
- Selection lifecycle (`selectedIndex`) is intentionally minimal and can reset on hover changes from delegates.

---

## `sources/desktop/kwin/src/plugins/private/qml/WindowHeapDelegate.qml`

**Purpose**
- Implements each window thumbnail cell in the heap: rendering, hover/selection visuals, click activation, drag-and-drop (desktop/screen moves), touch down-swipe gesture, caption/icon, and close button UI.

**Important symbols / configuration**
- `ExpoCell thumb` with required `window`, `index`, `windowHeap`.
- Visibility/state filters:
  - `presentOnCurrentDesktop`
  - `initialHidden` (minimized)
  - `activeHidden` (skip switcher, class filtering, explicit `showOnly` set).
- Layout-driving properties:
  - `naturalX/Y/Width/Height` from window geometry and output origin.
  - `persistentKey: window.internalId`.
  - `shouldLayout: !activeHidden`.
- Animated geometry via `Behavior on x/y/width/height`.
- `KWinComponents.WindowThumbnail thumbSource`:
  - Drag metadata (`Drag.*`), out-of-screen checks on position change.
  - DnD persistence helpers (`saveDND`, `restoreDND`, `deleteDND`).
- `DragManager` component (subclassed `DragHandler`) for mouse/stylus/touchpad drag; `touchDragHandler` for touchscreen swipe-down close trigger.
- Activation/controls:
  - `TapHandler` sets active window and emits heap activation.
  - `Loader` close button with hover/tablet/touch gating.
  - `Component.onDestruction` clears selection if needed.

**Dependencies**
- QtQuick, QtQuick.Window, Qt5Compat.GraphicalEffects.
- KDE/Plasma modules: Kirigami, KWinComponents, private effects API, Plasma Components/Extras, KSvg.
- External context expectations: `effect`, `targetScreen`, `i18nd/i18ndc` translation functions.

**Integration role**
- Serves as the concrete delegate used by `WindowHeap.qml`’s `Instantiator`.
- Converts workspace/window model data into interactive visual cells while feeding drag state back to heap (`windowHeap.dragActive`, DnD store APIs).
- Bridges user interactions to workspace actions (`activeWindow`, `closeWindow`, cross-screen/desktop drop behavior).

**Risks / edge cases**
- DnD lifecycle is complex: delegate destruction during desktop move is explicitly handled with `typeof thumbSource !== "undefined"` guards; regression risk is high around teardown timing.
- Gesture math (`downGestureProgress`) depends on scene positions and heap bounds; unusual transforms may skew threshold behavior.
- `hover -> resetSelected()` can clear keyboard selection unexpectedly during pointer movement.
- Multiple device handlers (`dragHandler` vs `touchDragHandler`) and `activeDragHandler` switching can produce subtle interaction conflicts.

**Study notes**
- Trace full drag flow with `WindowHeap.qml` `Connections` methods to understand screen-vs-desktop move split.
- Inspect `ExpoCell` and effect-side C++/QML APIs for `partialActivationFactor`, `gestureInProgress`, and `checkItemDroppedOutOfScreen`.
- Validate behavior under RTL (`LayoutMirroring.enabled`) and tablet/touch mode toggles for close button visibility.

