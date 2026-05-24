# Research: sources/desktop/plasma-desktop/desktoppackage/contents/explorer/AppletAlternatives.qml

Source group: `group-011787-51a930d353f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/explorer/AppletAlternatives.qml`

- **Purpose**
  - Modal `PlasmaCore.Dialog` to switch an existing applet to an alternative plugin that provides the same capability.
  - Presents a filtered list via `WidgetExplorer` and commits selection through `alternativesHelper.loadAlternative()`.

- **Important symbols/configuration**
  - `required property AlternativesHelper alternativesHelper`: core integration object; provides current applet context and load action.
  - `visualParent`, `location`, `backgroundHints`: dialog placement/style bound to current applet/containment hints.
  - `root.currentPlugin`: selected plugin id staged before applying.
  - Keyboard shortcuts: `Escape` closes; `Return`/`Enter` apply current selection.
  - `resetCurrentIndex` timer: clears selection shortly after hover leaves items.
  - Delegate bootstraps current plugin selection via delayed `setAsCurrent` timer.

- **Dependencies**
  - Qt Quick/Controls/Layout/Window primitives.
  - KDE UI stack: `Kirigami`, `PlasmaComponents3`, `PlasmaExtras`, `PlasmaCore`.
  - Shell-side models/types from `org.kde.plasma.private.shell` and `org.kde.plasma.shell`.
  - Uses `WidgetExplorer.widgetsModel` as list model source.

- **Integration role**
  - Acts as a focused “alternative picker” overlay over an existing applet.
  - Reuses widget metadata/model infrastructure rather than a separate alternatives model UI.
  - Hands final decision back to shell backend through `AlternativesHelper`.

- **Risks**
  - Hover/timer-driven selection reset can feel unstable on fast pointer movement.
  - `savePluginAndClose()` does not guard empty `currentPlugin`; behavior depends on backend tolerance.
  - Selection initialization relies on timers (`100ms`) and may be timing-sensitive on slow systems.

- **Study notes**
  - Verify `AlternativesHelper.loadAlternative("")` behavior.
  - Confirm accessibility flow when no item is selected but Enter is pressed.
  - Compare with normal explorer filtering logic to ensure `provides` filtering is strict enough.

---

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/explorer/AppletDelegate.qml`

- **Purpose**
  - Grid delegate representing one widget/applet in the explorer.
  - Supports add-on-tap, drag-and-drop placement, uninstall marking, and removing running instances.

- **Important symbols/configuration**
  - `pluginName`, `pendingUninstall`, `pressed`, `softwareRendering`: delegate state pivots.
  - Input handlers:
    - `TapHandler` -> `widgetExplorer.addApplet(pluginName)`.
    - `DragHandler` (mouse/touchpad) and `touchDragHandler` (touch/stylus) create drag image via `grabToImage`.
  - Drag payload: MIME `text/x-plasmoidservicename`.
  - Badge/UI signals:
    - `Kirigami.Badge` shows running count or “New!” state.
    - `KGraphicalEffects.BadgeEffect` masks badge into icon visual.
  - Action buttons:
    - Uninstall toggle updates shared `pendingUninstallTimer.applets`.
    - Remove instances calls `widgetExplorer.removeAllInstances(pluginName)`.

- **Dependencies**
  - Plasma/Kirigami UI controls and theme tokens.
  - `KWindowSystem.showingDesktop` side effect during drag start.
  - External context symbols expected from parent scope: `list`, `widgetExplorer`, `main`, `pendingUninstallTimer`, possibly `running`.

- **Integration role**
  - Core per-item interaction layer used by `WidgetExplorer.qml`’s `GridView`.
  - Bridges UI gestures to shell operations (add/remove/uninstall/drag provisioning).
  - Encodes supported/unsupported state and “recent/running” affordances.

- **Risks**
  - Several critical values come from outer context; weak encapsulation increases coupling/regression risk.
  - Async `grabToImage` callback may race with drag cancellation (partially mitigated by active checks).
  - Uninstall state mutation via shared array (`pendingUninstallTimer.applets`) can be fragile if concurrently modified elsewhere.
  - Accessibility strings concatenate multiple fields; may produce dense/awkward announcements.

- **Study notes**
  - Trace ownership/definition of `pendingUninstallTimer` and `running`.
  - Validate drag behavior differences across pointer device types.
  - Check software-rendering path quality/perf around `BadgeEffect`.

---

## FILE: `sources/desktop/plasma-desktop/desktoppackage/contents/explorer/WidgetExplorer.qml`

- **Purpose**
  - Main widget explorer page: search, category filtering, “Get New…”, grid browsing, add widget, uninstall batch action.
  - Manages visibility/focus behavior for side panel while drag/drop or menus are active.

- **Important symbols/configuration**
  - `preventWindowHide`: prevents sidebar auto-hide during drag or open menus; reactivates panel afterward.
  - Lifecycle:
    - `Component.onCompleted` creates/attaches backend `root.widgetExplorer` object.
    - `Component.onDestruction` either resets filters or destroys shared explorer object based on uninstall timer state.
  - Actions/shortcuts:
    - `Escape`: clear search or close.
    - `Enter/Return`: add current applet.
  - Filtering/search:
    - `searchInput` updates `widgetsModel.searchTerm`.
    - `categoriesDialog` sets `filterQuery`/`filterType`.
  - Grid setup:
    - Delayed model assignment via `setModelTimer` (20ms) + fade-in to avoid flicker.
    - `cellWidth`/`cellHeight` computed from container size and font metrics.
    - Uses `AppletDelegate` as delegate with add/remove transitions.
  - Footer uninstall CTA visible when pending uninstall list is non-empty.

- **Dependencies**
  - Qt Quick/Controls/Layout/Window.
  - KDE components: `PlasmaCore`, `PlasmaExtras`, `Kirigami`, `KWindowSystem`.
  - Backend from `org.kde.plasma.private.shell` (`WidgetExplorer` object, models, menu actions, uninstall operations).
  - Relies on external `root` context (`root.widgetExplorer` storage).

- **Integration role**
  - Central orchestration UI for widget discovery and management.
  - Connects shell-side models/actions to view controls and item delegates.
  - Coordinates side-panel behavior with desktop shell window focus/drag semantics.

- **Risks**
  - Cross-scope dependence on `root.widgetExplorer` complicates lifecycle and ownership reasoning.
  - Conditional destroy/reset path in `onDestruction` is subtle; stale singleton/model state is possible if assumptions change.
  - Hardcoded base height (`800`) may be suboptimal on small displays despite internal scrolling.
  - Timer-based delayed model binding is pragmatic but timing-sensitive.

- **Study notes**
  - Inspect where `root.widgetExplorer` is declared and shared across panels/views.
  - Verify `pendingUninstallTimer` semantics and uninstall confirmation flow end-to-end.
  - Recheck focus recovery path (`preventWindowHide` + `requestActivate`) for platform-specific window manager behavior.

